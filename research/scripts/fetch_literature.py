#!/usr/bin/env python3
"""Collect initial metadata for LLM + Process Mining literature.

The script queries Crossref and Semantic Scholar for a given topic and stores
results as JSONL/CSV. It can optionally download PDFs when a usable URL is
available.
"""

import argparse
import csv
import json
import os
import secrets
import sys
import time
import urllib.parse
import urllib.request
from pathlib import Path
from typing import Dict, List, Optional

BASE_DIR = Path(__file__).resolve().parents[1]
OUTPUT_DIR = BASE_DIR / "data" / "raw"
OUTPUT_DIR.mkdir(parents=True, exist_ok=True)


def fetch_json(url: str) -> Optional[dict]:
    req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0"})
    try:
        with urllib.request.urlopen(req, timeout=20) as response:
            return json.load(response)
    except Exception as exc:
        print(f"[warn] failed to fetch {url}: {exc}", file=sys.stderr)
        return None


def normalize_title(title: Optional[str]) -> str:
    if not title:
        return ""
    return re.sub(r"\s+", " ", title).strip().lower()


def extract_crossref(query: str, rows: int = 20) -> List[Dict[str, object]]:
    encoded_query = urllib.parse.quote(query)
    url = f"https://api.crossref.org/works?rows={rows}&query.title={encoded_query}"
    payload = fetch_json(url)
    if not payload:
        return []

    results: List[Dict[str, object]] = []
    for item in payload.get("message", {}).get("items", []):
        time.sleep(secrets.SystemRandom().uniform(0.7, 1.5))  # To avoid hitting rate limits
        title = item.get("title", [""])[0] if item.get("title") else ""
        authors = [a.get("family", "") + (", " + a.get("given", "") if a.get("given") else "") for a in item.get("author", [])]
        published = item.get("published-print") or item.get("published-online") or item.get("created") or {}
        year = None
        if isinstance(published, dict):
            year = published.get("date-parts", [[None]])[0][0]
        doi = item.get("DOI", "")
        results.append({
            "source": "crossref",
            "title": title,
            "authors": "; ".join(authors),
            "year": year,
            "venue": item.get("container-title", [""])[0] if item.get("container-title") else "",
            "doi": doi,
            "url": item.get("URL", ""),
            "abstract": "",
            "pdf_url": "",
        })
    return results


def extract_semantic_scholar(query: str, rows: int = 20) -> List[Dict[str, object]]:
    encoded_query = urllib.parse.quote(query)
    url = (
        f"https://api.semanticscholar.org/graph/v1/paper/search?query={encoded_query}"
        f"&fields=title,authors,year,venue,abstract,url,externalIds,openAccessPdf"
        f"&limit={rows}"
    )
    payload = fetch_json(url)
    if not payload:
        return []

    results: List[Dict[str, object]] = []
    for item in payload.get("data", []):
        time.sleep(secrets.SystemRandom().uniform(0.7, 1.5))  # To avoid hitting rate limits
        authors = [a.get("name", "") for a in item.get("authors", [])]
        pdf_url = ""
        pdf_obj = item.get("openAccessPdf") or {}
        if isinstance(pdf_obj, dict):
            pdf_url = pdf_obj.get("url", "")
        ext_ids = item.get("externalIds", {}) or {}
        results.append({
            "source": "semanticscholar",
            "title": item.get("title", ""),
            "authors": "; ".join(authors),
            "year": item.get("year"),
            "venue": item.get("venue", ""),
            "doi": ext_ids.get("DOI", ""),
            "url": item.get("url", ""),
            "abstract": item.get("abstract", "") or "",
            "pdf_url": pdf_url,
        })
    return results


def merge_results(items: List[Dict[str, object]]) -> List[Dict[str, object]]:
    merged: Dict[str, Dict[str, object]] = {}
    for item in items:
        title_key = normalize_title(item.get("title"))
        if not title_key:
            continue
        existing = merged.get(title_key)
        if existing is None:
            merged[title_key] = dict(item)
        else:
            for key, value in item.items():
                if value and not existing.get(key):
                    existing[key] = value
    return list(merged.values())


def store_results(results: List[Dict[str, object]], base_name: str) -> None:
    output_dir = OUTPUT_DIR / base_name
    output_dir.mkdir(parents=True, exist_ok=True)

    json_path = output_dir / "results.jsonl"
    with json_path.open("w", encoding="utf-8") as handle:
        for result in results:
            handle.write(json.dumps(result, ensure_ascii=False) + "\n")

    csv_path = output_dir / "results.csv"
    fieldnames = ["source", "title", "authors", "year", "venue", "doi", "url", "abstract", "pdf_url"]
    with csv_path.open("w", encoding="utf-8", newline="") as handle:
        writer = csv.DictWriter(handle, fieldnames=fieldnames)
        writer.writeheader()
        for result in results:
            writer.writerow({key: result.get(key, "") for key in fieldnames})


def maybe_download_pdf(result: Dict[str, object], output_dir: Path) -> None:
    pdf_url = result.get("pdf_url") or result.get("url") or ""
    if not pdf_url:
        return
    if not pdf_url.lower().startswith("http"):
        return
    safe_name = re.sub(r"[^a-zA-Z0-9._-]+", "_", str(result.get("title", "paper")))[:80] or "paper"
    target_path = output_dir / f"{safe_name}.pdf"
    if target_path.exists():
        return
    try:
        req = urllib.request.Request(pdf_url, headers={"User-Agent": "Mozilla/5.0"})
        with urllib.request.urlopen(req, timeout=20) as response:
            if response.info().get_content_type() == "application/pdf" or pdf_url.lower().endswith(".pdf"):
                target_path.write_bytes(response.read())
                print(f"[downloaded] {target_path.name}")
    except Exception as exc:
        print(f"[warn] could not download {pdf_url}: {exc}", file=sys.stderr)


def main() -> None:
    parser = argparse.ArgumentParser(description="Collect initial literature metadata for LLM + Process Mining")
    parser.add_argument("--query", default="process mining large language model", help="Search query")
    parser.add_argument("--rows", type=int, default=30, help="Number of records to retrieve from each source")
    parser.add_argument("--download-pdfs", action="store_true", help="Attempt to download PDFs when a URL is available")
    parser.add_argument("--name", default=None,
                    help="Name for the output directory (if not specified, derived from query)")
    args = parser.parse_args()

    crossref_results = extract_crossref(args.query, rows=args.rows)
    semantic_results = extract_semantic_scholar(args.query, rows=args.rows)

    merged = merge_results(crossref_results + semantic_results)
    merged = sorted(merged, key=lambda item: (str(item.get("year") or ""), str(item.get("title", ""))))

    # Usa --name se fornecido, caso contrário deriva do query com normalização
    if args.name:
        base_name = args.name
    else:
        base_name = re.sub(r"[^a-zA-Z0-9._-]+", "_", args.query.lower())[:80] or "query"
    
    store_results(merged, base_name)

    if args.download_pdfs:
        pdf_dir = OUTPUT_DIR / base_name / "pdfs"
        pdf_dir.mkdir(parents=True, exist_ok=True)
        for result in merged:
            maybe_download_pdf(result, pdf_dir)

    print(f"Collected {len(merged)} unique records into {OUTPUT_DIR / base_name}")


if __name__ == "__main__":
    main()
