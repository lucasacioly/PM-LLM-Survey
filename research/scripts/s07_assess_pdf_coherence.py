#!/usr/bin/env python3
"""
Etapa 7: Avalia a coerência entre os metadados originais do registro unificado
e os metadados do PDF (colunas PDF_*).

Classificação: `PDF Coherence` = ok | parcial | divergente | sem_pdf
  - ok: título casa (exact/fuzzy alta) E DOI coincide (ou único lado presente)
  - parcial: título casa moderadamente (fuzzy_title/doi_only/author_match) OU
    abstract diverge parcialmente
  - divergente: DOI divergente (ambos presentes e diferente) OU título baixo
  - sem_pdf: sem PDF *e* sem metadados de PDF (não avaliável)

Quando ok/parcial → preenche campos ORIGINAIS faltantes (abstract, authors,
affiliations, publisher, citation_count, doi) a partir dos metadados PDF.

Saídas: 07_unified_coherent.csv (novas colunas PDF Coherence + Coherence Reason)
e 07_coherence_report.json.
"""

import csv
import json
import argparse
from pathlib import Path
from dataclasses import dataclass, field
from typing import Dict, List, Optional
from collections import Counter

from rapidfuzz import fuzz


# ==========================================
# Configuração
# ==========================================
TITLE_OK = 95      # fuzzy ratio considerada match ok
TITLE_PARTIAL = 70  # fuzzy ratio considerada match parcial
ABSTRACT_REF = fuzz.WRatio

FILL_MAP = {
    "Abstract": "PDF Abstract",
    "Authors": "PDF Authors",
    "Author Affiliations": "PDF Affiliations",
    "Publisher": "PDF Publisher",
    "Citation Count": "PDF Citation Count",
    "DOI": "PDF DOI",
}


def normalize_doi(doi: str) -> str:
    if not doi:
        return ""
    doi = doi.strip().lower()
    for prefix in ("https://doi.org/", "http://dx.doi.org/", "http://doi.org/"):
        if doi.startswith(prefix):
            doi = doi[len(prefix):]
    return doi.strip("/")


def norm_title(t: str) -> str:
    if not t:
        return ""
    t = t.lower()
    t = "".join(c if c.isalnum() or c.isspace() else " " for c in t)
    return " ".join(t.split())


def assess_record(row: Dict) -> tuple[str, str]:
    """Retorna (categoria, motivo)."""
    pdf_path = (row.get("PDF Path") or "").strip()
    pdf_meta = (row.get("PDF Meta Source") or "").strip()
    match_method = (row.get("Match Method") or "").strip()
    title = norm_title(row.get("Title") or "")
    pdf_title = ""

    # Título do PDF: não temos coluna PDF Title; reutiliza não-diretamente.
    # Para título, usamos o DOI + abstract para inferir; a comparação de
    # título já foi feita na etapa 5 (Match Method). Reavaliamos o Abstract.
    cur_abs = (row.get("Abstract") or "").strip()
    pdf_abs = (row.get("PDF Abstract") or "").strip()

    rec_doi = normalize_doi(row.get("DOI") or "")
    pdf_doi = normalize_doi(row.get("PDF DOI") or "")

    reasons = []

    # --- DOI ---
    doi_conflict = False
    if rec_doi and pdf_doi:
        if rec_doi == pdf_doi:
            reasons.append("doi_match")
        else:
            doi_conflict = True
            reasons.append(f"doi_divergente ({rec_doi} vs {pdf_doi})")
    elif pdf_doi and not rec_doi:
        reasons.append("doi_so_pdf")
    elif rec_doi and not pdf_doi:
        reasons.append("doi_so_registro")

    if doi_conflict:
        return "divergente", "; ".join(reasons) or "DOI divergente"

    # --- Sem PDF de fato (sem fonte de comparação) ---
    if not pdf_path and not pdf_meta:
        return "sem_pdf", "sem PDF e sem metadados PDF"

    # --- Título (proxy via Match Method da etapa 5) ---
    mm_conf = {
        "exact_title": "ok",
        "author_match": "parcial",
        "fuzzy_title": "parcial",
        "doi_only": "parcial",
        "no_metadata": "parcial",
    }
    title_conf = mm_conf.get(match_method, "parcial")
    if title_conf == "ok":
        reasons.append("titulo_ok")
    elif title_conf == "parcial":
        reasons.append("titulo_parcial")

    # --- Abstract (rapidfuzz) ---
    abs_conf = "sem_abstract"
    if cur_abs and pdf_abs:
        ratio = ABSTRACT_REF(cur_abs[:2000], pdf_abs[:2000])
        if ratio >= TITLE_OK:
            abs_conf = "ok"
        elif ratio >= TITLE_PARTIAL:
            abs_conf = "parcial"
        else:
            abs_conf = "divergente"
        reasons.append(f"abstract_{abs_conf}({ratio:.0f})")
    elif pdf_abs and not cur_abs:
        abs_conf = "so_pdf"
        reasons.append("abstract_so_pdf")
    elif cur_abs and not pdf_abs:
        abs_conf = "so_registro"
        reasons.append("abstract_so_registro")

    # --- Categoria final ---
    if title_conf == "ok" and abs_conf in ("ok", "so_registro", "sem_abstract"):
        return "ok", "; ".join(reasons) or "coerente"
    if abs_conf == "divergente":
        return "divergente", "; ".join(reasons) or "abstract divergente"
    return "parcial", "; ".join(reasons) or "parcial"


