#!/usr/bin/env python3
# research/scripts/s08_filter_document_types.py
"""
s08_filter_document_types.py
----------------------------
Etapa 8 do pipeline: filtra o CSV unificado mantendo apenas registros cujo tipo
de documento (Document Type) seja um dos permitidos, normalizando as variantes
de nomenclatura para uma versão canônica única. Na prática remove os
*book chapters*, que não são elegíveis (204 → 200 registros).

Uso:
    python s08_filter_document_types.py <csv1> [<csv2> ...] \
        [--out-dir DIR] [--output NOME.csv]

Cada entrada <csvN> gera um CSV com o nome dado em --output (padrão
`08_unified_filtered.csv`, enumerado com a etapa) no diretório da entrada ou em
--out-dir, contendo apenas as linhas mantidas.

Saída:
    research/results/08_unified_filtered.csv

Tipos permitidos (com variantes normalizadas):
    - Conference Paper   (conference paper, Conference paper, conferencePaper, Conference Paper, ...)
    - Article            (Article, article, ...)
    - Journal Article    (journal article, journalArticle, ...)
    - Technical Report   (technical report, Technical Report, technicalReport, ...)
"""

import argparse
import csv
import re
import sys
from pathlib import Path

# Entrada e saída padrão da etapa: o CSV enumerado da etapa 7 entra, e o da
# etapa 9 (s09_enrich_abstracts) consome esta saída.
DEFAULT_INPUT = "research/results/07_unified_coherent.csv"
DEFAULT_OUTPUT = "research/results/08_unified_filtered.csv"

ALLOWED_TYPES = {
    "Conference Paper",
    "Article",
    "Journal Article",
    "Technical Report",
    "Preprint",
}

CANONICAL_BY_FINGERPRINT = {
    "conferencepaper": "Conference Paper",
    "conferenceproceeding": "Conference Paper",
    "proceedingspaper": "Conference Paper",
    "proceeding": "Conference Paper",
    "article": "Article",
    "journalarticle": "Article",
    "journal": "Article",
    "technicalreport": "Technical Report",
    "preprint": "Preprint",
    "preprintarticle": "Preprint",
    "workingpaper": "Preprint",
}

def fingerprint(doc_type: str) -> str:
    """Normaliza o rótulo para uma forma livre de espaços, pontuação e caixa."""
    return re.sub(r"[^a-z0-9]", "", doc_type.lower())

def normalize_type(doc_type: str):
    """Retorna o nome canônico do tipo, ou None se o tipo não é permitido."""
    if not doc_type:
        return None
    fp = fingerprint(doc_type)
    return CANONICAL_BY_FINGERPRINT.get(fp)

def filter_csv(csv_path: Path, out_dir: Path, out_name: str) -> None:
    if not csv_path.is_file():
        sys.exit(f"❌ Arquivo não encontrado: {csv_path}")

    # O nome de saída é explícito (padrão enumerado com a etapa) em vez de
    # derivado do nome da entrada: a entrada já é `07_unified_coherent.csv`, e
    # derivar produziria `07_unified_coherent_filtered.csv`, quebrando a
    # convenção `NN_descricao.csv` usada em todo o research/results/.
    out_path = out_dir / out_name

    kept = 0
    discarded = 0
    discarded_types = {}

    with csv_path.open(newline='', encoding='utf-8') as fin, \
         out_path.open('w', newline='', encoding='utf-8') as fout:
        reader = csv.DictReader(fin)
        writer = csv.DictWriter(fout, fieldnames=reader.fieldnames)
        writer.writeheader()

        for row in reader:
            canonical = normalize_type(row.get('Document Type') or '')
            if canonical:
                row['Document Type'] = canonical
                writer.writerow(row)
                kept += 1
            else:
                discarded += 1
                raw = (row.get('Document Type') or '').strip() or '(vazio)'
                discarded_types[raw] = discarded_types.get(raw, 0) + 1

    print(f"\n📄 {csv_path.name} -> {out_path.name}")
    print(f"   Mantidos:   {kept}")
    print(f"   Descartados: {discarded}")
    if discarded_types:
        print("   Tipos descartados:")
        for t, n in sorted(discarded_types.items(), key=lambda x: -x[1]):
            print(f"     - {n:>5}  {t[:80]}")

if __name__ == "__main__":
    parser = argparse.ArgumentParser(
        description="Etapa 8: filtra CSVs por tipo de documento (remove book chapters)."
    )
    parser.add_argument("csv_files", nargs="+", type=Path,
                        default=[Path(DEFAULT_INPUT)],
                        help="Um ou mais CSVs a filtrar (padrão: research/results/07_unified_coherent.csv)")
    parser.add_argument("--out-dir", type=Path, default=None,
                        help="Diretório de saída (padrão: mesmo diretório do CSV de entrada)")
    parser.add_argument("--output", default=DEFAULT_OUTPUT, type=Path,
                        help="Nome do CSV de saída (padrão: research/results/08_unified_filtered.csv)")
    args = parser.parse_args()

    for path in args.csv_files:
        out_dir = args.out_dir or path.parent
        out_dir.mkdir(parents=True, exist_ok=True)
        filter_csv(path, out_dir, args.output.name)
