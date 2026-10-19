#!/usr/bin/env python3
# research/scripts/s11_evaluate_semantic_relevance.py
"""
s11_evaluate_semantic_relevance.py
-------------------------------
Etapa 11 do pipeline: filtro SEMÂNTICO (por embeddings) de documentos de revisão.

Diferente da etapa 10 (s10_evaluate_theme_relevance.py, que usa termos/regex), esta
etapa usa embeddings de linguagem para medir a similaridade semântica
entre o texto de cada documento e frases que representam o tema do
survey (Process Mining + LLMs), conforme research/docs/1-search-strategy.md.

A etapa é pensada para rodar sobre CSVs que JÁ passaram pela etapa 10,
mantendo as colunas existentes (incluindo
"Related to Survey") e adicionando novas colunas para permitir a
comparação entre os dois critérios.

Novas colunas adicionadas:
    Semantic Score          float 0..1 (similaridade máx. com as frases-tema)
    Semantically Relevant   True/False (score >= limiar configurável)
    Semantic Reason         motivo da classificação
    Semantic Status         Relevante / Não relevante (semântico)

Uso:
    python s11_evaluate_semantic_relevance.py <csv_ja_avaliado> [--threshold 0.5] \
        [--model all-MiniLM-L6-v2] [--out-dir DIR] [--output NOME.csv] [--verbose]

Entrada : research/results/10_unified_evaluated.csv (etapa 10)
Saída   : research/results/11_unified_semantic_evaluated.csv

Dependências:
    pip install sentence-transformers scikit-learn pandas numpy
"""

import argparse
import re
import sys
from pathlib import Path

import numpy as np
import pandas as pd
from sklearn.metrics.pairwise import cosine_similarity
from sentence_transformers import SentenceTransformer


# ----------------------
# Configuração do modelo e frases-chave
# ----------------------

MODEL_NAME = "all-MiniLM-L6-v2"  # Leve, bom para semântica geral

# Frases que representam o tema (podem ser adaptadas)
THEME_SENTENCES = [
    # Aplicações diretas
    "Using large language models for process mining",
    "Process discovery with generative AI",
    "Conformance checking using foundation models",
    "Event log analysis enhanced by LLMs",
    "LLM-based process enhancement techniques",
    "GPT applied to business process modeling",
    "Foundation models in workflow automation",

    # Técnica e abordagens
    "Semantic understanding of event logs via transformers",
    "Prompt engineering for process mining tasks",
    "Retrieval-augmented generation for event log analysis",
    "Using generative AI to infer process models from logs",
    "LLM-driven discovery of business processes",
    "Automatic extraction of process models using LLMs",

    # Contextos adicionais
    "Large language models in business process management",
    "AI-powered conformance checking using LLMs",
    "Process mining with natural language processing and LLMs",
    "Applying foundation models to improve process discovery accuracy",
    "Generative AI for identifying anomalies in event logs",

    # Variações de terminologias
    "LLM techniques for workflow modeling",
    "Large language model applications in BPM",
    "Foundation models supporting process mining tasks",
    "GPT and process discovery integration",
    "Natural language processing for business process analysis with LLMs",

    # Frases mais genéricas, mas com forte indicação do tema
    "Leveraging generative AI to analyze event logs",
    "Using machine learning, especially LLMs, in process mining",
    "Transformers and their use in detecting process patterns",
]

TEXT_COLUMNS = ["Title", "Keywords", "Abstract", "Abstract from PDF"]

# Saída padrão da etapa, enumerada com o número da etapa. A entrada é passada
# como argumento posicional (padrão do fluxo: a saída da etapa 10).
DEFAULT_INPUT = "research/results/10_unified_evaluated.csv"
DEFAULT_OUTPUT = "research/results/11_unified_semantic_evaluated.csv"


# ----------------------
# Utilitários
# ----------------------

def clean_text(text) -> str:
    """Normaliza o texto: minúsculas, sem pontuação, sem espaços duplicados."""
    if not isinstance(text, str):
        return ""
    cleaned = re.sub(r"[^\w\s]", " ", text.lower())
    return re.sub(r"\s+", " ", cleaned).strip()


def build_document_text(row) -> str:
    """Concatena Title + Keywords + Abstract (com fallback p/ Abstract from PDF)."""
    abstract = row.get("Abstract") or ""
    if not str(abstract).strip():
        abstract = row.get("Abstract from PDF") or ""
    parts = [row.get("Title") or "", row.get("Keywords") or "", abstract]
    return " ".join(parts)


# ----------------------
# Função principal
# ----------------------