def fill_missing(row: Dict, category: str) -> List[str]:
    """Preenche campos originais faltantes com metadados PDF (ok/parcial)."""
    filled = []

    def clean(v: str) -> str:
        return " ".join((v or "").split())

    for target, source in FILL_MAP.items():
        cur = clean(row.get(target, ""))
        src = clean(row.get(source, ""))
        if src and not cur:
            # Números ficam como texto; vasos citados igualmente
            row[target] = src
            filled.append(f"{target}←{source}")

    return filled


def main():
    parser = argparse.ArgumentParser(
        description="Etapa 7: avalia coerência PDF vs registro e preenche lacunas."
    )
    parser.add_argument(
        "-i", "--input", default="research/results/06_unified_literature_review.csv",
        help="CSV unificado de entrada (padrão: research/results/06_unified_literature_review.csv)"
    )
    parser.add_argument(
        "-o", "--output", default="research/results/07_unified_coherent.csv",
        help="CSV de saída com coerência (padrão: research/results/07_unified_coherent.csv)"
    )
    parser.add_argument(
        "-r", "--report", default="research/results/07_coherence_report.json",
        help="Relatório JSON (padrão: research/results/07_coherence_report.json)"
    )
    args = parser.parse_args()

    input_path = Path(args.input).resolve()
    if not input_path.exists():
        print(f"❌ Arquivo não encontrado: {input_path}")
        return 1

    with open(input_path, "r", encoding="utf-8-sig") as f:
        reader = csv.DictReader(f)
        fieldnames = list(reader.fieldnames or [])
        rows = list(reader)

    if "PDF Coherence" not in fieldnames:
        fieldnames.append("PDF Coherence")
    if "Coherence Reason" not in fieldnames:
        fieldnames.append("Coherence Reason")
    if "Filled From PDF" not in fieldnames:
        fieldnames.append("Filled From PDF")

    counts = Counter()
    filled_total = 0
    details = []

    for row in rows:
        category, reason = assess_record(row)
        row["PDF Coherence"] = category
        row["Coherence Reason"] = reason
        counts[category] += 1
        details.append({
            "title": row.get("Title", "")[:100],
            "doi": row.get("DOI", ""),
            "category": category,
            "reason": reason,
        })

        if category in ("ok", "parcial"):
            filled = fill_missing(row, category)
            row["Filled From PDF"] = "; ".join(filled)
            filled_total += len(filled)

    with open(args.output, "w", encoding="utf-8-sig", newline="") as f:
        writer = csv.DictWriter(f, fieldnames=fieldnames, extrasaction="ignore")
        writer.writeheader()
        writer.writerows(rows)

    report = {
        "timestamp": __import__("datetime").datetime.now().isoformat(),
        "total": len(rows),
        "coherence": dict(counts),
        "fields_filled_total": filled_total,
        "fields_filled_map": {},
        "details": details,
    }
    with open(args.report, "w", encoding="utf-8") as f:
        json.dump(report, f, ensure_ascii=False, indent=2)

    print(f"\n{'='*50}")
    print("📊 COERÊNCIA PDF vs REGISTRO")
    print("="*50)
    for k, v in counts.most_common():
        print(f"  {k:12s}: {v}")
    print(f"  campos preenchidos: {filled_total}")
    print(f"\n✅ CSV: {args.output}")
    print(f"📝 Relatório: {args.report}")

    return 0


if __name__ == "__main__":
    exit(main())