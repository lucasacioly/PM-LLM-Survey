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
import re
import time
import urllib.parse
import urllib.request
from pathlib import Path
from typing import Dict, List, Optional

# Adiciona caminho para a biblioteca utils (ajuste conforme sua estrutura)
sys.path.append(str(Path(__file__).resolve().parents[1]))  # Add project root to sys.path
from utils.logger import ResearchLogger

BASE_DIR = Path(__file__).resolve().parents[1]
OUTPUT_DIR = BASE_DIR / "data" / "raw"
OUTPUT_DIR.mkdir(parents=True, exist_ok=True)


def fetch_json(url: str) -> Optional[dict]:
    req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0"})
    retries = 3
    for attempt in range(retries + 1):
        try:
            with urllib.request.urlopen(req, timeout=20) as response:
                return json.load(response)
        except urllib.error.HTTPError as e:
            if e.code == 429:  # Rate limit exceeded
                wait_time = 2 ** attempt  # Expo. backoff: 2s, 4s, 8s...
                logger.warning(f"Rate limit hit (429). Waiting {wait_time}s before retry...")
                time.sleep(wait_time)
            else:
                logger.error(f"HTTPError {e.code} while fetching {url}: {e}")
                return None
        except Exception as exc:
            logger.error(f"Failed to fetch {url}: {exc}")
            return None
    return None  # Failed after retries


def normalize_title(title: Optional[str]) -> str:
    """Normaliza o título para comparação."""
    if not title:
        return ""
    return re.sub(r"\s+", " ", title).strip().lower()


def extract_crossref(query: str, rows: int = 20) -> List[Dict[str, object]]:
    """Consulta Crossref e retorna metadados."""
    encoded_query = urllib.parse.quote(query)
    url = f"https://api.crossref.org/works?rows={rows}&query.title={encoded_query}"
    
    logger.info(f"Querying Crossref: {url}")
    payload = fetch_json(url)
    if not payload:
        logger.warning("Crossref returned no data or failed to load.")
        return []

    results: List[Dict[str, object]] = []
    for item in payload.get("message", {}).get("items", []):
        time.sleep(secrets.SystemRandom().uniform(0.7, 1.5))  # Avoid rate limits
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

    logger.info(f"Retrieved {len(results)} articles from Crossref")
    return results


def extract_semantic_scholar(query: str, rows: int = 20) -> List[Dict[str, object]]:
    """Consulta Semantic Scholar."""
    encoded_query = urllib.parse.quote(query)
    url = (
        f"https://api.semanticscholar.org/graph/v1/paper/search?query={encoded_query}"
        f"&fields=title,authors,year,venue,abstract,url,externalIds,openAccessPdf"
        f"&limit={rows}"
    )
    logger.info(f"Querying Semantic Scholar: {url}")
    time.sleep(3)
    payload = fetch_json(url)
    if not payload:
        logger.warning("Semantic Scholar returned no data or failed to load.")
        return []

    results: List[Dict[str, object]] = []
    for item in payload.get("data", []):
        time.sleep(secrets.SystemRandom().uniform(0.7, 1.5))  # Avoid rate limits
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

    logger.info(f"Retrieved {len(results)} articles from Semantic Scholar")
    return results


def merge_results(items: List[Dict[str, object]]) -> List[Dict[str, object]]:
    """Mescla resultados e remove duplicatas."""
    merged: Dict[str, Dict[str, object]] = {}
    for item in items:
        title_key = normalize_title(item.get("title"))
        if not title_key:
            continue

        existing = merged.get(title_key)
        if existing is None:
            merged[title_key] = dict(item)  # Primeira ocorrência
        else:
            for key, value in item.items():
                if value and not existing.get(key):
                    existing[key] = value
                    logger.debug(f"Enhanced result: filled {key} from source '{item['source']}'")

    merged_results = list(merged.values())
    logger.info(f"Merged {len(merged_results)} unique articles.")
    return merged_results


def store_results(results: List[Dict[str, object]], base_name: str) -> None:
    """Salva em JSONL e CSV."""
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

    logger.info(f"Saved {len(results)} articles to {output_dir / 'results.jsonl'} and {csv_path}")


def maybe_download_pdf(result: Dict[str, object], output_dir: Path) -> None:
    """Tenta baixar PDF se URL disponível."""
    pdf_url = result.get("pdf_url") or result.get("url") or ""
    if not pdf_url:
        return

    if not pdf_url.lower().startswith("http"):
        logger.debug(f"Skipping {pdf_url}: Not an HTTP URL")
        return

    safe_name = re.sub(r"[^a-zA-Z0-9._-]+", "_", str(result.get("title", "paper")))[:80] or "paper"
    target_path = output_dir / f"{safe_name}.pdf"

    if target_path.exists():
        logger.debug(f"Skipping download: {target_path.name} already exists.")
        return

    try:
        req = urllib.request.Request(pdf_url, headers={"User-Agent": "Mozilla/5.0"})
        with urllib.request.urlopen(req, timeout=20) as response:
            content_type = response.info().get_content_type()
            if content_type == "application/pdf" or pdf_url.lower().endswith(".pdf"):
                target_path.write_bytes(response.read())
                logger.info(f"[downloaded] {target_path.name}")
    except Exception as exc:
        logger.warning(f"Could not download {pdf_url}: {exc}")


def main() -> None:
    parser = argparse.ArgumentParser(description="Collect initial literature metadata for LLM + Process Mining")
    parser.add_argument("--query", default="process mining large language model",
                        help="Search query (e.g., 'process mining AND large language model')")
    parser.add_argument("--rows", type=int, default=30,
                        help="Number of records to retrieve from each source")
    parser.add_argument("--download-pdfs", action="store_true",
                        help="Attempt to download PDFs when a URL is available")
    parser.add_argument("--name", default=None,
                        help="Name for the output directory (if not specified, derived from query)")
    
    args = parser.parse_args()

    # Define o diretório base para logs
    log_dir = OUTPUT_DIR  # Pode ser um diretório específico

    # Inicializa o logger
    global logger
    logger = ResearchLogger.create_for_project(log_dir, name="fetch_literature").get_logger()

    logger.info(f"Starting literature collection with query: '{args.query}'")
    logger.info(f"Number of records per source: {args.rows}")

    # Coleta dos dados
    crossref_results = extract_crossref(args.query, rows=args.rows)
    semantic_results = extract_semantic_scholar(args.query, rows=args.rows)

    # Mescla e ordena
    merged = merge_results(crossref_results + semantic_results)
    merged.sort(key=lambda item: (str(item.get("year") or ""), str(item.get("title", ""))))
    
    logger.info(f"Collected {len(merged)} unique records")

    # Armazena os dados
    base_name = args.name if args.name else re.sub(r"[^a-zA-Z0-9._-]+", "_", args.query.lower())[:80] or "query"
    store_results(merged, base_name)

    # Baixa PDFs se solicitado
    if args.download_pdfs:
        pdf_dir = OUTPUT_DIR / base_name / "pdfs"
        pdf_dir.mkdir(parents=True, exist_ok=True)
        for i, result in enumerate(merged):
            maybe_download_pdf(result, pdf_dir)

    logger.info(f"Completed: {len(merged)} articles saved to {OUTPUT_DIR}/{base_name}")
    logger.info("Done.")


if __name__ == "__main__":
    main()