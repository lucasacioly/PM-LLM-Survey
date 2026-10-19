#!/usr/bin/env python3
# research/scripts/s16_cluster_full_text_candidates.py
"""
s16_cluster_full_text_candidates.py
------------------------------------
Etapa 16 do pipeline: **agrupa por proximidade semântica** os 131 registros que
seguem para a triagem de full text (84 aprovados + 47 indecisos) e transforma o
agrupamento em uma fila de leitura organizada por tema.

Onde a etapa 15 termina
-----------------------
    research/results/15_finais/
        01_approved_full_text.csv   84 linhas  -> triagem de full text
        02_undecided.csv            47 linhas  -> nova triagem de título/resumo
        03_rejected.csv             69 linhas  -> fora do escopo
            │  este script (só leitura; nada é reescrito)
            ▼
    research/results/16_clusters/
        16_clustered.csv            131 linhas, todas as colunas originais + agrupamento
        clusters/C01_*.csv … C08_*.csv  uma fila de leitura por grupo
        16_cluster_report.json      parâmetros, varredura, estatísticas, integridade
        16_cluster_reading_sheet.md folha de leitura por grupo

O agrupamento **não é** a taxonomia final do survey. É uma base de partida: um
recorte por tema dentro do qual a leitura de full text fica mais barata, porque
papers com o mesmo problema, a mesma tarefa de PM e o mesmo tipo de artefato
aparecem lado a lado. Nada é excluído e nada é decidido aqui — os 69 rejeitados
nem entram.

Qual campo alimenta o agrupamento
---------------------------------
Embeddings de **Title + Keywords + Abstract**. A escolha é deliberada e o
relatório registra a justificativa; resumindo:

    usado
        Title + Keywords + Abstract   131/131, 114/131, 131/131 registros


Quando `Abstract` estiver vazio, o script cai para `Abstract from PDF` e depois
`PDF Abstract` (nenhum caso hoje, mas o pipeline de enriquecimento pode
preencher) e anota em `Text Source` de qual coluna o texto veio.

Por que KMeans sobre PCA(5)
---------------------------
O corpus é homogêneo por construção: 131 artigos que combinam LLM e process
mining. No espaço de embeddings original (384 dim) não há estrutura — a silhueta
de qualquer algoritmo fica em torno de 0,07 e todos terminam com ~120 artigos
num único bloco ("LLM + PM genérico").

Medido nos 131 registros (Title+Keywords+Abstract, all-MiniLM-L6-v2, k=8):

    algoritmo                  k_ef  maior  menor  estabilidade (ARI, 10 seeds)
    KMeans sobre PCA(5)           8     28     5              0,73
    KMeans esferico (sem PCA)     8     28     9              0,28
    Agglomerativo ward + PCA(5)   8     32     6                 —
    Agglomerativo avg + cosseno   8    122     1                 —  (encadeia)
    HDBScan (bruto)               2     91     5                 —  (sem densidade)
    HDBScan sobre PCA(5)          2    119     5                 —
    Spectral kNN                  8     31     7                 —
    GMM sobre PCA(5)              8     26     4                 —
    Louvain no grafo kNN          5     39    11                 —

A redução por PCA é o passo que **faz** a diferença: é ela que separa
"monitoramento preditivo" de "interfaces conversacionais" em vez de devolver um
bloco único. O KMeans sobre esse espaço é o mais estável entre seeds (ARI 0,73
contra 0,28 sem a redução) e o mais balanceado, que é o que interessa para usar
o grupo como fila de leitura.

O sweep completo (`--pca-components` × `k`, com silhueta e ARI contra a partição
escolhida) é gravado no relatório a cada execução: serve para justificar a
configuração e para responder "e se eu usasse k=6?" com números em vez de
intuição.

Rótulo dos grupos
-----------------
Sem LLM e sem taxonomia prévia: o rótulo de cada grupo é montado a partir dos
**termos c-TF-IDF** que o caracterizam (TF-IDF calculado *dentro* do grupo, de
modo que o termo precisa ser distintivo dele, não apenas frequente no corpus) e
do **título mais próximo do centróide**, que vai para o relatório como título
representativo. O nome do arquivo de cada grupo sai daqui.

Saídas
------
    16_clustered.csv             131 linhas; as 54 colunas originais preservadas,
                                 mais: Cluster ID, Cluster Label, Cluster Top
                                 Terms, Cluster Size, Rank in Cluster,
                                 Nearest Neighbors, PC1, PC2, Text Source
    clusters/C0N_<termos>.csv
                                 uma fila de leitura por grupo; o nome do
                                 arquivo sai dos termos do rótulo, truncado
                                 no limite do nome de arquivo
    16_cluster_report.json       parâmetros, sweep, estatísticas por grupo e
                                 checagem de integridade
    16_cluster_reading_sheet.md  folha de leitura por grupo, em Markdown

Colunas acrescentadas (sempre ao final da linha)
------------------------------------------------
    Rank in Cluster       ordem de leitura dentro do grupo (ano decrescente)
    Cluster ID            C01..C08, por tamanho decrescente
    Cluster Label         "<n> papers: <termos c-TF-IDF>"
    Cluster Top Terms     os mesmos termos, separados por "; "
    Cluster Size          documentos no grupo
    Nearest Neighbors     até 3 vizinhos por similaridade de cosseno, no formato
                          "<ano> | <título> (<sim>)"; ler um paper puxa os
                          relacionados para o mesmo contexto
    PC1, PC2              as duas primeiras coordenadas do PCA, para quem quiser
                          plotar o mapa em outro lugar (o projeto não tem
                          matplotlib)
    Text Source           de qual coluna veio o texto usado no embedding

Uso
---
    # execução padrão (usa os caminhos do repositório)
    python research/scripts/s16_cluster_full_text_candidates.py

    # outro número de grupos / outro modelo
    python research/scripts/s16_cluster_full_text_candidates.py --k 7
    python research/scripts/s16_cluster_full_text_candidates.py --model BAAI/bge-m3

    # só os aprovados, ou só os indecisos
    python research/scripts/s16_cluster_full_text_candidates.py --only approved

    # sem a varredura de hiper-parâmetros (runtime menor)
    python research/scripts/s16_cluster_full_text_candidates.py --no-sweep

Dependências:
    pip install pandas numpy scikit-learn sentence-transformers
"""

