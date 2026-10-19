#!/usr/bin/env python3
# research/scripts/s12_analyze_relevance_divergence.py
"""
s12_analyze_relevance_divergence.py
---------------------------------
Etapa 12 do pipeline: analisa convergências e divergências entre as duas
avaliações de relevância de um mesmo conjunto de documentos:

    "Related to Survey"      -> avaliação por termos  (etapa 10)
    "Semantically Relevant"  -> avaliação semântica   (etapa 11)

Para cada documento classifica em uma das 4 categorias (matriz de confusão):

    Convergências:
        - Ambos relevantes          (True  / True )
        - Ambos não relevantes      (False / False)
    Divergências:
        - Termos sim / Semântica não (True  / False)
        - Termos não / Semântica sim (False / True )

Além do resumo quantitativo, o script:
    - Calcula estatísticas de "Semantic Score" por categoria;
    - Cruza as categorias por ano de publicação e tipo de documento;
    - Lista os documentos divergentes em detalhe;
    - Exporta um CSV anotado com a coluna "Relevance Category";
    - Opcionalmente (--with-theme-match) re-encoda apenas os documentos
      divergentes para apontar qual frase-tema mais se aproximou de cada um.

Uso:
    python s12_analyze_relevance_divergence.py <csv_avaliado> [--out-dir DIR] \
        [--output NOME.csv] [--limit N] [--with-theme-match] [--verbose]

Entrada : research/results/11_unified_semantic_evaluated.csv (etapa 11)
Saída   : research/results/12_unified_categories.csv

Este módulo também é importado pela etapa 13
(`s13_split_relevance_categories.py`) para as listas canônicas
CONVERGENT/DIVERGENT — daí o prefixo `s12_` (módulo Python não pode
começar com dígito).

Dependências:
    pip install pandas numpy sentence-transformers
"""

import argparse
import sys
from pathlib import Path

import numpy as np
import pandas as pd
from sklearn.metrics.pairwise import cosine_similarity
from sentence_transformers import SentenceTransformer


BOOLEAN_TRUE = {"true", "1", "yes"}


def to_bool(value) -> bool:
    """Converte valor de coluna (str) em booleano."""
    return str(value).strip().lower() in BOOLEAN_TRUE


def classify(term: bool, sem: bool) -> str:
    """Retorna a categoria da matriz de confusão para o par de avaliações."""
    if term and sem:
        return "Ambos relevantes"
    if not term and not sem:
        return "Ambos não relevantes"
    if term and not sem:
        return "Termos sim / Semântica não"
    return "Termos não / Semântica sim"


CONVERGENT = {"Ambos relevantes", "Ambos não relevantes"}
DIVERGENT = {"Termos sim / Semântica não", "Termos não / Semântica sim"}

# Saída padrão da etapa, enumerada com o número da etapa. A entrada é passada
# como argumento posicional (padrão do fluxo: a saída da etapa 11).
DEFAULT_INPUT = "research/results/11_unified_semantic_evaluated.csv"
DEFAULT_OUTPUT = "research/results/12_unified_categories.csv"


def load_csv(path: Path) -> pd.DataFrame:
    df = pd.read_csv(path, encoding="utf-8", dtype=str, keep_default_na=False)
    required = {"Related to Survey", "Semantically Relevant"}
    missing = required - set(df.columns)
    if missing:
        sys.exit(f"❌ CSV não contém as colunas: {', '.join(sorted(missing))}")
    if "Semantic Score" in df.columns:
        df["Semantic Score"] = pd.to_numeric(df["Semantic Score"], errors="coerce")
    df["Related to Survey"] = df["Related to Survey"].map(to_bool)
    df["Semantically Relevant"] = df["Semantically Relevant"].map(to_bool)
    df["Relevance Category"] = [
        classify(term, sem)
        for term, sem in zip(df["Related to Survey"], df["Semantically Relevant"])
    ]
    return df


def fmt(value, ndigits: int = 3) -> str:
    """Formata número para exibição (ou '' quando NaN)."""
    if value is None or (isinstance(value, float) and np.isnan(value)):
        return ""
    return f"{value:.{ndigits}f}"


