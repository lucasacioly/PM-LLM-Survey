#!/usr/bin/env python3
"""
Etapa 5: Enriquece o CSV consolidado por base com metadados do PDF
(Crossref + OpenAlex). Grava in-place em consolidated/<B>.csv.

Fluxo:
  1. Lê <B>.csv (base consolidada)
  2. Para cada registro com DOI, busca PDF no baseline/ (hash canônico)
  3. Consulta Crossref → OpenAlex (fallback) por DOI
  4. Adiciona colunas PDF_* (lado a lado, sem sobrescrever originais)
  5. Grava in-place
"""

import csv
import json
import re
import hashlib
import time
import argparse
import urllib.request
from pathlib import Path
from typing import Dict, List, Optional, Any
from datetime import datetime


# ==========================================
# Configuração
# ==========================================
BASELINE_DIR = Path("research/articles/baseline")
LINK_MAP_FILE = Path("research/results/03_pdf_link_map.jsonl")
CHECKPOINT_FILE = Path("research/results/04_download_checkpoint.jsonl")

CROSSREF_UA = "ProcMineEnrich/1.0 (mailto:pesquisador@universidade.br)"
OPENALEX_UA = "ProcMineEnrich/1.0 (mailto:pesquisador@universidade.br)"

# Rate limits
CROSSREF_DELAY = 1.0  # s between requests
OPENALEX_DELAY = 0.2


# ==========================================
# Helpers
# ==========================================
def normalize_doi(doi: str) -> str:
    doi = doi.strip().lower()
    for prefix in ("https://doi.org/", "http://dx.doi.org/", "http://doi.org/"):
        if doi.startswith(prefix):
            doi = doi[len(prefix):]
    return doi


def doi_to_hash(doi: str) -> str:
    return hashlib.md5(normalize_doi(doi).encode()).hexdigest()[:12]


def title_to_hash(title: str) -> str:
    return hashlib.md5(f"T:{title}".encode()).hexdigest()[:12]


def clean_html(text: str) -> str:
    return re.sub(r"<[^>]+>", "", text).strip() if text else ""


def fetch_crossref(doi: str) -> Optional[Dict]:
    """Consulta Crossref API por DOI."""
    url = f"https://api.crossref.org/works/{normalize_doi(doi)}"
    headers = {"User-Agent": CROSSREF_UA}
    req = urllib.request.Request(url, headers=headers)
    try:
        with urllib.request.urlopen(req, timeout=15) as resp:
            if resp.status == 200:
                data = json.loads(resp.read().decode("utf-8"))
                return data.get("message", {})
    except Exception:
        pass
    return None


def fetch_openalex(doi: str) -> Optional[Dict]:
    """Consulta OpenAlex API por DOI."""
    url = f"https://api.openalex.org/works/doi:{normalize_doi(doi)}"
    params = "select=title,authorships,abstract_inverted_index,cited_by_count,primary_location,publication_year"
    full_url = f"{url}?{params}"
    headers = {"User-Agent": OPENALEX_UA}
    req = urllib.request.Request(full_url, headers=headers)
    try:
        with urllib.request.urlopen(req, timeout=15) as resp:
            if resp.status == 200:
                return json.loads(resp.read().decode("utf-8"))
    except Exception:
        pass
    return None


def reconstruct_abstract_from_openalex(inv_index: Dict) -> str:
    """Reconstrói abstract a partir do inverted index do OpenAlex."""
    if not inv_index:
        return ""
    word_positions = []
    for word, positions in inv_index.items():
        for pos in positions:
            word_positions.append((pos, word))
    word_positions.sort(key=lambda x: x[0])
    return " ".join(w for _, w in word_positions)


