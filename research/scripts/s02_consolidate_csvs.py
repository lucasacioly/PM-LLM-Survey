#!/usr/bin/env python3
"""
consolidate_csvs.py
-------------------
Gera UM CSV normalizado por base de dados a partir de todos os CSV brutos
em research/sources.

Motivação: bases como IEEE Xplore e Springer Nature podem ter mais de um
CSV exportado (ex.: export do vendedor + "Minha biblioteca.csv" do Zotero).
Cada arquivo é interpretado pelo schema correto (detecção por colunas,
não por pasta) e os registros de uma mesma base são mesclados em um único
CSV no schema unificado (veja OUTPUT_HEADERS em unify_literature_csvs.py).

Regras:
  - `pdfs_metadata.csv` (gerado pelo pdf_metadata_extractor.py) só entra
    como fonte na base ACM (que não tem export). Nas demais bases ele é
    ignorado aqui (usado apenas como mapeamento DOI -> PDF).
  - CSVs da pasta `consolidated/` são ignorados (evita reprocessamento).

Uso:
    python consolidate_csvs.py [--sources DIR] [--out DIR] [--only-base <B>]

Saída:
    <out>/scopus.csv, web-of-science.csv, ieee-xplore.csv,
    springer-nature.csv, arxiv.csv, acm-digital-library.csv
"""

import argparse
import csv
import re
import sys
from pathlib import Path
from typing import Dict, List, Optional

# Schemas e normalizadores centralizados em s06 (etapa 6 do pipeline). O
# prefixo `s06_` é obrigatório: módulos Python não podem começar com dígito,
# e é essa ordem que faz o nome ordenar a sequência do pipeline.
sys.path.insert(0, str(Path(__file__).resolve().parent))
from s06_unify_literature_csvs import (
    OUTPUT_HEADERS,
    UnifiedRecord,
    detect_schema,
    normalize_authors,
    normalize_doi,
    normalize_year,
    parse_arxiv,
    parse_ieee,
    parse_scopus,
    parse_springer,
    parse_wos,
    read_csv_robust,
)


# Mapeia pasta da base -> arquivo consolidado de saída
BASE_TO_OUTPUT = {
    "scopus": "scopus.csv",
    "web-of-science": "web-of-science.csv",
    "ieee-xplore": "ieee-xplore.csv",
    "springer-nature": "springer-nature.csv",
    "arxiv": "arxiv.csv",
    "acm-digital-library": "acm-digital-library.csv",
}

# Bases cujo export é o Zotero (schema "zotero") — parser equivalente ao ACM
ZOTERO_PARSER_IMPORT = None  # parse_acm é o parser Zotero


def parse_zotero(row):
    from s06_unify_literature_csvs import parse_acm
    return parse_acm(row)


# Schema -> parser local
LOCAL_PARSERS = {
    "scopus": parse_scopus,
    "wos": parse_wos,
    "ieee": parse_ieee,
    "springer": parse_springer,
    "acm": parse_zotero,
    "zotero": parse_zotero,
    "arxiv": parse_arxiv,
}


def parse_file(csv_path: Path) -> List[UnifiedRecord]:
    """Parseia um CSV bruto e devolve registros (sem fonte atribuída)."""
    headers, rows = read_csv_robust(csv_path)
    schema = detect_schema(headers) if headers else None
    if schema is None:
        print(f"⚠️  Schema não reconhecido: {csv_path.name} (pulando)")
        return []

    parser = LOCAL_PARSERS.get(schema)
    if parser is None:
        print(f"⚠️  Sem parser para schema '{schema}': {csv_path.name} (pulando)")
        return []

    records = [r for r in (parser(row) for row in rows) if r is not None]
    print(f"   {csv_path.name} [{schema}]: {len(records)} registros válidos")
    return records


def write_consolidated(records: List[UnifiedRecord], out_path: Path, origins: List[str]):
    out_path.parent.mkdir(parents=True, exist_ok=True)
    header = list(OUTPUT_HEADERS) + ["Consolidated From"]
    with out_path.open("w", encoding="utf-8-sig", newline="") as f:
        writer = csv.writer(f)
        writer.writerow(header)
        for r in records:
            writer.writerow(r.to_row())
    print(f"   => {out_path.name}: {len(records)} registros (de {len(set(origins))} arquivo(s))")


def main():
    parser = argparse.ArgumentParser(
        description="Consolida CSVs brutos em um CSV normalizado por base."
    )
    parser.add_argument("--sources", default="research/sources",
                        help="Diretório raiz com subpastas por fonte")
    parser.add_argument("--out", default="research/sources/consolidated",
                        help="Diretório de saída dos CSVs consolidados")
    parser.add_argument("--only-base", default=None,
                        help="Consolida apenas uma base (ex.: scopus, arxiv, acm-digital-library)")
    args = parser.parse_args()

    sources_dir = Path(args.sources).resolve()
    out_dir = Path(args.out).resolve()
    if not sources_dir.is_dir():
        sys.exit(f"❌ Diretório de fontes não encontrado: {sources_dir}")

    print(f"📁 Fontes: {sources_dir}")
    print(f"📄 Saída:  {out_dir}\n")

    # Agrupa CSVs por base (pasta)
    per_base: Dict[str, Dict[str, List[UnifiedRecord]]] = {}

    for csv_path in sorted(sources_dir.rglob("*.csv")):
        parent = csv_path.parent.name
        name = csv_path.name

        if parent == "consolidated" or parent == out_dir.name:
            continue
        if name == "pdfs_metadata.csv" and parent != "acm-digital-library":
            continue  # mapeamento DOI->PDF; não é fonte (exceto ACM)

        base_key = None
        for key, out_name in BASE_TO_OUTPUT.items():
            if parent == key:
                base_key = key
                break
        if base_key is None:
            print(f"⚠️  Pasta não mapeada: {csv_path} (pulando)")
            continue
        if args.only_base and base_key != args.only_base:
            continue

        print(f"📖 {parent}/: {name}")
        records = parse_file(csv_path)
        per_base.setdefault(base_key, {"records": [], "origins": []})
        per_base[base_key]["records"].extend(records)
        if records:
            per_base[base_key]["origins"].append(name)

    if args.only_base and args.only_base not in per_base:
        print(f"⚠️  Nenhum registro consolidado para a base '{args.only_base}'.")
        return 1

    if not per_base:
        print("⚠️  Nenhuma base processada.")
        return 1

    print("\n📊 Consolidando:")
    for base_key, data in per_base.items():
        out_name = BASE_TO_OUTPUT.get(base_key, f"{base_key}.csv")
        write_consolidated(data["records"], out_dir / out_name, data["origins"])

    print("\n✅ Consolidação concluída.")
    return 0


if __name__ == "__main__":
    exit(main())