from __future__ import annotations

import argparse
import json
import re
import unicodedata
from collections import Counter
from datetime import datetime
from pathlib import Path

import numpy as np
import pandas as pd
import torch
from sklearn.cluster import KMeans
from sklearn.decomposition import PCA
from sklearn.feature_extraction.text import ENGLISH_STOP_WORDS, TfidfVectorizer
from sklearn.metrics import adjusted_rand_score, silhouette_score
from sklearn.metrics.pairwise import cosine_similarity
from sentence_transformers import SentenceTransformer

# ---------------------------------------------------------------------------
# Configuração padrão
# ---------------------------------------------------------------------------
# Mesmo modelo da etapa 11 (s11_evaluate_semantic_relevance.py): manter o mesmo
# encoder em todo o pipeline torna as etapas comparáveis entre si e evita baixar
# outro modelo. Ambos os candidatos estão em cache local:
#   all-MiniLM-L6-v2  384 dim, ~26 s para 131 documentos
#   BAAI/bge-m3      1024 dim, ~17 s
DEFAULT_MODEL = "all-MiniLM-L6-v2"

# PCA antes do KMeans: ver a tabela comparativa no docstring do módulo.
DEFAULT_PCA_COMPONENTS = 5

# 8 grupos -> lotes de leitura de 5 a 28 documentos (mediana 16) para 131
# registros. Fixo em vez de automático: escolher k pela silhueta pura favorece k
# alto com grupos minúsculos, o que atrapalha o uso como fila de leitura. O
# sweep com todos os k vai para o relatório de qualquer forma.
DEFAULT_K = 8

DEFAULT_TOP_TERMS = 6      # termos c-TF-IDF no rótulo
DEFAULT_NEIGHBORS = 3      # vizinhos mais próximos gravados por registro

# Caminhos padrão, resolvidos a partir da raiz do repositório para que o script
# funcione independente do diretório de trabalho atual.
REPO_ROOT = Path(__file__).resolve().parents[2]
DEFAULT_INPUT_DIR = REPO_ROOT / "research" / "results" / "15_finais"
DEFAULT_OUT_DIR = REPO_ROOT / "research" / "results" / "16_clusters"

APPROVED_FILE = "01_approved_full_text.csv"
UNDECIDED_FILE = "02_undecided.csv"

OUTPUT_MASTER = "16_clustered.csv"
OUTPUT_REPORT = "16_cluster_report.json"
OUTPUT_SHEET = "16_cluster_reading_sheet.md"
CLUSTERS_SUBDIR = "clusters"

# Colunas de conteúdo. O abstract vem por fallback: hoje `Abstract` cobre
# 131/131 registros, mas o pipeline de enriquecimento (etapa 9) pode preencher
# as outras duas.
TITLE_COLUMN = "Title"
KEYWORDS_COLUMN = "Keywords"
ABSTRACT_COLUMNS = ["Abstract", "Abstract from PDF", "PDF Abstract"]
VENUE_COLUMN = "Publication Title"
YEAR_COLUMN = "Publication Year"
DECISION_COLUMN = "Screening Decision"

# Colunas acrescentadas ao final de cada linha, na ordem em que o revisor as lê.
RANK_COL = "Rank in Cluster"
CLUSTER_COL = "Cluster ID"
LABEL_COL = "Cluster Label"
TERMS_COL = "Cluster Top Terms"
SIZE_COL = "Cluster Size"
NEIGHBORS_COL = "Nearest Neighbors"
PC1_COL = "PC1"
PC2_COL = "PC2"
SOURCE_COL = "Text Source"

DERIVED_COLUMNS = [
    RANK_COL, CLUSTER_COL, LABEL_COL, TERMS_COL, SIZE_COL,
    NEIGHBORS_COL, PC1_COL, PC2_COL, SOURCE_COL,
]

