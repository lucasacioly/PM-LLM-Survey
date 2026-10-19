#!/usr/bin/env python3
"""
s03_link_manual_pdfs.py
-------------------
Vincula PDFs manuais (research/sources/<base>/documents/*.pdf) aos registros do
consolidado da base (DOI -> título exato -> fuzzy) e copia cada um para
research/articles/baseline/<hash>.pdf.

Dedup: hash canônico md5(normalize_doi(doi))[:12] — ou md5("T:"+título) quando o
registro não tem DOI. Nomes de arquivo diferentes do mesmo paper colapsam no
mesmo arquivo; cópia usa exist_ok e não sobrescreve (warn se tamanho diferir).

Saídas:
  - research/results/03_pdf_link_map.jsonl  (base, pdf, target, doi, método, ...)
  - research/results/03_pdf_orphans.jsonl   (PDFs sem match — descartados)
"""

import argparse
import csv
import hashlib
import json
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))

from s06_unify_literature_csvs import normalize_doi, read_csv_robust
import s01_pdf_metadata_extractor as pme

try:
    from rapidfuzz import fuzz, process
    HAVE_RF = True
except ImportError:
    HAVE_RF = False

BASES = ["scopus", "web-of-science", "ieee-xplore", "springer-nature",
         "arxiv", "acm-digital-library"]


def clean_title(t):
    return re.sub(r"[^a-z0-9]+", " ", (t or "").lower()).strip()


def doi_hash(doi):
    return hashlib.md5(normalize_doi(doi).encode()).hexdigest()[:12]


def title_hash(title):
    return hashlib.md5(("T:" + clean_title(title)).encode()).hexdigest()[:12]


def fuzzy_best(candidate, choices, cutoff):
    """Retorna (title, score) do melhor match de `candidate` em choices."""
    if not HAVE_RF or not choices:
        return None
    best = process.extractOne(candidate, choices, score_cutoff=cutoff)
    if best:
        return best[0]
    return None


def load_pdfs_metadata(sources_dir, base):
    """Carrega o pdfs_metadata.csv da base (se existir) indexado por DOI/título."""
    path = sources_dir / base / "pdfs_metadata.csv"
    rows = []
    by_doi, by_title = {}, {}
    if path.exists():
        headers, rows = read_csv_robust(path)
        for r in rows:
            d = normalize_doi(r.get("DOI", ""))
            if d:
                by_doi.setdefault(d, r)
            ct = clean_title(r.get("Document Title", ""))
            if ct:
                by_title.setdefault(ct, r)
    return rows, by_doi, by_title