def best_theme_sentence(row, model, theme_embeddings) -> str:
    """Retorna a frase-tema mais similar ao texto do documento."""
    parts = [row.get("Title") or "", row.get("Keywords") or ""]
    abstract = str(row.get("Abstract") or "").strip()
    if not abstract:
        abstract = str(row.get("Abstract from PDF") or "").strip()
    parts.append(abstract)
    text = " ".join(parts)
    if not text.strip():
        return ""
    emb = model.encode([text], show_progress_bar=False)
    sims = cosine_similarity(emb, theme_embeddings)[0]
    best = int(np.argmax(sims))
    return f"[{sims[best]:.3f}] {THEME_SENTENCES[best]}"


def print_header(title: str, width: int = 72):
    print(f"\n{'=' * width}\n{title}\n{'=' * width}")


def report(df: pd.DataFrame, out_dir: Path, args):
    total = len(df)
    n_terms = df["Related to Survey"].sum()
    n_sem = df["Semantically Relevant"].sum()
    counts = df["Relevance Category"].value_counts()

    n_convergent = counts.reindex(CONVERGENT).fillna(0).sum()
    n_divergent = counts.reindex(DIVERGENT).fillna(0).sum()

    print_header("1. Visão geral")
    print(f"  Documentos analisados:        {total}")
    print(f"  Relevantes por termos:        {n_terms} ({100 * n_terms / total:.1f}%)")
    print(f"  Relevantes por semântica:     {n_sem} ({100 * n_sem / total:.1f}%)")

    print_header("2. Matriz de confusão (termos x semântica)")
    cross = pd.crosstab(
        df["Related to Survey"],
        df["Semantically Relevant"],
        rownames=["Related to Survey (termos)"],
        colnames=["Semantically Relevant (semântica)"],
    )
    cross.index = ["Não", "Sim"]
    cross.columns = ["Não", "Sim"]
    print(cross.to_string())

    print_header("3. Convergências e divergências")
    for cat in CONVERGENT:
        n = int(counts.get(cat, 0))
        print(f"  ✓ Convergente | {cat:<28} {n:>4} ({100 * n / total:.1f}%)")
    for cat in DIVERGENT:
        n = int(counts.get(cat, 0))
        print(f"  ✗ Divergente  | {cat:<28} {n:>4} ({100 * n / total:.1f}%)")
    print(f"\n  Total convergente: {int(n_convergent)} ({100 * n_convergent / total:.1f}%)")
    print(f"  Total divergente:  {int(n_divergent)} ({100 * n_divergent / total:.1f}%)")

    print_header("4. Distribuição do Semantic Score por categoria")
    if "Semantic Score" in df.columns:
        stats = (
            df.groupby("Relevance Category")["Semantic Score"]
            .agg(n="size", mediana="median", media="mean", min="min", max="max")
            .reindex(sorted(set(CONVERGENT) | set(DIVERGENT)))
        )
        stats["desvio"] = df.groupby("Relevance Category")["Semantic Score"].std()
        print(stats.round(3).to_string())
        print("\n  Nota: a semântica é avaliada com limiar fixo; a categoria")
        print("  'Termos sim / Semântica não' tende a ficar logo abaixo do limiar.")
    else:
        print("  (coluna 'Semantic Score' não encontrada)")

    if "Publication Year" in df.columns:
        print_header("5. Categorias por ano de publicação")
        pivot = (
            df.groupby("Relevance Category")
            .apply(lambda g: g.groupby("Publication Year").size())
            .unstack(fill_value=0)
            .reindex(sorted(set(CONVERGENT) | set(DIVERGENT)))
        )
        print(pivot.to_string())

    if "Document Type" in df.columns:
        print_header("6. Categorias por tipo de documento")
        pivot = (
            df.groupby("Relevance Category")
            .apply(lambda g: g.groupby("Document Type").size())
            .unstack(fill_value=0)
            .reindex(sorted(set(CONVERGENT) | set(DIVERGENT)))
        )
        print(pivot.to_string())

    print_header("7. Documentos divergentes em detalhe")
    divergent = df[df["Relevance Category"].isin(DIVERGENT)]
    divergent = divergent.sort_values("Semantic Score", ascending=False)

    model = None
    theme_embeddings = None
    if args.with_theme_match and len(divergent) > 0:
        print(f"🔍 Carregando modelo semântico para frase-tema mais próxima: {args.model}")
        model = SentenceTransformer(args.model)
        theme_embeddings = model.encode(THEME_SENTENCES, show_progress_bar=False)

    shown = 0
    for _, row in divergent.iterrows():
        if shown >= args.limit:
            break
        title = str(row.get("Title") or "")[:80]
        year = row.get("Publication Year") or ""
        doi = row.get("DOI") or ""
        score = fmt(row.get("Semantic Score"))
        print(f"\n  [{row['Relevance Category']}] {title}")
        print(f"      Ano: {year:<6} DOI: {doi}")
        print(f"      Semantic Score: {score:<8} Termos: {str(row['Related to Survey']):<5} "
              f"Semântica: {str(row['Semantically Relevant'])}")
        print(f"      Motivo (termos):     {row.get('Reason') or ''}")
        print(f"      Motivo (semântica):  {row.get('Semantic Reason') or ''}")
        if theme_embeddings is not None and model is not None:
            print(f"      Frase-tema mais próxima: {best_theme_sentence(row, model, theme_embeddings)}")
        shown += 1
    if len(divergent) == 0:
        print("  (nenhum documento divergente)")
    elif shown < len(divergent):
        print(f"\n  ... e mais {len(divergent) - shown} documentos. Use --limit para ver todos.")

    # Exporta CSV anotado
    # Nome de saída explícito (enumerado com a etapa) em vez de derivado do
    # nome da entrada, para preservar a convenção `NN_descricao.csv`.
    out_csv = out_dir / args.output.name
    df.to_csv(out_csv, index=False, encoding="utf-8")
    print(f"\n✅ CSV anotado exportado: {out_csv}")