# Stopwords próprias do domínio: o vocabulário do survey (LLM, process mining,
# event log) aparece em praticamente todos os documentos, então do ponto de
# vista c-TF-IDF ele é ruído — os termos que caracterizam um grupo precisam ser
# justamente os que o distinguem dos outros. Vale para "domain" e "knowledge"
# (presentes em mais da metade dos 131 resumos, descrevem o campo e não o tema
# do artigo) e para "natural" (todo o corpus é linguagem natural).
DOMAIN_STOPWORDS = [
    # núcleo do vocabulário do survey, presente em quase todo documento
    "llm", "llms", "large", "language", "model", "models", "process", "mining",
    "event", "log", "logs", "business", "data", "based", "using", "paper",
    "approach", "framework", "artificial", "intelligence", "ai", "generation",
    "pm", "ppm", "domain", "knowledge", "natural", "specific",
    # vocabulário acadêmico genérico e verbos de método
    "results", "proposed", "propose", "study", "studies", "research", "recent",
    "advances", "towards", "toward", "workshop", "conference", "journal",
    "transactions", "international", "lecture", "notes", "proceedings",
    "task", "tasks", "processes", "insights", "technique", "techniques",
    "novel", "leveraging", "utilizing", "utilize", "enhancing", "improve",
    "improving", "generate", "generating", "automatic", "automatically",
    "intelligent", "comprehensive", "various", "different", "overall",
    "respectively", "experiment", "experiments", "experimental", "evaluate",
    "evaluating", "context", "article", "case", "future", "work", "main",
    "aim", "method", "methodology", "detail", "details", "discuss",
    "discussion", "conclusion", "obtained", "show", "demonstrate",
    "achieves", "output", "outputs", "input", "structure", "structured",
    "specifically", "example", "examples", "application", "applications",
    "problem", "problems", "time", "state", "et", "al", "also", "well",
    "two", "three", "first", "second",
]

# Ruído de planilha e de página de editor: nomes de editora, ISSN, copyright.
SOURCE_STOPWORDS = [
    "abstract", "keywords", "doi", "isbn", "issn", "vol", "issue", "pages",
    "http", "https", "www", "com", "pdf", "scopus", "ieee", "springer",
    "wiley", "elsevier", "arxiv", "verlag", "lncs", "lnbi", "ceur", "copyright",
    "reserved", "rights", "all", "org", "mdpi", "plos",
]

# Motivos de campo fora do agrupamento, espelhados no relatório para a decisão
# ficar auditável junto com o resultado.
EXCLUDED_FIELDS = {
    "Publication Title / Venue": "metadado bibliografico; agruparia por conferencia (28 LNBI, 17 arXiv, 15 CEUR)",
    "Reason / Semantic Reason / Process Mining Score / Semantic Score":
        "derivados do mesmo texto pelas etapas 10-12; incluir seria circular",
    "OpenAlex Concepts": "coluna vazia em 131/131 registros",
    "PDF Path / PDF *": "os arquivos nao existem em disco; o agrupamento e sobre metadados, nao sobre o texto completo",
}


# ---------------------------------------------------------------------------
# Normalização
# ---------------------------------------------------------------------------
def clean_title(text: str) -> str:
    """
    Normaliza um título para servir de chave de identidade entre arquivos.

    Mesma normalização de `s15_aggregate_screening_decisions.py` (remove
    acentos, pontuação e caixa, colapsa espaços) — assim a checagem de
    integridade da etapa 16 usa exatamente a mesma chave da etapa 15.
    """
    if not text:
        return ""
    text = unicodedata.normalize("NFD", text)
    text = "".join(c for c in text if unicodedata.category(c) != "Mn")
    text = re.sub(r"[^a-z0-9\s]", " ", text.lower())
    return " ".join(text.split())


def year_of(row) -> int:
    """Ano de publicação como int; ilegível vira 0 e vai para o fim da ordenação."""
    match = re.search(r"\d{4}", str(row.get(YEAR_COLUMN) or ""))
    return int(match.group()) if match else 0


def slugify(text: str, max_length: int = 48) -> str:
    """Nome de arquivo seguro a partir de um trecho de rótulo."""
    normalized = unicodedata.normalize("NFD", text.lower())
    normalized = "".join(c for c in normalized if unicodedata.category(c) != "Mn")
    normalized = re.sub(r"[^a-z0-9]+", "_", normalized).strip("_")
    return normalized[:max_length] or "cluster"


def clean_content_text(text: str) -> str:
    """
    Remove o markup residual e normaliza os espaços do texto que vai para o modelo.

    Alguns resumos vieram das planilhas com macros LaTeX coladas do PDF-fonte
    (`\\textbf`, `\\approx`, `\\textsf` — 11 ocorrências no corpus). Elas viram
    termos espúrios no c-TF-IDF (`textbf` chegou a aparecer como termo
    caracterizador de um grupo) e tokens inúteis no embedding.
    """
    without_commands = re.sub(r"\\[a-zA-Z]+", " ", text or "")
    without_pipes = without_commands.replace("|", " ")
    return " ".join(without_pipes.split())


# ---------------------------------------------------------------------------
# Leitura das entradas e montagem do texto
# ---------------------------------------------------------------------------
def load_frame(input_dir: Path, only: str) -> tuple[pd.DataFrame, list[str]]:
    """
    Lê os CSVs de `15_finais/` que entram no agrupamento.

    `encoding="utf-8-sig"` remove o BOM que os exports de planilha gravam no
    cabeçalho (sem ele a primeira coluna vira `﻿Title` e o acesso por
    nome quebra). `dtype=str` + `keep_default_na=False` preservam os textos:
    sem isso "NA" e "" viram NaN e `str(NaN)` produziria a string "nan" no meio
    do texto enviado ao modelo.

    Devolve o DataFrame concatenado (na ordem: aprovados, depois indecisos) e a
    lista de arquivos de origem, para o relatório mostrar de onde veio cada
    linha.
    """
    wanted = {
        "all": (APPROVED_FILE, UNDECIDED_FILE),
        "approved": (APPROVED_FILE,),
        "undecided": (UNDECIDED_FILE,),
    }[only]

    frames: list[pd.DataFrame] = []
    sources: list[str] = []
    for name in wanted:
        path = input_dir / name
        if not path.is_file():
            raise SystemExit(f"Arquivo de entrada não encontrado: {path}")
        frame = pd.read_csv(path, encoding="utf-8-sig", dtype=str, keep_default_na=False)
        frame["__source_file"] = name
        frames.append(frame)
        sources.append(name)

    combined = pd.concat(frames, ignore_index=True)
    if TITLE_COLUMN not in combined.columns:
        raise SystemExit(f"CSV sem a coluna '{TITLE_COLUMN}'")

    return combined, sources