def main():
    parser = argparse.ArgumentParser(
        description="Etapa 11: avalia a relevância semântica de documentos usando embeddings "
                    "e compara com a avaliação por termos da etapa 10."
    )
    parser.add_argument("csv_in", type=Path, default=Path(DEFAULT_INPUT),
                        help="CSV de entrada (padrão: research/results/10_unified_evaluated.csv, etapa 10)")
    parser.add_argument("--threshold", type=float, default=0.5,
                        help="Limiar de similaridade para considerar semanticamente relevante (padrão: 0.5)")
    parser.add_argument("--model", type=str, default=MODEL_NAME,
                        help="Nome do modelo SentenceTransformer (padrão: all-MiniLM-L6-v2)")
    parser.add_argument("--out-dir", type=Path, default=None,
                        help="Diretório de saída (padrão: mesmo diretório do CSV)")
    parser.add_argument("--output", type=Path, default=Path(DEFAULT_OUTPUT),
                        help="Nome do CSV de saída (padrão: research/results/11_unified_semantic_evaluated.csv)")
    parser.add_argument("--verbose", action="store_true",
                        help="Imprime progresso")
    args = parser.parse_args()

    if not args.csv_in.is_file():
        sys.exit(f"❌ Arquivo não encontrado: {args.csv_in}")

    out_dir = args.out_dir or args.csv_in.parent
    out_dir.mkdir(parents=True, exist_ok=True)

    # Ler CSV preservando texto como string
    df = pd.read_csv(args.csv_in, encoding="utf-8", dtype=str, keep_default_na=False)

    if not any(col in df.columns for col in TEXT_COLUMNS):
        sys.exit("❌ CSV não contém nenhuma das colunas: " + ", ".join(TEXT_COLUMNS))

    # Carregar modelo
    print(f"📁 Carregando modelo semântico: {args.model}")
    model = SentenceTransformer(args.model)

    # Codificar as frases do tema UMA vez
    theme_embeddings = model.encode(THEME_SENTENCES, show_progress_bar=False)

    # Construir texto de cada documento
    print(f"📊 Processando {len(df)} documentos...")
    texts = df.apply(build_document_text, axis=1).map(clean_text)

    empty_mask = texts.str.len() == 0
    non_empty = texts[~empty_mask].tolist()

    # Codificar todos os documentos em lote (mais eficiente que linha a linha)
    doc_embeddings = model.encode(non_empty, show_progress_bar=args.verbose)

    # Similaridade máxima contra as frases do tema
    scores = np.full(len(df), np.nan, dtype=float)
    if len(non_empty) > 0:
        sims = cosine_similarity(doc_embeddings, theme_embeddings)
        scores[~empty_mask.values] = sims.max(axis=1)

    df["Semantic Score"] = scores
    df["Semantically Relevant"] = False
    df["Semantic Reason"] = ""
    df["Semantic Status"] = ""

    for idx in range(len(df)):
        score = df.at[idx, "Semantic Score"]
        if np.isnan(score):
            df.at[idx, "Semantic Score"] = np.nan
            df.at[idx, "Semantically Relevant"] = False
            df.at[idx, "Semantic Reason"] = "Sem texto disponível para análise"
            df.at[idx, "Semantic Status"] = "Não avaliado"
        elif score >= args.threshold:
            df.at[idx, "Semantically Relevant"] = True
            df.at[idx, "Semantic Reason"] = f"Similaridade >= {args.threshold:.2f}"
            df.at[idx, "Semantic Status"] = "Relevante"
        else:
            df.at[idx, "Semantically Relevant"] = False
            df.at[idx, "Semantic Reason"] = f"Similaridade < {args.threshold:.2f}"
            df.at[idx, "Semantic Status"] = "Não relevante (semântico)"

    # Garantir que a coluna booleana seja de fato True/False
    df["Semantically Relevant"] = df["Semantically Relevant"].astype(bool)

    # Exportar saída
    # Nome de saída explícito (enumerado com a etapa) em vez de derivado do
    # nome da entrada, para preservar a convenção `NN_descricao.csv`.
    out_csv = out_dir / args.output.name
    df.to_csv(out_csv, index=False, encoding="utf-8")
    print(f"\n✅ Saída gerada: {out_csv}")

    # Resumo estatístico
    print("\n📊 Resumo da avaliação semântica:")
    for status, count in df["Semantic Status"].value_counts().items():
        print(f"  - {status}: {count} documentos")
    print(f"  - Limiar usado: {args.threshold:.2f}")

    # Comparação com a avaliação por termos (se presente)
    if "Related to Survey" in df.columns:
        print("\n🔀 Comparação com a etapa 10 (termos):")
        theme = df["Related to Survey"].map(
            lambda v: str(v).strip().lower() in {"true", "1", "yes"}
        ).fillna(False)
        sem = df["Semantically Relevant"]

        cross = pd.crosstab(theme, sem, rownames=["Related (termos)"], colnames=["Relevante (semântico)"])
        print(cross)

        agreement = (theme == sem).sum()
        total = len(df)
        print(f"\n  Concordância: {agreement}/{total} ({100 * agreement / total:.1f}%)")
        print(f"  Termos diz não / Semântica diz sim: {((~theme) & sem).sum()}")
        print(f"  Termos diz sim / Semântica diz não: {(theme & ~sem).sum()}")
    else:
        print("\n⚠️  Coluna 'Related to Survey' não encontrada. Execute a "
              "etapa 10 antes para poder comparar os critérios.")

    print("\n💡 Notas:")
    print("   + Ajuste o --threshold para ser mais/menos permissivo.")
    print("   + Combine este resultado com a etapa 10 (termos) para a triagem final.")
    print("   + Documentos 'Não avaliado' não possuem título/keywords/abstract no CSV.")


if __name__ == "__main__":
    main()