def link_base(sources_dir, consolidated_dir, base, out_dir, link_file, orphan_file, stats):
    pdf_dir = sources_dir / base / "documents"
    if not pdf_dir.is_dir():
        print(f"   {base}: sem pasta documents/ (nada a vincular)")
        return

    consolidated_csv = consolidated_dir / f"{base}.csv"
    _, records = read_csv_robust(consolidated_csv) if consolidated_csv.exists() else (None, [])

    rec_by_doi, rec_by_title = {}, {}
    rec_titles = []
    for r in records:
        doi = normalize_doi(r.get("DOI", ""))
        if doi:
            rec_by_doi.setdefault(doi, r)
        ct = clean_title(r.get("Title", ""))
        if ct:
            rec_by_title.setdefault(ct, r)
            rec_titles.append(ct)

    meta_rows, meta_by_doi, meta_by_title = load_pdfs_metadata(sources_dir, base)

    for pdf_path in sorted(pdf_dir.glob("*.pdf")):
        text, meta = pme.extract_pdf_info(pdf_path)
        doi_in = pme.extract_doi(text, meta)

        # 1) Match do registro por DOI
        record, method = None, ""
        if doi_in:
            record = rec_by_doi.get(normalize_doi(doi_in))
            if record:
                method = "doi"

        # 2) Match por título (exato -> fuzzy)
        if not record:
            # título candidato vindo dos metadados do PDF ou do nome do arquivo
            cand = (meta or {}).get("/Title", "").strip() or pdf_path.stem
            cand = re.sub(r"^\s*[^\-]+?\s*-\s*\d{4}\s*-\s*", "", cand)
            cand = clean_title(cand)
            if cand in rec_by_title:
                record, method = rec_by_title[cand], "exact-title"
            else:
                best_title = fuzzy_best(cand, rec_titles, 85)
                if best_title:
                    record, method = rec_by_title[best_title], "fuzzy-title"

        if record is None:
            stats["orphans"] += 1
            with orphan_file.open("a", encoding="utf-8") as f:
                f.write(json.dumps({
                    "base": base,
                    "pdf": str(pdf_path),
                    "doi": doi_in,
                    "reason": "no record match",
                }, ensure_ascii=False) + "\n")
            print(f"   ⚠️ {base}: órfão {pdf_path.name} (sem match no consolidado)")
            continue

        rec_doi = normalize_doi(record.get("DOI", ""))
        hashname = doi_hash(rec_doi) if rec_doi else title_hash(record.get("Title", ""))
        target = out_dir / f"{hashname}.pdf"

        copied = False
        if target.exists():
            if target.stat().st_size != pdf_path.stat().st_size:
                print(f"   ⚠️ {base}: {target.name} já existe com tamanho diferente "
                      f"({pdf_path.name}); não sobrescreve")
        else:
            import shutil
            shutil.copy2(pdf_path, target)
            copied = True

        # Metadados Crossref/OpenAlex do PDF (da extração já feita, se houver)
        meta_row = None
        if rec_doi:
            meta_row = meta_by_doi.get(rec_doi)
        if meta_row is None:
            meta_row = meta_by_title.get(clean_title(record.get("Title", "")))

        stats["linked"] += 1
        entry = {
            "base": base,
            "pdf": pdf_path.name,
            "target": str(target),
            "copied": copied,
            "hash": hashname,
            "doi": rec_doi,
            "record_title": record.get("Title", ""),
            "method": method,
            "size": target.stat().st_size,
        }
        if meta_row:
            entry.update({
                "meta_source": "pdfs_metadata",
                "abstract": meta_row.get("Abstract", ""),
                "authors": meta_row.get("Authors", ""),
                "affiliations": meta_row.get("Author Affiliations", ""),
                "publisher": meta_row.get("Publisher", ""),
                "citation_count": meta_row.get("Article Citation Count", ""),
            })
        with link_file.open("a", encoding="utf-8") as f:
            f.write(json.dumps(entry, ensure_ascii=False) + "\n")
        print(f"   ✓ {base}: {pdf_path.name} -> {target.name} [{method}]")


def main():
    parser = argparse.ArgumentParser(description="Vincula PDFs manuais aos consolidados por base.")
    parser.add_argument("--sources", default="research/sources", help="Raiz das fontes")
    parser.add_argument("--consolidated", default="research/sources/consolidated")
    parser.add_argument("--out", default="research/articles/baseline", help="Destino dos PDFs")
    parser.add_argument("--base", default=None, help="Apenas uma base")
    parser.add_argument("--link-log", default="research/results/03_pdf_link_map.jsonl")
    parser.add_argument("--orphan-log", default="research/results/03_pdf_orphans.jsonl")
    args = parser.parse_args()

    sources_dir = Path(args.sources).resolve()
    cons_dir = Path(args.consolidated).resolve()
    out_dir = Path(args.out).resolve()
    out_dir.mkdir(parents=True, exist_ok=True)
    link_file = Path(args.link_log)
    orphan_file = Path(args.orphan_log)
    link_file.parent.mkdir(parents=True, exist_ok=True)

    bases = [args.base] if args.base else BASES
    stats = {"linked": 0, "orphans": 0}
    total_linked = 0
    total_orphans = 0

    print(f"📂 Destino: {out_dir}")
    for base in bases:
        if base not in BASES:
            print(f"⚠️  Base desconhecida: {base}")
            continue
        print(f"📖 {base}:")
        before_l, before_o = stats["linked"], stats["orphans"]
        link_base(sources_dir, cons_dir, base, out_dir, link_file, orphan_file, stats)
        base_l = stats["linked"] - before_l
        base_o = stats["orphans"] - before_o
        total_linked += base_l
        total_orphans += base_o
        print(f"   {base}: {base_l} vinculados, {base_o} órfãos")

    print(f"\n✅ Total: {total_linked} PDFs vinculados, {total_orphans} órfãos (descartados)")
    print(f"📝 Log: {link_file}")
    return 0


if __name__ == "__main__":
    exit(main())