# ==========================================
# Metadata extraction
# ==========================================
def extract_crossref_metadata(msg: Dict) -> Dict:
    """Extrai campos relevantes de um item Crossref message."""
    title = (msg.get("title") or [""])[0] if msg.get("title") else ""

    authors_list = msg.get("author", [])
    authors = []
    affiliations = []
    for a in authors_list:
        name = f"{a.get('given', '')} {a.get('family', '')}".strip()
        if name:
            authors.append(name)
        for aff in a.get("affiliation", []):
            aff_name = aff.get("name", "")
            if aff_name and aff_name not in affiliations:
                affiliations.append(aff_name)

    abstract = clean_html(msg.get("abstract", ""))
    publisher = msg.get("publisher", "")

    citation_count = msg.get("is-referenced-by-count", "")

    return {
        "title": title,
        "authors": "; ".join(authors),
        "affiliations": "; ".join(affiliations),
        "abstract": abstract,
        "publisher": str(publisher),
        "citation_count": str(citation_count) if citation_count else "",
    }


def extract_openalex_metadata(data: Dict) -> Dict:
    """Extrai campos relevantes de um item OpenAlex."""
    title = data.get("title", "")

    authorships = data.get("authorships", [])
    authors = []
    affiliations = []
    for a in authorships:
        author_obj = a.get("author", {})
        name = author_obj.get("display_name", "")
        if name:
            authors.append(name)
        for inst in a.get("institutions", []):
            inst_name = inst.get("display_name", "")
            if inst_name and inst_name not in affiliations:
                affiliations.append(inst_name)

    inv_index = data.get("abstract_inverted_index")
    abstract = reconstruct_abstract_from_openalex(inv_index) if inv_index else ""

    loc = data.get("primary_location") or {}
    source = loc.get("source") or {}
    publisher = source.get("host_organization_name", "")

    citation_count = data.get("cited_by_count", "")

    return {
        "title": title,
        "authors": "; ".join(authors),
        "affiliations": "; ".join(affiliations),
        "abstract": abstract,
        "publisher": str(publisher),
        "citation_count": str(citation_count) if citation_count else "",
    }


# ==========================================
# Match method
# ==========================================
def compute_match_method(csv_title: str, csv_authors: str, meta_title: str, meta_authors: str) -> str:
    """Compara metadados do CSV com metadados enriquecidos e retorna o grau de match."""
    if not meta_title:
        return "no_metadata"

    ct = csv_title.strip().lower()
    mt = meta_title.strip().lower()
    if ct == mt:
        return "exact_title"

    from difflib import SequenceMatcher
    ratio = SequenceMatcher(None, ct, mt).ratio()
    if ratio > 0.85:
        return "fuzzy_title"

    ca = csv_authors.strip().lower()
    ma = meta_authors.strip().lower()
    if ca and ma:
        from difflib import SequenceMatcher
        ar = SequenceMatcher(None, ca[:200], ma[:200]).ratio()
        if ar > 0.7:
            return "author_match"

    return "doi_only"