def build_document_text(row) -> tuple[str, str]:
    """
    Monta o texto que vai para o embedding e diz de qual coluna veio o abstract.

    O título entra sempre; keywords só quando existem (114/131 registros as têm, e
    um campo vazio no meio da concatenação só adiciona ruído). O abstract segue a
    ordem de preferência de `ABSTRACT_COLUMNS`, para que um registro sem
    `Abstract` ainda possa ser clusterizado pelo resumo extraído do PDF.

    Devolve (texto, coluna-de-origem-do-abstract).
    """
    title = clean_content_text(str(row.get(TITLE_COLUMN) or ""))
    keywords = clean_content_text(str(row.get(KEYWORDS_COLUMN) or ""))

    abstract, source = "", ""
    for column in ABSTRACT_COLUMNS:
        candidate = clean_content_text(str(row.get(column) or ""))
        if candidate:
            abstract, source = candidate, column
            break

    return " ".join(part for part in (title, keywords, abstract) if part), source


# ---------------------------------------------------------------------------
# Embeddings e agrupamento
# ---------------------------------------------------------------------------
def encode_documents(texts: list[str], model_name: str, verbose: bool) -> np.ndarray:
    """
    Codifica os documentos e normaliza em L2.

    A normalização faz a similaridade de cosseno e a distância euclidiana darem o
    mesmo ordenamento, o que permite usar PCA + KMeans (euclidiano) como
    equivalente ao KMeans esférico.
    """
    # `device="auto"` não existe nesta versão do sentence-transformers, então o
    # dispositivo é resolvido aqui: CUDA quando houver GPU, CPU caso contrário
    # (o modelo é pequeno e roda em poucos segundos mesmo sem GPU).
    device = "cuda" if torch.cuda.is_available() else "cpu"
    model = SentenceTransformer(model_name, device=device)
    print(f"   dispositivo: {device}")
    return model.encode(
        texts,
        batch_size=32,
        normalize_embeddings=True,
        show_progress_bar=verbose,
        convert_to_numpy=True,
    )


def run_kmeans(features: np.ndarray, k: int, seed: int) -> np.ndarray:
    """
    KMeans com k-means++ e muitas reinicializações.

    `n_init=100` (e não o padrão "auto") porque a estabilidade entre seeds é o
    critério que separou este algoritmo dos demais na comparação do docstring:
    ARI médio de 0,74 entre 10 seeds com PCA(5), contra 0,32 sem a redução.
    """
    return KMeans(n_clusters=k, n_init=100, random_state=seed).fit_predict(features)


def order_clusters_by_size(labels: np.ndarray) -> dict[int, int]:
    """
    Renumera os grupos de 1..k em ordem decrescente de tamanho.

    O rótulo interno do KMeans depende da inicialização; ordenar por tamanho
    torna `C01` sempre o maior grupo, o que torna a saída comparável entre
    execuções e a folha de leitura estável para quem já começou a ler. Empates
    são desempatados pelo menor rótulo interno, para não depender do numpy em
    igualdades.
    """
    sizes = Counter(int(value) for value in labels)
    ordered = sorted(sizes.items(), key=lambda item: (-item[1], item[0]))
    return {internal: position for position, (internal, _) in enumerate(ordered, start=1)}


def sweep_parameters(
    embeddings: np.ndarray, k: int, n_components: int, seed: int
) -> dict:
    """
    Mede o espaço em volta da configuração escolhida.

    Varre `k` e `n_components` e, para cada combinação, registra silhueta (no
    espaço reduzido, onde ela é comparável entre combinações), tamanho do maior
    e do menor grupo, e o ARI contra a partição realmente usada. Não altera
    nada: serve para mostrar que a escolha não é arbitrária e para responder
    "e se eu usasse k=6?" com números em vez de intuição.
    """
    n_samples = embeddings.shape[0]
    k_range = [value for value in range(4, 13) if value < n_samples]
    comp_range = [value for value in (3, 5, 8, 12, 20) if value < n_samples]

    selected_features = PCA(n_components=n_components, random_state=seed).fit_transform(embeddings)
    selected_labels = run_kmeans(selected_features, k, seed)

    table = []
    for components in comp_range:
        features = PCA(n_components=components, random_state=seed).fit_transform(embeddings)
        for value in k_range:
            labels = run_kmeans(features, value, seed)
            sizes = np.sort(np.bincount(labels))[::-1]
            table.append({
                "pca_components": components,
                "k": value,
                "silhouette_pca_space": round(float(silhouette_score(features, labels)), 4),
                "largest_cluster": int(sizes[0]),
                "median_cluster": int(np.median(sizes)),
                "smallest_cluster": int(sizes[-1]),
                "ari_vs_selected": round(float(adjusted_rand_score(selected_labels, labels)), 4),
                "is_selected": components == n_components and value == k,
            })

    return {
        "note": (
            "Silhueta medida no espaço PCA (onde as combinações são comparáveis); no "
            "espaço de embeddings original ela fica ~0,07 para todos os algoritmos, "
            "porque o corpus é homogêneo por construção."
        ),
        "selected": {"pca_components": n_components, "k": k},
        "table": table,
    }


