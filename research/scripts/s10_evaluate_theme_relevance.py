#!/usr/bin/env python3
# research/scripts/s10_evaluate_theme_relevance.py
"""
s10_evaluate_theme_relevance.py
-------------------------------
Etapa 10 do pipeline: avalia quais documentos de um CSV de revisão NÃO estão
relacionados ao
tema do survey, com base na interseção dos dois eixos temáticos definidos
em research/docs/1-search-strategy.md:

    Eixo A (Process Mining): process mining, process discovery,
        conformance checking, process enhancement, event log, ...
    Eixo B (LLM / IA generativa): large language model(s), llm(s),
        foundation model(s), generative AI, GPT, BERT, ...

A análise combina Título, Keywords e Abstract (com fallback para
"Abstract from PDF") de cada registro. Um documento é considerado
RELACIONADO quando menciona termos de AMBOS os eixos (lógica AND da
estratégia de busca). Caso contrário, é marcado como NÃO relacionado,
com o motivo (qual eixo está ausente).

A avaliação é INCREMENTAL: NENHUM documento é removido. O CSV de saída
contém TODOS os registros de entrada com as colunas de avaliação
adicionadas (servindo de entrada para o próximo script da cadeia). A
decisão de exclusão fica reservada à revisão humana posterior.

Uso:
    python s10_evaluate_theme_relevance.py <csv> [--out-dir DIR] [--output NOME.csv]

Saída (no diretório do CSV de entrada por padrão):
    10_unified_evaluated.csv    CSV completo + colunas de avaliação (sem remoções)

Entrada: research/results/09_unified_enriched.csv (etapa 9)
"""

import argparse
import csv
import re
import sys
from pathlib import Path

# Saída padrão da etapa, enumerada com o número da etapa. A entrada é passada
# como argumento posicional (padrão do fluxo: a saída da etapa 9).
DEFAULT_INPUT = "research/results/09_unified_enriched.csv"
DEFAULT_OUTPUT = "research/results/10_unified_evaluated.csv"

# ---------------------------------------------------------------------------
# Vocabulário temático: cada entrada é uma regex (lowercase), avaliada com
# word boundaries (\b). Adicione/remova termos conforme necessário.
# ---------------------------------------------------------------------------
PROCESS_MINING_TERMS = [
    r"\bprocess mining\b",
    r"\bprocess discovery\b",
    r"\bconformance checking\b",
    r"\bprocess enhancement\b",
    r"\bevent log",
    r"\bevent logs",
    r"\bprocess model",
    r"\bprocess-aware",
    r"\bpetri net",
    r"\bworkflow mining\b",
    r"\balpha miner\b",
    r"\binductive miner\b",
    r"\bheuristic miner\b",
    r"\bfuzzy miner\b",
    r"\bprocess conformance\b",
    r"\bdeclarative process",
    r"\bprocess variant",
    r"\bprocess improvement\b",
]

LLM_TERMS = [
    r"\blarge language model",
    r"\bllm\b",
    r"\bllms\b",
    r"\bfoundation model",
    r"\bgenerative ai\b",
    r"\bgenerative artificial intelligence\b",
    r"\bgpt\b",
    r"\bchatgpt\b",
    r"\bbert\b",
    r"\btransformer",
    r"\bpretrained language model\b",
    r"\bpre-trained language model\b",
    r"\bneural language model\b",
    r"\bprompt engineering\b",
    r"\bin-context learning\b",
    r"\bretrieval-augmented\b",
    r"\brag\b",
    r"\bai agents\b",
    r"\bagentic ai\b",
    r"\bmultimodal model\b"
]

ALLOWED_RELATED = {"True", "true", "TRUE", "1", "yes", "Yes", "YES"}


def build_patterns(terms):
    return [re.compile(t) for t in terms]


def score_category(text: str, patterns) -> int:
    """Retorna o número de termos DISTINTOS do vocabulário encontrados no texto."""
    if not text:
        return 0
    found = 0
    for pat in patterns:
        if pat.search(text):
            found += 1
    return found