# ==========================================
# Main enrichment
# ==========================================
def enrich_base(csv_path: Path, baseline: Path, link_map: Dict, link_map_by_title: Dict, checkpoint: Dict, stats: Dict):
    """Enriquece um CSV consolidado por base."""
    print(f"\n{'='*50}")
    print(f"📂 Processando: {csv_path.name}")

    with open(csv_path, "r", encoding="utf-8-sig") as f:
        reader = csv.DictReader(f)
        fieldnames = list(reader.fieldnames or [])
        rows = list(reader)

    # Novas colunas a adicionar
    new_cols = [
        "PDF Path", "PDF Size", "PDF Source", "Abstract from PDF",
        "Download Status",
        "PDF DOI", "PDF Meta Source", "PDF Abstract", "PDF Authors",
        "PDF Affiliations", "PDF Publisher", "PDF Citation Count",
        "Match Method",
    ]
    for col in new_cols:
        if col not in fieldnames:
            fieldnames.append(col)

    enriched = 0
    with_pdf = 0
    crossref_hits = 0
    openalex_hits = 0

    for idx, row in enumerate(rows):
        doi = row.get("DOI", "").strip()
        title = row.get("Title", "").strip()
        csv_authors = row.get("Authors", "").strip()

        if not doi and not title:
            stats["skipped"] += 1
            continue

        # --- PDF lookup ---
        pdf_path_str = ""
        pdf_size = ""
        pdf_source = ""
        abstract_from_pdf = ""
        download_status = ""
        canonical_hash = ""

        if doi:
            canonical_hash = doi_to_hash(doi)
        elif title:
            canonical_hash = title_to_hash(title)

        pdf_file = baseline / f"{canonical_hash}.pdf" if canonical_hash else None
        if pdf_file and pdf_file.exists():
            pdf_path_str = str(pdf_file)
            pdf_size = str(pdf_file.stat().st_size)
            with_pdf += 1

            # Check link_map for metadata
            link_entry = link_map.get(normalize_doi(doi), {}) if doi else {}
            if not link_entry and title:
                link_entry = link_map_by_title.get(title.lower(), {})

            if link_entry:
                pdf_source = link_entry.get("meta_source", "link_map")
                abstract_from_pdf = link_entry.get("abstract", "")
                download_status = "skipped_exists"

        if doi and doi.lower() in checkpoint:
            cp = checkpoint[doi.lower()]
            if not download_status:
                download_status = cp.get("status", "")
            if not pdf_source and cp.get("source"):
                pdf_source = cp.get("source", "")

        # --- Metadata enrichment ---
        meta = None
        meta_source = ""

        if doi:
            # Tenta link_map primeiro (já tem tudo)
            link_entry = link_map.get(normalize_doi(doi), {})
            if link_entry and link_entry.get("authors"):
                meta = {
                    "title": link_entry.get("record_title", ""),
                    "authors": link_entry.get("authors", ""),
                    "affiliations": link_entry.get("affiliations", ""),
                    "abstract": link_entry.get("abstract", ""),
                    "publisher": link_entry.get("publisher", ""),
                    "citation_count": link_entry.get("citation_count", ""),
                }
                meta_source = "link_map"
            else:
                # Crossref
                time.sleep(CROSSREF_DELAY)
                cr = fetch_crossref(doi)
                if cr:
                    meta = extract_crossref_metadata(cr)
                    meta_source = "crossref"
                    crossref_hits += 1
                else:
                    # OpenAlex fallback
                    time.sleep(OPENALEX_DELAY)
                    oa = fetch_openalex(doi)
                    if oa:
                        meta = extract_openalex_metadata(oa)
                        meta_source = "openalex"
                        openalex_hits += 1

        # --- Fill enrichment columns ---
        row["PDF Path"] = pdf_path_str
        row["PDF Size"] = pdf_size
        row["PDF Source"] = pdf_source
        row["Abstract from PDF"] = abstract_from_pdf
        row["Download Status"] = download_status

        if meta:
            row["PDF DOI"] = normalize_doi(doi) if doi else ""
            row["PDF Meta Source"] = meta_source
            row["PDF Abstract"] = meta.get("abstract", "")
            row["PDF Authors"] = meta.get("authors", "")
            row["PDF Affiliations"] = meta.get("affiliations", "")
            row["PDF Publisher"] = meta.get("publisher", "")
            row["PDF Citation Count"] = meta.get("citation_count", "")
            row["Match Method"] = compute_match_method(
                title, csv_authors,
                meta.get("title", ""),
                meta.get("authors", ""),
            )
            enriched += 1
        else:
            row["PDF DOI"] = ""
            row["PDF Meta Source"] = ""
            row["PDF Abstract"] = ""
            row["PDF Authors"] = ""
            row["PDF Affiliations"] = ""
            row["PDF Publisher"] = ""
            row["PDF Citation Count"] = ""
            row["Match Method"] = "no_doi" if not doi else "no_metadata"

    # --- Write in-place ---
    with open(csv_path, "w", encoding="utf-8-sig", newline="") as f:
        writer = csv.DictWriter(f, fieldnames=fieldnames, extrasaction="ignore")
        writer.writeheader()
        writer.writerows(rows)

    stats["total"] += len(rows)
    stats["enriched"] += enriched
    stats["with_pdf"] += with_pdf
    stats["crossref"] += crossref_hits
    stats["openalex"] += openalex_hits
    stats["bases_processed"] += 1

    print(f"  ✅ {len(rows)} registros | {with_pdf} com PDF | {enriched} enriquecidos")
    print(f"  📊 Crossref: {crossref_hits} | OpenAlex: {openalex_hits}")