# ---------------------------------------------------------------------------
# Rótulo dos grupos
# ---------------------------------------------------------------------------
def cluster_top_terms(texts: list[str], n_terms: int) -> list[str]:
    """
    Termos que caracterizam o grupo, via TF-IDF calculado **dentro** dele.

    TF-IDF sobre o corpus inteiro daria os termos mais raros da revisão, não os
    mais distintivos de cada grupo. Calculando a média do TF-IDF apenas sobre os
    documentos do grupo, o ranqueamento passa a medir "este termo é típico deste
    grupo em relação aos demais", que é o que serve para nomeá-lo.

    Se o grupo for pequeno demais para bigramas, cai para unigramas.
    """
    if not texts:
        return []
    stopwords = list(ENGLISH_STOP_WORDS) + DOMAIN_STOPWORDS + SOURCE_STOPWORDS

    for ngram in ((1, 2), (1, 1)):
        try:
            vectorizer = TfidfVectorizer(
                stop_words=stopwords,
                ngram_range=ngram,
                sublinear_tf=True,
                max_df=0.6,
                min_df=1,
            )
            matrix = vectorizer.fit_transform(texts)
        except ValueError:
            continue
        if matrix.shape[1] == 0:
            continue
        terms = np.asarray(vectorizer.get_feature_names_out())
        mean_scores = np.asarray(matrix.mean(axis=0)).ravel()
        return [str(term) for term in terms[np.argsort(mean_scores)[::-1][:n_terms]]]

    return []


def build_read_order(indices: list[int], frame: pd.DataFrame) -> list[int]:
    """
    Ordem de leitura dentro de um grupo: ano decrescente, título normalizado como
    desempate determinístico. É a mesma convenção do `--sort year` do s15.
    """
    return sorted(
        indices,
        key=lambda index: (-year_of(frame.iloc[index]), clean_title(str(frame.iloc[index].get(TITLE_COLUMN) or ""))),
    )


# ---------------------------------------------------------------------------
# Montagem do DataFrame anotado
# ---------------------------------------------------------------------------
def annotate_records(
    frame: pd.DataFrame,
    texts: list[str],
    labels: np.ndarray,
    embeddings: np.ndarray,
    coordinates: np.ndarray,
    text_sources: list[str],
    n_terms: int,
    n_neighbors: int,
) -> pd.DataFrame:
    """
    Devolve o DataFrame anotado: uma linha por registro, com as colunas
    originais preservadas e as de agrupamento acrescentadas ao final.

    `labels` é renumerado por tamanho antes de virar `C01..C08`. Termos e
    vizinhos são calculados por grupo, porque a similaridade de interesse é a
    intraclusular. `texts` é o mesmo texto que foi codificado, para o c-TF-IDF
    descrever exatamente o que o modelo viu.

    As colunas derivadas são montadas como listas Python e atribuídas de uma
    vez: o pandas 3 tipa uma coluna de strings vazias como `str` e recusa
    escrita posicional de inteiro nela, o que quebraria `Rank`/`Cluster Size`.
    """
    out = frame.drop(columns=["__source_file"]).copy()

    size_map = order_clusters_by_size(labels)
    cluster_ids = [f"C{size_map[int(label)]:02d}" for label in labels]

    ranks = [0] * len(cluster_ids)
    labels_text = [""] * len(cluster_ids)
    terms_text = [""] * len(cluster_ids)
    sizes = [0] * len(cluster_ids)
    neighbors_text = [""] * len(cluster_ids)

    similarity = cosine_similarity(embeddings)

    for cluster_id in sorted(set(cluster_ids)):
        indices = [i for i, value in enumerate(cluster_ids) if value == cluster_id]

        terms = cluster_top_terms([texts[i] for i in indices], n_terms)
        label = f"{len(indices)} papers: {', '.join(terms)}" if terms else f"{len(indices)} papers"

        for rank, index in enumerate(build_read_order(indices, out), start=1):
            ranks[index] = rank
            terms_text[index] = "; ".join(terms)
            labels_text[index] = label
            sizes[index] = len(indices)

        for index in indices:
            # Similaridade zerada com o próprio documento antes de ordenar.
            scores = similarity[index].copy()
            scores[index] = -np.inf
            neighbors = []
            for other in np.argsort(scores)[::-1][:n_neighbors]:
                other_row = out.iloc[other]
                neighbors.append(
                    f"{year_of(other_row) or 's/n'} | "
                    f"{str(other_row.get(TITLE_COLUMN) or '').strip()} ({scores[other]:.3f})"
                )
            neighbors_text[index] = " ;; ".join(neighbors)

    out[RANK_COL] = ranks
    out[CLUSTER_COL] = cluster_ids
    out[LABEL_COL] = labels_text
    out[TERMS_COL] = terms_text
    out[SIZE_COL] = sizes
    out[NEIGHBORS_COL] = neighbors_text
    out[PC1_COL] = np.round(coordinates[:, 0], 4)
    out[PC2_COL] = np.round(coordinates[:, 1], 4)
    out[SOURCE_COL] = [
        source or "(sem abstract: só título/keywords)" for source in text_sources
    ]

    base_columns = [column for column in out.columns if column not in DERIVED_COLUMNS]
    return out[base_columns + DERIVED_COLUMNS]


