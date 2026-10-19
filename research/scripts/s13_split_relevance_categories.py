#!/usr/bin/env python3
# research/scripts/s13_split_relevance_categories.py
"""
s13_split_relevance_categories.py
---------------------------------
Etapa 13 do pipeline: organiza o CSV anotado (saída da etapa 12,
`s12_analyze_relevance_divergence.py`) em um SUBDIRETÓRIO dedicado à revisão
humana — `research/results/13_screening/`.

NENHUMA EXCLUSÃO é feita: todas as linhas são preservadas no CSV mestre
(`annotated_master.csv`, o acumulador final de todas as análises
automáticas). Os demais arquivos são apenas recortes por categoria para
facilitar a leitura/revisão:

    annotated_master.csv         todos os registros (análises completas)
    01_both_relevant.csv         termos ✓ semântica ✓
    02_review_term_only.csv      termos ✓ semântica ✗  (revisar)
    03_review_sem_only.csv       termos ✗ semântica ✓  (revisar)
    04_neither.csv               termos ✗ semântica ✗  (revisar)

A numeração dos recortes éordinal e coincide com a ordem de leitura da
revisão. A decisão final de incluir/excluir cada documento é do revisor
humano (etapa 14), e o agrupamento por desfecho é feito pela etapa 15
(`s15_aggregate_screening_decisions.py`).

Uso:
    python s13_split_relevance_categories.py <csv_anotado> [--out-dir SUBDIR]
"""

import argparse
import json
import sys
from datetime import datetime
from pathlib import Path

import pandas as pd

# As categorias canônicas vêm da etapa 12. O guard de sys.path é necessário
# porque este script é executado a partir da raiz do repositório, enquanto o
# módulo importado vive em research/scripts/.
sys.path.insert(0, str(Path(__file__).resolve().parent))
from s12_analyze_relevance_divergence import CONVERGENT, DIVERGENT


# Subdiretório enumerado com a etapa que o produz (consistente com os demais
# artefatos de research/results/, que carregam o número da etapa no nome).
DEFAULT_SUBDIR = "13_screening"

FILE_NAMES = {
    "Ambos relevantes": "01_both_relevant.csv",
    "Termos sim / Semântica não": "02_review_term_only.csv",
    "Termos não / Semântica sim": "03_review_sem_only.csv",
    "Ambos não relevantes": "04_neither.csv",
}


def main():
    parser = argparse.ArgumentParser(
        description="Organiza CSV anotado em subdiretório de revisão (sem excluir nada)."
    )
    parser.add_argument("csv_in", type=Path,
                        help="CSV anotado (saída do analyze_relevance_divergence.py)")
    parser.add_argument("--out-dir", type=Path, default=None,
                        help="Subdiretório de saída (padrão: 'screening' ao lado do CSV)")
    args = parser.parse_args()

    if not args.csv_in.is_file():
        import sys
        sys.exit(f"❌ Arquivo não encontrado: {args.csv_in}")

    out_dir = args.out_dir or (args.csv_in.parent / DEFAULT_SUBDIR)
    out_dir.mkdir(parents=True, exist_ok=True)

    df = pd.read_csv(args.csv_in, encoding="utf-8", dtype=str, keep_default_na=False)
    if "Relevance Category" not in df.columns:
        import sys
        sys.exit("❌ CSV não contém a coluna 'Relevance Category' (rode "
                 "analyze_relevance_divergence.py antes)")

    total = len(df)
    counts = df["Relevance Category"].value_counts()
    splits = {}

    # 1) Acumulador mestre: TODAS as linhas, com todas as análises
    master_csv = out_dir / "annotated_master.csv"
    df.to_csv(master_csv, index=False, encoding="utf-8")

    # 2) Recortes por categoria (apenas organização para revisão)
    for cat in sorted(set(CONVERGENT) | set(DIVERGENT)):
        sub = df[df["Relevance Category"] == cat].copy()
        name = FILE_NAMES.get(cat, "review.csv")
        out_csv = out_dir / name
        sub.to_csv(out_csv, index=False, encoding="utf-8")
        n = len(sub)
        splits[cat] = {
            "n": n,
            "pct": round(100 * n / total, 2),
            "file": name,
        }

    report = {
        "timestamp": datetime.now().isoformat(),
        "input_csv": str(args.csv_in),
        "out_dir": str(out_dir),
        "total": total,
        "note": ("Nenhum documento foi excluído. 'annotated_master.csv' contém "
                 "todos os registros com todas as análises automáticas; os "
                 "arquivos numerados são recortes por categoria para revisão "
                 "humana, que decide a inclusão/exclusão final."),
        "categories": splits,
        "master_csv": master_csv.name,
    }
    out_json = out_dir / "split_report.json"
    with open(out_json, "w", encoding="utf-8") as f:
        json.dump(report, f, ensure_ascii=False, indent=2)

    print("=" * 56)
    print("📊 ORGANIZAÇÃO PARA REVISÃO (nenhuma exclusão feita)")
    print("=" * 56)
    for cat, meta in splits.items():
        print(f"  {cat:<30} {meta['n']:>4} ({meta['pct']:>5.1f}%)  -> {meta['file']}")
    print(f"\n  Acumulador (todas as linhas): {master_csv.name}")
    print(f"\n  Subdiretório: {out_dir}")
    print(f"  Relatório: {out_json.name}")


if __name__ == "__main__":
    main()