# ==========================================
# CLI
# ==========================================
def main():
    parser = argparse.ArgumentParser(
        description="Etapa 5: Enriquece CSV consolidado com metadados Crossref/OpenAlex dos PDFs."
    )
    parser.add_argument(
        "-i", "--input-dir", default="research/sources/consolidated",
        help="Diretório com os CSVs consolidados (padrão: research/sources/consolidated)"
    )
    parser.add_argument(
        "--base", default=None,
        help="Processar apenas uma base específica (ex: scopus). Padrão: todas."
    )
    args = parser.parse_args()

    input_dir = Path(args.input_dir).resolve()
    if not input_dir.exists():
        print(f"❌ Diretório não encontrado: {input_dir}")
        return 1

    # Carrega link_map e checkpoint
    print("📦 Carregando link_map...")
    link_map = {}
    link_map_by_title = {}
    if LINK_MAP_FILE.exists():
        with open(LINK_MAP_FILE, encoding="utf-8") as f:
            for line in f:
                entry = json.loads(line.strip())
                doi = entry.get("doi", "").strip()
                if doi:
                    link_map[normalize_doi(doi)] = entry
                rt = entry.get("record_title", "").strip().lower()
                if rt:
                    link_map_by_title[rt] = entry
        print(f"   {len(link_map)} entradas com DOI, {len(link_map_by_title)} com título")

    print("📦 Carregando checkpoint...")
    checkpoint = {}
    if CHECKPOINT_FILE.exists():
        with open(CHECKPOINT_FILE, encoding="utf-8") as f:
            for line in f:
                entry = json.loads(line.strip())
                doi = entry.get("doi", "").strip()
                if doi:
                    checkpoint[doi.lower()] = entry
        print(f"   {len(checkpoint)} DOIs")

    # Encontra bases
    if args.base:
        csvs = [input_dir / f"{args.base}.csv"]
        if not csvs[0].exists():
            print(f"❌ CSV não encontrado: {csvs[0]}")
            return 1
    else:
        csvs = sorted(input_dir.glob("*.csv"))
        # Exclui _with_pdfs.csv (intermediários)
        csvs = [c for c in csvs if "_with_pdfs" not in c.name]

    print(f"\n🔍 {len(csvs)} bases para processar")

    stats = {
        "total": 0, "enriched": 0, "with_pdf": 0,
        "crossref": 0, "openalex": 0, "skipped": 0,
        "bases_processed": 0,
    }

    for csv_path in csvs:
        enrich_base(csv_path, BASELINE_DIR, link_map, link_map_by_title, checkpoint, stats)

    print(f"\n{'='*50}")
    print(f"📊 RESUMO ETAPA 3")
    print(f"{'='*50}")
    print(f"Bases processadas:  {stats['bases_processed']}")
    print(f"Total registros:    {stats['total']}")
    print(f"Com PDF:            {stats['with_pdf']}")
    print(f"Enriquecidos:       {stats['enriched']}")
    print(f"  Crossref:         {stats['crossref']}")
    print(f"  OpenAlex:         {stats['openalex']}")
    print(f"Sem DOI/skip:       {stats['skipped']}")


if __name__ == "__main__":
    exit(main())