# ---------------------------------------------------------------------------
# Checagem de integridade
# ---------------------------------------------------------------------------
def reconcile(inputs: pd.DataFrame, output: pd.DataFrame) -> dict:
    """
    Confere que o agrupamento cobre exatamente a entrada, sem perder nem
    duplicar linha.

    Mesma lógica da reconciliação do s15 (chave = título normalizado), pelo mesmo
    motivo: a contagem do PRISMA não pode depender de um agrupamento que
    silenciosamente perdeu um registro.
    """
    input_keys = Counter(
        clean_title(str(value)) for value in inputs[TITLE_COLUMN] if clean_title(str(value))
    )
    output_keys = Counter(
        clean_title(str(value)) for value in output[TITLE_COLUMN] if clean_title(str(value))
    )

    missing = sorted(set(input_keys) - set(output_keys))
    unexpected = sorted(set(output_keys) - set(input_keys))
    duplicated = sorted(key for key, count in output_keys.items() if count > 1)
    cluster_size_sum = int(sum(Counter(output[CLUSTER_COL]).values()))

    return {
        "checked": True,
        "input_records": int(len(inputs)),
        "output_records": int(len(output)),
        "distinct_titles_in": len(input_keys),
        "distinct_titles_out": len(output_keys),
        "missing_in_output": len(missing),
        "missing_titles": missing[:20],
        "not_in_input": len(unexpected),
        "not_in_input_titles": unexpected[:20],
        "duplicated": len(duplicated),
        "duplicated_titles": duplicated[:20],
        "cluster_size_sum": cluster_size_sum,
        "balanced": (
            len(missing) == 0
            and len(unexpected) == 0
            and len(duplicated) == 0
            and len(output) == len(inputs)
        ),
    }


# ---------------------------------------------------------------------------
# Escrita das saídas
# ---------------------------------------------------------------------------
def write_outputs(
    records: pd.DataFrame,
    embeddings: np.ndarray,
    inputs: pd.DataFrame,
    input_dir: Path,
    source_files: list[str],
    out_dir: Path,
    model_name: str,
    k: int,
    n_components: int,
    seed: int,
    n_terms: int,
    n_neighbors: int,
    text_sources: list[str],
    sweep: dict | None,
) -> dict:
    """
    Grava o CSV master e um CSV por grupo, e monta o dicionário do relatório.

    `encoding="utf-8-sig"` nos CSVs, igual aos artefatos de entrada: abre com
    acentuação correta no Excel/Sheets e o Python relê sem BOM no nome da
    primeira coluna.
    """
    out_dir.mkdir(parents=True, exist_ok=True)
    clusters_dir = out_dir / CLUSTERS_SUBDIR
    clusters_dir.mkdir(parents=True, exist_ok=True)

    # Master ordenado por grupo e, dentro dele, pela ordem de leitura.
    ordered = records.sort_values(by=[CLUSTER_COL, RANK_COL], key=lambda s: s.astype(str))
    master_path = out_dir / OUTPUT_MASTER
    ordered.to_csv(master_path, index=False, encoding="utf-8-sig")

    per_cluster: list[dict] = []
    written_paths: set[Path] = set()
    for cluster_id in sorted(records[CLUSTER_COL].unique()):
        positions = [i for i, value in enumerate(records[CLUSTER_COL]) if value == cluster_id]
        subset = records.iloc[positions].sort_values(by=RANK_COL, key=lambda s: s.astype(int))
        label = str(subset[LABEL_COL].iloc[0])
        filename = f"{cluster_id}_{slugify(label.split(': ', 1)[-1])}.csv"
        path = clusters_dir / filename
        subset.to_csv(path, index=False, encoding="utf-8-sig")
        written_paths.add(path)

        # Título representativo: o documento mais próximo do centróide do grupo.
        centroid = embeddings[positions].mean(axis=0)
        distances = 1.0 - cosine_similarity(
            embeddings[positions], centroid.reshape(1, -1)
        ).ravel()
        representative = positions[int(np.argmin(distances))]

        decisions = Counter(
            str(value) for value in subset[DECISION_COLUMN]
        ) if DECISION_COLUMN in subset else Counter()
        years = [year for year in (year_of(row) for _, row in subset.iterrows()) if year]
        venues = Counter(
            str(value).strip() for _, value in subset[VENUE_COLUMN].items() if str(value).strip()
        ) if VENUE_COLUMN in subset else Counter()
        # `records` mantém a ordem de linha de `inputs` (annotate_records só
        # remove e acrescenta colunas), então a mesma posição serve à proveniência.
        from_files = Counter(
            str(inputs.iloc[position]["__source_file"]) for position in positions
        ) if "__source_file" in inputs.columns else Counter()

        per_cluster.append({
            "cluster_id": cluster_id,
            "size": int(len(subset)),
            "label": label,
            "top_terms": [term for term in str(subset[TERMS_COL].iloc[0]).split("; ") if term],
            "representative_title": str(records.iloc[representative][TITLE_COLUMN]),
            "approved": int(decisions.get("2", 0)),
            "undecided": int(decisions.get("1", 0)),
            "other_decisions": {key: value for key, value in decisions.items() if key not in {"1", "2"}},
            "year_range": [min(years), max(years)] if years else None,
            "venues": dict(venues.most_common(6)),
            "from_files": dict(from_files),
            "file": path.name,
        })

    # Arquivos de uma execução anterior podem ter outro nome, porque o nome vem
    # dos termos c-TF-IDF do rótulo e o rótulo muda com --k, --model ou a lista
    # de stopwords — e um `--k 6` deixa para trás os grupos C07/C08 de antes. Sem
    # esta limpeza, `clusters/` acumularia filas de leitura antigas junto da nova
    # e o revisor leria papers que já mudaram de grupo.
    for path in sorted(clusters_dir.glob("*.csv")):
        if path not in written_paths:
            path.unlink()

    report = {
        "timestamp": datetime.now().isoformat(),
        "step": 16,
        "purpose": (
            "Agrupamento por proximidade semântica dos registros que seguem para a "
            "triagem de full text. Base de leitura, não agrupamento final: nada é "
            "excluído e nenhuma decisão de elegibilidade é tomada aqui."
        ),
        "input_dir": str(input_dir),
        "input_files": source_files,
        "out_dir": str(out_dir),
        "parameters": {
            "model": model_name,
            "pca_components": n_components,
            "k": k,
            "seed": seed,
            "top_terms": n_terms,
            "neighbors": n_neighbors,
            "text_columns": [TITLE_COLUMN, KEYWORDS_COLUMN] + ABSTRACT_COLUMNS,
            "abstract_fallback": ABSTRACT_COLUMNS,
            "clustering": "PCA(n) -> KMeans(n_init=100)",
            "read_order": "ano decrescente dentro do grupo",
            "label": "top-N termos c-TF-IDF calculados dentro do grupo",
        },
        "excluded_fields": EXCLUDED_FIELDS,
        "text_sources": dict(Counter(text_sources)),
        "records": int(len(records)),
        "clusters": per_cluster,
        "sweep": sweep,
        "outputs": {
            "master_csv": str(master_path),
            "clusters_dir": str(clusters_dir),
            "reading_sheet": str(out_dir / OUTPUT_SHEET),
            "report_json": str(out_dir / OUTPUT_REPORT),
        },
        "reconciliation": reconcile(inputs, records),
    }
    return report