def main():
    parser = argparse.ArgumentParser(
        description="Etapa 12: analisa convergências e divergências entre a avaliação por "
                    "termos (Related to Survey) e por semântica (Semantically Relevant)."
    )
    parser.add_argument("csv_in", type=Path, default=Path(DEFAULT_INPUT),
                        help="CSV avaliado (padrão: research/results/11_unified_semantic_evaluated.csv, etapa 11)")
    parser.add_argument("--out-dir", type=Path, default=None,
                        help="Diretório de saída (padrão: mesmo diretório do CSV)")
    parser.add_argument("--output", type=Path, default=Path(DEFAULT_OUTPUT),
                        help="Nome do CSV anotado (padrão: research/results/12_unified_categories.csv)")
    parser.add_argument("--limit", type=int, default=20,
                        help="Quantos documentos divergentes listar em detalhe (padrão: 20)")
    parser.add_argument("--with-theme-match", action="store_true",
                        help="Carrega o modelo e aponta a frase-tema mais próxima de cada "
                             "documento divergente (mais lento)")
    parser.add_argument("--model", type=str, default="all-MiniLM-L6-v2",
                        help="Nome do modelo SentenceTransformer para --with-theme-match")
    parser.add_argument("--verbose", action="store_true",
                        help="Imprime progresso")
    args = parser.parse_args()

    if not args.csv_in.is_file():
        sys.exit(f"❌ Arquivo não encontrado: {args.csv_in}")

    out_dir = args.out_dir or args.csv_in.parent
    out_dir.mkdir(parents=True, exist_ok=True)

    df = load_csv(args.csv_in)
    report(df, out_dir, args)


THEME_SENTENCES = [
    # (espelhado na etapa 11; usado apenas com --with-theme-match)
    "Using large language models for process mining",
    "Process discovery with generative AI",
    "Conformance checking using foundation models",
    "Event log analysis enhanced by LLMs",
    "LLM-based process enhancement techniques",
    "GPT applied to business process modeling",
    "Foundation models in workflow automation",
    "Semantic understanding of event logs via transformers",
    "Prompt engineering for process mining tasks",
    "Retrieval-augmented generation for event log analysis",
    "Using generative AI to infer process models from logs",
    "LLM-driven discovery of business processes",
    "Automatic extraction of process models using LLMs",
    "Large language models in business process management",
    "AI-powered conformance checking using LLMs",
    "Process mining with natural language processing and LLMs",
    "Applying foundation models to improve process discovery accuracy",
    "Generative AI for identifying anomalies in event logs",
    "LLM techniques for workflow modeling",
    "Large language model applications in BPM",
    "Foundation models supporting process mining tasks",
    "GPT and process discovery integration",
    "Natural language processing for business process analysis with LLMs",
    "Leveraging generative AI to analyze event logs",
    "Using machine learning, especially LLMs, in process mining",
    "Transformers and their use in detecting process patterns",
]


if __name__ == "__main__":
    main()