def combine_text(row) -> str:
    """Concatena Título + Keywords + Abstract (com fallback para o Abstract do PDF)."""
    title = row.get("Title") or ""
    keywords = row.get("Keywords") or ""
    abstract = row.get("Abstract") or ""
    if not abstract.strip():
        abstract = row.get("Abstract from PDF") or ""
    return " ".join([title, keywords, abstract]).lower()


def classify(row, pm_patterns, llm_patterns):
    text = combine_text(row)
    pm_score = score_category(text, pm_patterns)
    llm_score = score_category(text, llm_patterns)

    if pm_score > 0 and llm_score > 0:
        related, reason = True, ""
    elif pm_score > 0:
        related, reason = False, "Menciona Process Mining, mas não menciona LLM/IA generativa"
    elif llm_score > 0:
        related, reason = False, "Menciona LLM/IA generativa, mas não menciona Process Mining"
    else:
        related, reason = False, "Não menciona nenhum dos dois eixos do survey"
    return pm_score, llm_score, related, reason


def evaluate(csv_path: Path, out_dir: Path, out_name: str, verbose: bool) -> None:
    if not csv_path.is_file():
        sys.exit(f"❌ Arquivo não encontrado: {csv_path}")

    pm_patterns = build_patterns(PROCESS_MINING_TERMS)
    llm_patterns = build_patterns(LLM_TERMS)

    # Nome de saída explícito (enumerado com a etapa) em vez de derivado do
    # nome da entrada: derivar de `09_unified_enriched.csv` produziria
    # `09_unified_enriched_evaluated.csv`, quebrando a convenção
    # `NN_descricao.csv` usada em todo o research/results/.
    evaluated_path = out_dir / out_name

    new_cols = [
        "Process Mining Score",
        "LLM Score",
        "Related to Survey",
        "Reason",
    ]

    related = not_related = 0
    reason_counts = {}

    with csv_path.open(newline="", encoding="utf-8") as fin, \
         evaluated_path.open("w", newline="", encoding="utf-8") as fev:
        reader = csv.DictReader(fin)
        fieldnames = reader.fieldnames + new_cols
        writer_ev = csv.DictWriter(fev, fieldnames=fieldnames)
        writer_ev.writeheader()

        for row in reader:
            pm_score, llm_score, is_related, reason = classify(
                row, pm_patterns, llm_patterns
            )
            row["Process Mining Score"] = pm_score
            row["LLM Score"] = llm_score
            row["Related to Survey"] = is_related
            row["Reason"] = reason

            writer_ev.writerow(row)
            if is_related:
                related += 1
            else:
                not_related += 1
                reason_counts[reason] = reason_counts.get(reason, 0) + 1

            if verbose and not is_related:
                print(f"  ✗ [{reason}] {row.get('Title', '')[:90]}")

    print(f"\n📄 {csv_path.name}")
    print(f"   Relacionados:      {related}")
    print(f"   NÃO relacionados:  {not_related} (mantidos no CSV, p/ revisão humana)")
    print(f"\n   Motivos (não relacionados):")
    for reason, count in sorted(reason_counts.items(), key=lambda x: -x[1]):
        print(f"     - {count:>4}  {reason}")
    print(f"\n   Saída:")
    print(f"     {evaluated_path}")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(
        description="Etapa 10: avalia a relevância dos documentos ao tema do survey por termos."
    )
    parser.add_argument("csv_file", type=Path, default=Path(DEFAULT_INPUT),
                        help="Arquivo CSV a avaliar (padrão: research/results/09_unified_enriched.csv, etapa 9)")
    parser.add_argument(
        "--out-dir",
        type=Path,
        default=None,
        help="Diretório de saída (padrão: mesmo diretório do CSV de entrada)",
    )
    parser.add_argument(
        "--output",
        type=Path,
        default=Path(DEFAULT_OUTPUT),
        help="Nome do CSV de saída (padrão: research/results/10_unified_evaluated.csv)",
    )
    parser.add_argument(
        "--verbose",
        action="store_true",
        help="Imprime o título de cada documento marcado como não relacionado",
    )
    args = parser.parse_args()

    out_dir = args.out_dir or args.csv_file.parent
    out_dir.mkdir(parents=True, exist_ok=True)
    evaluate(args.csv_file, out_dir, args.output.name, args.verbose)