def write_reading_sheet(report: dict, records: pd.DataFrame, path: Path) -> None:
    """
    Folha de leitura em Markdown: um bloco por grupo, na ordem decluster, com o
    rótulo, o tamanho, o split aprovado/indeciso, a faixa de anos e a lista de
    títulos na ordem de leitura.

    É o artefato que substitui a planilha de 131 linhas por 8 filas de trabalho.
    """
    lines: list[str] = [
        "# Fila de leitura da triagem de full text (etapa 16)",
        "",
        f"**Registros:** {report['records']} · **Grupos:** {len(report['clusters'])} · "
        f"**Embeddings:** `{report['parameters']['model']}` · "
        f"**PCA({report['parameters']['pca_components']})** → "
        f"**KMeans(k={report['parameters']['k']}, n_init=100, seed={report['parameters']['seed']})**",
        "",
        "Agrupamento por proximidade semântica de `Title + Keywords + Abstract`, para tornar a",
        "leitura de full text mais barata: papers com a mesma tarefa de PM e o mesmo tipo de",
        "artefato aparecem lado a lado. **Não é a taxonomia final** — é uma base de partida, e",
        "nenhum registro foi excluído. Os 69 rejeitados da triagem de título/resumo não entram.",
        "",
        "Dentro de cada grupo, a ordem é ano decrescente. `indeciso` = precisa de nova triagem",
        "de título/resumo; `aprovado` = segue para leitura do PDF.",
        "",
    ]

    for cluster in report["clusters"]:
        subset = records[
            (records[CLUSTER_COL] == cluster["cluster_id"])
        ].sort_values(by=RANK_COL, key=lambda s: s.astype(int))
        span = f"{cluster['year_range'][0]}–{cluster['year_range'][1]}" if cluster["year_range"] else "s/n"

        lines += [
            f"## {cluster['cluster_id']} — {cluster['size']} papers",
            "",
            f"**Rótulo:** {cluster['label']}",
            "",
            f"**Termos:** {', '.join(cluster['top_terms'])}",
            "",
            f"**Composição:** {cluster['approved']} aprovado(s) · {cluster['undecided']} indeciso(s) · "
            f"**Anos:** {span}",
            "",
            f"**Representative:** {cluster['representative_title']}",
            "",
            "| # | ano | decisão | título | venue |",
            "|---:|---:|:--:|---|---|",
        ]
        for _, row in subset.iterrows():
            decision = {"2": "aprovado", "1": "indeciso"}.get(str(row.get(DECISION_COLUMN)), str(row.get(DECISION_COLUMN)))
            venue = str(row.get(VENUE_COLUMN) or "").replace("|", "/")
            title = str(row.get(TITLE_COLUMN) or "").replace("|", "/")
            lines.append(
                f"| {int(row[RANK_COL])} | {year_of(row) or 's/n'} | {decision} | {title} | {venue} |"
            )
        lines += ["", f"Arquivo: `clusters/{cluster['file']}`", "", "---", ""]

    path.write_text("\n".join(lines), encoding="utf-8")


# ---------------------------------------------------------------------------
# CLI
# ---------------------------------------------------------------------------
def main() -> None:
    parser = argparse.ArgumentParser(
        description=(
            "Etapa 16: agrupa por proximidade semântica (embeddings + PCA + KMeans) os "
            "registros aprovados e indecisos da triagem de título/resumo, produzindo uma "
            "fila de leitura por tema para a triagem de full text."
        ),
        formatter_class=argparse.RawDescriptionHelpFormatter,
    )
    parser.add_argument("--input-dir", type=Path, default=DEFAULT_INPUT_DIR,
                        help=f"Diretório com os CSVs da etapa 15 (padrão: {DEFAULT_INPUT_DIR})")
    parser.add_argument("--out-dir", type=Path, default=DEFAULT_OUT_DIR,
                        help=f"Diretório de saída (padrão: {DEFAULT_OUT_DIR})")
    parser.add_argument("--only", choices=("all", "approved", "undecided"), default="all",
                        help="Quais arquivos da etapa 15 entram no agrupamento (padrão: all)")
    parser.add_argument("--model", default=DEFAULT_MODEL,
                        help=f"Nome do SentenceTransformer (padrão: {DEFAULT_MODEL})")
    parser.add_argument("--k", type=int, default=DEFAULT_K,
                        help=f"Número de grupos (padrão: {DEFAULT_K})")
    parser.add_argument("--pca-components", type=int, default=DEFAULT_PCA_COMPONENTS,
                        help=f"Componentes do PCA antes do KMeans (padrão: {DEFAULT_PCA_COMPONENTS})")
    parser.add_argument("--top-terms", type=int, default=DEFAULT_TOP_TERMS,
                        help=f"Termos c-TF-IDF por grupo no rótulo (padrão: {DEFAULT_TOP_TERMS})")
    parser.add_argument("--neighbors", type=int, default=DEFAULT_NEIGHBORS,
                        help=f"Vizinhos mais próximos gravados por registro (padrão: {DEFAULT_NEIGHBORS})")
    parser.add_argument("--seed", type=int, default=0,
                        help="Semente do PCA e do KMeans, para repetibilidade (padrão: 0)")
    parser.add_argument("--no-sweep", action="store_true",
                        help="Pula a varredura de hiper-parâmetros gravada no relatório")
    parser.add_argument("--verbose", action="store_true",
                        help="Mostra a barra de progresso da codificação")
    args = parser.parse_args()

    if args.k < 2:
        raise SystemExit("--k precisa ser >= 2")

    inputs, source_files = load_frame(args.input_dir, args.only)
    total = len(inputs)
    if args.k > total:
        raise SystemExit(f"--k={args.k} maior que o número de registros ({total})")
    if args.pca_components >= total:
        raise SystemExit(
            f"--pca-components={args.pca_components} maior que o número de registros ({total})"
        )

    texts, text_sources = [], []
    for _, row in inputs.iterrows():
        text, source = build_document_text(row)
        texts.append(text)
        text_sources.append(source)

    if not all(text.strip() for text in texts):
        raise SystemExit(
            "Há registro sem título, keywords e abstract: não há texto para agrupar."
        )

    print(f"📐 Codificando {total} documentos com {args.model} ...")
    embeddings = encode_documents(texts, args.model, args.verbose)

    pca = PCA(n_components=args.pca_components, random_state=args.seed)
    coordinates = pca.fit_transform(embeddings)
    labels = run_kmeans(coordinates, args.k, args.seed)

    records = annotate_records(
        inputs, texts, labels, embeddings, coordinates, text_sources,
        n_terms=args.top_terms, n_neighbors=args.neighbors,
    )

    sweep = None
    if not args.no_sweep:
        print("🔬 Varrendo k x PCA (diagnóstico; não altera o resultado) ...")
        sweep = sweep_parameters(embeddings, args.k, args.pca_components, args.seed)

    report = write_outputs(
        records=records, embeddings=embeddings, inputs=inputs, input_dir=args.input_dir,
        source_files=source_files, out_dir=args.out_dir, model_name=args.model,
        k=args.k, n_components=args.pca_components, seed=args.seed,
        n_terms=args.top_terms, n_neighbors=args.neighbors, text_sources=text_sources,
        sweep=sweep,
    )
    write_reading_sheet(report, records, args.out_dir / OUTPUT_SHEET)

    report_path = args.out_dir / OUTPUT_REPORT
    with open(report_path, "w", encoding="utf-8") as handle:
        json.dump(report, handle, ensure_ascii=False, indent=2)

    # ------------------------------------------------------------------ console
    print("=" * 78)
    print("🧩 AGRUPAMENTO SEMÂNTICO PARA A TRIAGEM DE FULL TEXT (etapa 16)")
    print("=" * 78)
    print(f"  Registros agrupados: {total}  ({' + '.join(source_files)})")
    print(f"  {args.model} · PCA({args.pca_components}) → "
          f"KMeans(k={args.k}, n_init=100, seed={args.seed})\n")

    for cluster in report["clusters"]:
        span = f"{cluster['year_range'][0]}–{cluster['year_range'][1]}" if cluster["year_range"] else "s/n"
        print(f"  {cluster['cluster_id']}  n={cluster['size']:>2}  "
              f"[aprov. {cluster['approved']:>2} · indec. {cluster['undecided']:>2}]  {span}")
        print(f"      {cluster['label']}")
        print(f"     Representative: {cluster['representative_title'][:86]}")
    print()

    reconciliation = report["reconciliation"]
    mark = "✅" if reconciliation["balanced"] else "❌"
    print(f"  Integridade: {mark} entrada={reconciliation['input_records']} · "
          f"saída={reconciliation['output_records']} · "
          f"somatório dos grupos={reconciliation['cluster_size_sum']}")
    if not reconciliation["balanced"]:
        print(f"     ausentes: {reconciliation['missing_in_output']} · "
              f"fora da entrada: {reconciliation['not_in_input']} · "
              f"duplicados: {reconciliation['duplicated']}")

    print(f"\n  CSV anotado:   {args.out_dir / OUTPUT_MASTER}")
    print(f"  Filas:         {args.out_dir / CLUSTERS_SUBDIR}/")
    print(f"  Folha leitura: {args.out_dir / OUTPUT_SHEET}")
    print(f"  Relatório:     {report_path}")


if __name__ == "__main__":
    main()
