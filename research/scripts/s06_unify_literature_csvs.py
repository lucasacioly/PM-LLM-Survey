#!/usr/bin/env python3
"""
s06_unify_literature_csvs.py
----------------------------
Etapa 6 do pipeline: unifica os CSVs das 6 bases de literatura (IEEE, WoS, Scopus,
ScienceDirect, ACM, Springer) em um único corpus, removendo duplicatas por DOI exato
+ fuzzy title e mantendo os campos relevantes para a revisão.

Este módulo é também a biblioteca compartilhada de schemas e normalizadores: as
etapas 2 (s02_consolidate_csvs) e 3 (s03_link_manual_pdfs) importam daqui os mesmos
parsers e funções de normalização, garantindo que as colunas de entrada e as de
saída sejam construídas com regras idênticas.

Saídas: 06_unified_literature_review.csv e 06_unification_log.json
"""

import csv
import io
import re
import json
import argparse
from pathlib import Path
from dataclasses import dataclass, field, asdict
from typing import Dict, List, Optional, Set, Any
from rapidfuzz import fuzz, process
from datetime import datetime
from collections import defaultdict


# ==========================================
# Configuração de Prioridade das Fontes
# ==========================================
SOURCE_PRIORITY = {
    "Scopus": 1,
    "Web of Science": 2,
    "IEEE Xplore": 3,
    "ScienceDirect": 4,
    "Springer Nature": 5,
    "ACM Digital Library": 6,
    "arXiv": 7,
    "API Crossref/Semantic Scholar": 8,
}

SOURCE_DISPLAY_NAME = {
    "scopus": "Scopus",
    "wos": "Web of Science",
    "ieee": "IEEE Xplore",
    "sciencedirect": "ScienceDirect",
    "springer": "Springer Nature",
    "acm": "ACM Digital Library",
    "arxiv": "arXiv",
    "api": "API Crossref/Semantic Scholar",
}

# Rótulo de fonte para CSVs consolidados (1 arquivo por base).
CONSOLIDATED_SOURCE_BY_FILE = {
    "scopus.csv": "Scopus",
    "web-of-science.csv": "Web of Science",
    "ieee-xplore.csv": "IEEE Xplore",
    "springer-nature.csv": "Springer Nature",
    "arxiv.csv": "arXiv",
    "acm-digital-library.csv": "ACM Digital Library",
    "api-extra.csv": "API Crossref/Semantic Scholar",
}

# ==========================================
# Colunas de Saída Unificadas (18 colunas)
# ==========================================
OUTPUT_HEADERS = [
    "Title",
    "Authors",
    "Author Affiliations",
    "Publication Title",
    "Publication Year",
    "Volume",
    "Issue",
    "Start Page",
    "End Page",
    "DOI",
    "Abstract",
    "Keywords",
    "Document Type",
    "Source Databases",
    "Citation Count",
    "URL",
    "Publisher",
    "ISSN/ISBN",
    # Colunas de PDF (etapa 5): metadados do PDF lado a lado
    "PDF Path",
    "PDF Size",
    "PDF Source",
    "Abstract from PDF",
    "Download Status",
    "PDF DOI",
    "PDF Meta Source",
    "PDF Abstract",
    "PDF Authors",
    "PDF Affiliations",
    "PDF Publisher",
    "PDF Citation Count",
    "Match Method",
]


# ==========================================
# Utilitários de Normalização
# ==========================================
def normalize_doi(doi: str) -> str:
    """Normaliza DOI para comparação exata."""
    if not doi:
        return ""
    doi = doi.strip()
    doi = re.sub(r"^(https?://)?(doi\.org/)?", "", doi, flags=re.IGNORECASE)
    doi = doi.strip("/")
    doi = doi.lower()
    return doi


def normalize_title(title: str) -> str:
    """Normaliza título para fuzzy matching."""
    if not title:
        return ""
    title = title.lower()
    title = re.sub(r"[^\w\s]", " ", title)
    title = re.sub(r"\s+", " ", title)
    return title.strip()


def normalize_authors(authors: str) -> str:
    """Normaliza autores: separa por ponto e vírgula, remove espaços extras."""
    if not authors:
        return ""
    parts = re.split(r"[;,]", authors)
    cleaned = [p.strip() for p in parts if p.strip()]
    return "; ".join(cleaned)


def normalize_year(year: Any) -> int:
    """Extrai ano inteiro."""
    if not year:
        return 0
    m = re.search(r"\b(19|20)\d{2}\b", str(year))
    return int(m.group(0)) if m else 0


def clean_text(text: str) -> str:
    """Limpa texto para CSV (remove quebras de linha extras, aspas)."""
    if not text:
        return ""
    text = text.replace("\n", " ").replace("\r", " ")
    text = re.sub(r"\s+", " ", text)
    return text.strip()


# ==========================================
# Dataclass do Registro Unificado
# ==========================================
@dataclass
class UnifiedRecord:
    title: str = ""
    authors: str = ""
    author_affiliations: str = ""
    publication_title: str = ""
    publication_year: int = 0
    volume: str = ""
    issue: str = ""
    start_page: str = ""
    end_page: str = ""
    doi: str = ""
    abstract: str = ""
    keywords: str = ""
    document_type: str = ""
    source_databases: Set[str] = field(default_factory=set)
    citation_count: int = 0
    url: str = ""
    publisher: str = ""
    issn_isbn: str = ""

    # Colunas de PDF (etapa 5)
    pdf_path: str = ""
    pdf_size: str = ""
    pdf_source: str = ""
    abstract_from_pdf: str = ""
    download_status: str = ""
    pdf_doi: str = ""
    pdf_meta_source: str = ""
    pdf_abstract: str = ""
    pdf_authors: str = ""
    pdf_affiliations: str = ""
    pdf_publisher: str = ""
    pdf_citation_count: int = 0
    match_method: str = ""

    # Controle interno
    _norm_title: str = field(default="", repr=False)
    _norm_doi: str = field(default="", repr=False)
    _source_records: List[Dict] = field(default_factory=list, repr=False)

    def __post_init__(self):
        self._norm_title = normalize_title(self.title)
        self._norm_doi = normalize_doi(self.doi)

    def add_source(self, source: str, record: Dict):
        self.source_databases.add(source)
        self._source_records.append({"source": source, "data": record})

    def merge_priority(self, other: "UnifiedRecord") -> "UnifiedRecord":
        """Mescla outro registro neste, priorizando fonte de maior prioridade por campo."""
        # Coleta todas as fontes com seus dados
        all_sources = {}
        for src_rec in self._source_records:
            src = src_rec["source"]
            if src not in all_sources:
                all_sources[src] = src_rec["data"]
        for src_rec in other._source_records:
            src = src_rec["source"]
            if src not in all_sources:
                all_sources[src] = src_rec["data"]
        
        # Para cada campo, escolhe o valor da fonte de MAIOR prioridade
        # que tenha valor não-vazio (backfill de campos vazios em fontes
        # de prioridade alta, ex.: DOI ausente no WoS mas presente no Crossref).
        for field_name in [
            "title", "authors", "author_affiliations", "publication_title",
            "publication_year", "volume", "issue", "start_page", "end_page",
            "doi", "abstract", "keywords", "document_type",
            "url", "publisher", "issn_isbn",
            # PDF fields: preferir maior prioridade com valor não-vazio
            "pdf_path", "pdf_size", "pdf_source", "abstract_from_pdf",
            "download_status", "pdf_doi", "pdf_meta_source", "pdf_abstract",
            "pdf_authors", "pdf_affiliations", "pdf_publisher",
            "pdf_citation_count", "match_method",
        ]:
            best_val = ""
            best_prio = 99
            for src, src_data in all_sources.items():
                src_prio = SOURCE_PRIORITY.get(src, 99)
                if src_prio > best_prio:
                    continue
                raw_val = self._extract_field_from_source(src_data, field_name)
                if raw_val in (None, ""):
                    continue
                if src_prio < best_prio:
                    best_prio = src_prio
                    best_val = raw_val
            if best_val not in (None, ""):
                setattr(self, field_name, best_val)
        
        # Para citation_count, pega o máximo
        self.citation_count = max(self.citation_count, other.citation_count)
        
        self.source_databases.update(other.source_databases)
        self._source_records.extend(other._source_records)
        self._norm_title = normalize_title(self.title)
        self._norm_doi = normalize_doi(self.doi)
        return self
    
    def _extract_field_from_source(self, src_data: Dict, field_name: str):
        """Extrai valor do campo do registro bruto da fonte."""
        # Mapeamento de campos unificados para colunas originais por fonte
        # Usa heurística baseada nas chaves comuns
        field_map = {
            "title": ["Document Title", "Article Title", "Title", "Item Title"],
            "authors": ["Authors", "Author", "Author full names", "Authors"],
            "author_affiliations": ["Author Affiliations", "Affiliations", "Addresses", "Affiliation"],
            "publication_title": ["Publication Title", "Source Title", "Publication Title", "Book Series Title"],
            "publication_year": ["Publication Year", "Year", "Publication Year"],
            "volume": ["Volume", "Journal Volume"],
            "issue": ["Issue", "Journal Issue"],
            "start_page": ["Start Page", "Page start", "Pages"],
            "end_page": ["End Page", "Page end"],
            "doi": ["DOI", "Item DOI"],
            "abstract": ["Abstract", "Abstract Note"],
            "keywords": ["Author Keywords", "Keywords Plus", "Index Keywords", "Manual Tags", "Automatic Tags"],
            "document_type": ["Document Type", "Item Type", "Publication Type", "Content Type"],
            "citation_count": ["Article Citation Count", "Times Cited, WoS Core", "Times Cited, All Databases", "Cited by"],
            "url": ["PDF Link", "DOI Link", "Link", "Url", "URL"],
            "publisher": ["Publisher", "Source"],
            "issn_isbn": ["ISSN", "ISBN", "eISSN", "ISBNs", "EID"],
            "pdf_path": ["PDF Path"],
            "pdf_size": ["PDF Size"],
            "pdf_source": ["PDF Source"],
            "abstract_from_pdf": ["Abstract from PDF"],
            "download_status": ["Download Status"],
            "pdf_doi": ["PDF DOI"],
            "pdf_meta_source": ["PDF Meta Source"],
            "pdf_abstract": ["PDF Abstract"],
            "pdf_authors": ["PDF Authors"],
            "pdf_affiliations": ["PDF Affiliations"],
            "pdf_publisher": ["PDF Publisher"],
            "pdf_citation_count": ["PDF Citation Count"],
            "match_method": ["Match Method"],
        }
        
        possible_keys = field_map.get(field_name, [field_name])
        for key in possible_keys:
            if key in src_data and src_data[key]:
                val = src_data[key]
                if field_name == "publication_year":
                    return normalize_year(val)
                elif field_name == "pdf_citation_count":
                    try:
                        return int(float(val)) if val else 0
                    except (ValueError, TypeError):
                        return 0
                elif field_name == "citation_count":
                    try:
                        return int(float(val)) if val else 0
                    except (ValueError, TypeError):
                        return 0
                elif field_name in ["authors"]:
                    return normalize_authors(val)
                elif field_name in ["start_page", "end_page"]:
                    # Trata pages combinados
                    if field_name == "start_page" and "Pages" in key:
                        parts = re.split(r"[–-]", str(val))
                        return parts[0].strip() if parts else val
                    elif field_name == "end_page" and "Pages" in key:
                        parts = re.split(r"[–-]", str(val))
                        return parts[1].strip() if len(parts) > 1 else ""
                return val
        return ""

    def to_row(self) -> List[str]:
        return [
            clean_text(self.title),
            clean_text(self.authors),
            clean_text(self.author_affiliations),
            clean_text(self.publication_title),
            str(self.publication_year) if self.publication_year else "",
            clean_text(self.volume),
            clean_text(self.issue),
            clean_text(self.start_page),
            clean_text(self.end_page),
            clean_text(self.doi),
            clean_text(self.abstract),
            clean_text(self.keywords),
            clean_text(self.document_type),
            "; ".join(sorted(self.source_databases)),
            str(self.citation_count) if self.citation_count else "",
            clean_text(self.url),
            clean_text(self.publisher),
            clean_text(self.issn_isbn),
            # PDF columns
            clean_text(self.pdf_path),
            clean_text(self.pdf_size),
            clean_text(self.pdf_source),
            clean_text(self.abstract_from_pdf),
            clean_text(self.download_status),
            clean_text(self.pdf_doi),
            clean_text(self.pdf_meta_source),
            clean_text(self.pdf_abstract),
            clean_text(self.pdf_authors),
            clean_text(self.pdf_affiliations),
            clean_text(self.pdf_publisher),
            str(self.pdf_citation_count) if self.pdf_citation_count else "",
            clean_text(self.match_method),
        ]


# ==========================================
# Parsers por Fonte
# ==========================================
def parse_sciencedirect(row: Dict) -> Optional[UnifiedRecord]:
    doi = normalize_doi(row.get("DOI", ""))
    if not doi and not row.get("Document Title", "").strip():
        return None
    return UnifiedRecord(
        title=row.get("Document Title", ""),
        authors=normalize_authors(row.get("Authors", "")),
        author_affiliations=row.get("Author Affiliations", ""),
        publication_title=row.get("Publication Title", ""),
        publication_year=normalize_year(row.get("Publication Year", "")),
        volume=row.get("Volume", ""),
        issue=row.get("Issue", ""),
        start_page=row.get("Start Page", ""),
        end_page=row.get("End Page", ""),
        doi=doi,
        abstract=row.get("Abstract", ""),
        keywords=row.get("Author Keywords", "") or row.get("IEEE Terms", ""),
        document_type=row.get("Document Type", "Article"),
        citation_count=int(row.get("Article Citation Count", 0) or 0),
        url=row.get("PDF Link", ""),
        publisher=row.get("Publisher", ""),
        issn_isbn=row.get("ISSN", "") or row.get("ISBNs", ""),
    )


def parse_ieee(row: Dict) -> Optional[UnifiedRecord]:
    doi = normalize_doi(row.get("DOI", ""))
    if not doi and not row.get("Document Title", "").strip():
        return None
    cited = row.get("Article Citation Count", "") or row.get("Citation Count", "")
    try:
        citation_count = int(cited) if cited and str(cited).isdigit() else 0
    except (ValueError, TypeError):
        citation_count = 0
    return UnifiedRecord(
        title=row.get("Document Title", ""),
        authors=normalize_authors(row.get("Authors", "")),
        author_affiliations=row.get("Author Affiliations", ""),
        publication_title=row.get("Publication Title", ""),
        publication_year=normalize_year(row.get("Publication Year", "")),
        volume=row.get("Volume", ""),
        issue=row.get("Issue", ""),
        start_page=row.get("Start Page", ""),
        end_page=row.get("End Page", ""),
        doi=doi,
        abstract=row.get("Abstract", ""),
        keywords=row.get("Author Keywords", "") or row.get("IEEE Terms", ""),
        document_type=row.get("Document Type", "Conference Paper"),
        citation_count=citation_count,
        url=row.get("PDF Link", ""),
        publisher=row.get("Publisher", ""),
        issn_isbn=row.get("ISSN", "") or row.get("ISBNs", ""),
    )


def parse_wos(row: Dict) -> Optional[UnifiedRecord]:
    doi = normalize_doi(row.get("DOI", ""))
    title = row.get("Article Title", "") or row.get("Title", "")
    if not doi and not title.strip():
        return None
    
    cited = row.get("Times Cited, WoS Core", "") or row.get("Times Cited, All Databases", "") or "0"
    try:
        citation_count = int(float(cited)) if cited else 0
    except (ValueError, TypeError):
        citation_count = 0
    
    return UnifiedRecord(
        title=title,
        authors=normalize_authors(row.get("Authors", "") or row.get("Author Full Names", "")),
        author_affiliations=row.get("Affiliations", "") or row.get("Addresses", ""),
        publication_title=row.get("Source Title", "") or row.get("Book Series Title", ""),
        publication_year=normalize_year(row.get("Publication Year", "") or row.get("Year", "")),
        volume=row.get("Volume", ""),
        issue=row.get("Issue", ""),
        start_page=row.get("Start Page", "") or row.get("Page Start", ""),
        end_page=row.get("End Page", "") or row.get("Page End", ""),
        doi=doi,
        abstract=row.get("Abstract", ""),
        keywords=row.get("Author Keywords", "") or row.get("Keywords Plus", ""),
        document_type=row.get("Document Type", ""),
        citation_count=citation_count,
        url=row.get("DOI Link", "") or row.get("Link", ""),
        publisher=row.get("Publisher", ""),
        issn_isbn=row.get("ISSN", "") or row.get("eISSN", "") or row.get("ISBN", ""),
    )


def parse_acm(row: Dict) -> Optional[UnifiedRecord]:
    doi = normalize_doi(row.get("DOI", "") or row.get("Url", "").split("doi.org/")[-1] if row.get("Url") else "")
    if not doi and not row.get("Title", "").strip():
        return None
    pages = row.get("Pages", "") or row.get("Page start", "") or ""
    start_page, end_page = "", ""
    if pages:
        parts = re.split(r"[–-]", pages)
        if len(parts) >= 1:
            start_page = parts[0].strip()
        if len(parts) >= 2:
            end_page = parts[1].strip()
    return UnifiedRecord(
        title=row.get("Title", ""),
        authors=normalize_authors(row.get("Author", "")),
        author_affiliations="",
        publication_title=row.get("Publication Title", ""),
        publication_year=normalize_year(row.get("Publication Year", "")),
        volume=row.get("Volume", ""),
        issue=row.get("Issue", ""),
        start_page=start_page,
        end_page=end_page,
        doi=doi,
        abstract=row.get("Abstract Note", ""),
        keywords=row.get("Manual Tags", "") or row.get("Automatic Tags", ""),
        document_type=row.get("Item Type", ""),
        citation_count=0,
        url=row.get("Url", "") or row.get("Link Attachments", ""),
        publisher=row.get("Publisher", ""),
        issn_isbn=row.get("ISBN", "") or row.get("ISSN", ""),
    )


def parse_springer(row: Dict) -> Optional[UnifiedRecord]:
    doi = normalize_doi(row.get("Item DOI", ""))
    title = row.get("Item Title", "")
    if not doi and not title.strip():
        return None
    pages = row.get("Page", "") or row.get("Pages", "")
    start_page, end_page = "", ""
    if pages:
        parts = re.split(r"[–\-]", pages)
        start_page = parts[0].strip() if parts else ""
        end_page = parts[1].strip() if len(parts) > 1 else ""
    return UnifiedRecord(
        title=title,
        authors=normalize_authors(row.get("Authors", "")),
        author_affiliations="",
        publication_title=row.get("Publication Title", ""),
        publication_year=normalize_year(row.get("Publication Year", "")),
        volume=row.get("Journal Volume", ""),
        issue=row.get("Journal Issue", ""),
        start_page=start_page,
        end_page=end_page,
        doi=doi,
        abstract="",
        keywords="",
        document_type=row.get("Content Type", ""),
        citation_count=0,
        url=row.get("URL", ""),
        publisher="Springer Nature",
        issn_isbn="",
    )


def parse_arxiv(row: Dict) -> Optional[UnifiedRecord]:
    """Parser para exports de busca avançada do arXiv (planilha HTML)."""
    title = row.get("title", "")
    arxiv_id = row.get("list-title", "")
    if not title.strip() and not arxiv_id.strip():
        return None

    # Ano derivado do ID (ex.: "arXiv:2609.01320" -> 2026)
    year = 0
    m = re.search(r"arXiv:(\d{4})", arxiv_id.strip())
    if m:
        yy = int(m.group(1)[:2])
        year = 2000 + yy if yy <= 40 else 1900 + yy

    authors = row.get("authors", "") or ""
    authors = re.sub(r"^Authors:\s*", "", authors.strip(), flags=re.IGNORECASE)

    abstract = (row.get("abstract", "") or row.get("abstract-full", "") or "")
    abstract = re.sub(r"^Abstract:\s*", "", abstract.strip(), flags=re.IGNORECASE)

    return UnifiedRecord(
        title=title,
        authors=normalize_authors(authors),
        author_affiliations="",
        publication_title="arXiv",
        publication_year=year,
        volume="",
        issue="",
        start_page="",
        end_page="",
        doi="",
        abstract=abstract,
        keywords="",
        document_type="Preprint",
        citation_count=0,
        url=row.get("list-title href", ""),
        publisher="arXiv",
        issn_isbn="",
    )


def parse_consolidated(row: Dict) -> Optional[UnifiedRecord]:
    """Parser para CSVs já normalizados no schema unificado (output do consolidate_csvs.py).
    Inclui colunas PDF_* da etapa 5 (s05_enrich_consolidated_csv.py)."""
    title = row.get("Title", "")
    doi = normalize_doi(row.get("DOI", ""))
    if not title.strip() and not doi:
        return None
    try:
        citation_count = int(float(row.get("Citation Count", 0) or 0))
    except (ValueError, TypeError):
        citation_count = 0
    try:
        pdf_citation_count = int(float(row.get("PDF Citation Count", 0) or 0))
    except (ValueError, TypeError):
        pdf_citation_count = 0
    return UnifiedRecord(
        title=title,
        authors=row.get("Authors", ""),
        author_affiliations=row.get("Author Affiliations", ""),
        publication_title=row.get("Publication Title", ""),
        publication_year=normalize_year(row.get("Publication Year", "")),
        volume=row.get("Volume", ""),
        issue=row.get("Issue", ""),
        start_page=row.get("Start Page", ""),
        end_page=row.get("End Page", ""),
        doi=doi,
        abstract=row.get("Abstract", ""),
        keywords=row.get("Keywords", ""),
        document_type=row.get("Document Type", ""),
        citation_count=citation_count,
        url=row.get("URL", ""),
        publisher=row.get("Publisher", ""),
        issn_isbn=row.get("ISSN/ISBN", ""),
        # PDF columns
        pdf_path=row.get("PDF Path", ""),
        pdf_size=row.get("PDF Size", ""),
        pdf_source=row.get("PDF Source", ""),
        abstract_from_pdf=row.get("Abstract from PDF", ""),
        download_status=row.get("Download Status", ""),
        pdf_doi=row.get("PDF DOI", ""),
        pdf_meta_source=row.get("PDF Meta Source", ""),
        pdf_abstract=row.get("PDF Abstract", ""),
        pdf_authors=row.get("PDF Authors", ""),
        pdf_affiliations=row.get("PDF Affiliations", ""),
        pdf_publisher=row.get("PDF Publisher", ""),
        pdf_citation_count=pdf_citation_count,
        match_method=row.get("Match Method", ""),
    )


def parse_scopus(row: Dict) -> Optional[UnifiedRecord]:
    doi = normalize_doi(row.get("DOI", ""))
    title = row.get("Title", "")
    if not doi and not title.strip():
        return None
    cited = row.get("Cited by", "") or row.get("Cited by Count", "")
    return UnifiedRecord(
        title=title,
        authors=normalize_authors(row.get("Authors", "") or row.get("Author full names", "")),
        author_affiliations=row.get("Affiliations", ""),
        publication_title=row.get("Source title", ""),
        publication_year=normalize_year(row.get("Year", "")),
        volume=row.get("Volume", ""),
        issue=row.get("Issue", ""),
        start_page=row.get("Page start", ""),
        end_page=row.get("Page end", ""),
        doi=doi,
        abstract=row.get("Abstract", ""),
        keywords=row.get("Author Keywords", "") or row.get("Index Keywords", ""),
        document_type=row.get("Document Type", ""),
        citation_count=int(cited) if str(cited).isdigit() else 0,
        url=row.get("Link", ""),
        publisher=row.get("Source", ""),
        issn_isbn=row.get("EID", ""),
    )


PARSERS = {
    "sciencedirect": parse_sciencedirect,
    "ieee": parse_ieee,
    "wos": parse_wos,
    "acm": parse_acm,  # parse_acm cobre o schema Zotero (Minha biblioteca.csv)
    "springer": parse_springer,
    "scopus": parse_scopus,
    "arxiv": parse_arxiv,
    "zotero": parse_acm,
    "consolidated": parse_consolidated,
}


def detect_schema(headers: List[str]) -> Optional[str]:
    """Detecta o schema (tipo de export) a partir das colunas do CSV.

    Mais robusto que detectar por nome de arquivo/pasta: permite diferenciar
    exports de vendedor (IEEE, Scopus, WoS, Springer) dos exports do Zotero
    ("Minha biblioteca.csv") e do formulário HTML do arXiv.
    """
    h = {str(x).strip().lower() for x in headers}

    if "list-title" in h and "search-hit" in h:
        return "arxiv"
    if "item type" in h and "abstract note" in h:
        return "zotero"
    if "item title" in h and "item doi" in h:
        return "springer"
    if "article title" in h and "source title" in h:
        return "wos"
    if "title" in h and "source title" in h and "author full names" in h:
        return "scopus"
    if "document title" in h and "publication title" in h and "abstract" in h:
        return "ieee"
    if {"title", "authors", "doi", "abstract", "publication year"} <= h and \
       "source databases" in h:
        return "consolidated"

    # Fallback conservador: schema unificado (saída do consolidate)
    if {"title", "authors", "doi", "abstract", "publication year", "publication title"} <= h:
        return "consolidated"
    return None


def detect_source(filepath: Path) -> str:
    name = filepath.name.lower()
    parent = filepath.parent.name.lower()
    if "web-of-science" in parent:
        return "wos"
    if "sciencedirect" in parent or "science" in name or "science" in parent:
        return "sciencedirect"
    if "ieee" in name or "ieee" in parent:
        return "ieee"
    if "wos" in name or "web.of.science" in name or "savedrecs" in name:
        return "wos"
    if "acm" in name or "acm" in parent or "minha biblioteca" in name.lower():
        return "acm"
    if "springer" in name or "springer" in parent:
        return "springer"
    if "scopus" in name or "scopus" in parent:
        return "scopus"
    return "unknown"


# ==========================================
# Leitura de CSVs com encoding robusto
# ==========================================
def read_csv_robust(path: Path):
    """Lê CSV com encoding robusto e retorna (fieldnames, rows).

    O delimitador é escolhido pelo candidato (',', ';', '\\t') que mais gera
    colunas consistentes e cujo cabeçalho corresponde a um schema conhecido.
    (Evita o erro do csv.Sniffer, que pode escolher ';' por causa de autores
    com ';' em campos Scopus / WoS.)
    """
    encodings = ["utf-8-sig", "utf-8", "latin-1", "cp1252"]
    for enc in encodings:
        try:
            raw_text = open(path, "r", encoding=enc).read()
        except UnicodeDecodeError:
            continue
        best = None
        best_score = (-1.0, -1.0)
        for delim in [",", ";", "\t"]:
            try:
                reader = csv.DictReader(io.StringIO(raw_text), delimiter=delim)
                headers = reader.fieldnames
                rows = list(reader)
            except Exception:
                continue
            if not rows or not headers:
                continue
            n_good = sum(1 for r in rows if len(r) == len(headers))
            ratio_good = n_good / len(rows)
            schema_ok = 1.0 if detect_schema(headers) else 0.0
            score = (schema_ok, ratio_good)
            if score > best_score:
                best_score = score
                best = (headers, rows)
        if best is not None:
            return best
        raise ValueError(f"Não foi possível interpretar {path.name} como CSV")
    raise ValueError(f"Não foi possível ler {path} com encodings conhecidos")


def resolve_source_label(csv_path: Path) -> str:
    """Resolve o rótulo da fonte para um CSV (consolidado ou bruto)."""
    name = csv_path.name
    parent = csv_path.parent.name

    # CSVs consolidados (1 por base) -> rótulo mapeado
    if parent == "consolidated" and name in CONSOLIDATED_SOURCE_BY_FILE:
        return CONSOLIDATED_SOURCE_BY_FILE[name]

    source_key = detect_source(csv_path)
    return SOURCE_DISPLAY_NAME.get(source_key, source_key.capitalize() or name)


def load_all_records(input_dir: Path) -> Dict[str, List[UnifiedRecord]]:
    """Carrega todos os CSVs e retorna dict por fonte."""
    all_records = {src: [] for src in PARSERS}
    csv_files = list(input_dir.rglob("*.csv"))
    if not csv_files:
        print(f"⚠️  Nenhum CSV encontrado em {input_dir}")
        return all_records

    csv_files = [c for c in csv_files if "_with_pdfs" not in c.name]

    for csv_path in csv_files:
        try:
            headers, rows = read_csv_robust(csv_path)
        except ValueError as exc:
            print(f"⚠️  {exc}")
            continue

        schema = detect_schema(headers) if headers else None
        if schema is None or schema not in PARSERS:
            print(f"⚠️  Schema não reconhecido: {csv_path.name} (pulando)")
            continue
        if schema == "consolidated" and csv_path.parent.name != "consolidated":
            print(f"⚠️  CSV unificado fora de sources/consolidated: {csv_path.name} (pulando)")
            continue

        label = resolve_source_label(csv_path)
        print(f"📖 Lendo {csv_path.name} [{schema}] como {label}...")
        print(f"   {len(rows)} linhas")

        parser = PARSERS[schema]
        parsed = 0
        for row in rows:
            record = parser(row)
            if record:
                record.add_source(label, row)
                all_records[schema].append(record)
                parsed += 1
        print(f"   ✅ {parsed} registros válidos")

    return all_records


def deduplicate_by_doi(records: List[UnifiedRecord]) -> List[UnifiedRecord]:
    """Fase 1: Agrupa por DOI normalizado exato."""
    doi_groups: Dict[str, List[UnifiedRecord]] = {}
    no_doi: List[UnifiedRecord] = []
    
    for r in records:
        if r._norm_doi:
            doi_groups.setdefault(r._norm_doi, []).append(r)
        else:
            no_doi.append(r)
    
    merged = []
    for doi, group in doi_groups.items():
        if len(group) == 1:
            merged.append(group[0])
        else:
            # Mescla todos no de maior prioridade
            group.sort(key=lambda x: min((SOURCE_PRIORITY.get(s, 99) for s in x.source_databases), default=99))
            base = group[0]
            for other in group[1:]:
                base.merge_priority(other)
            merged.append(base)
    
    merged.extend(no_doi)
    print(f"🔗 DOI exato: {len(doi_groups)} grupos únicos, {sum(len(g) for g in doi_groups.values())} entradas → {len(merged)} registros")
    return merged


def deduplicate_by_title(records: List[UnifiedRecord], threshold: int = 90) -> List[UnifiedRecord]:
    """Fase 2: Fuzzy matching por título normalizado."""
    # Separa os que já têm DOI (menos provável de duplicar sem DOI)
    with_doi = [r for r in records if r._norm_doi]
    without_doi = [r for r in records if not r._norm_doi]
    
    # Índice para busca rápida - TODOS os registros (com e sem DOI)
    all_records = with_doi + without_doi
    titles = [(r._norm_title, i) for i, r in enumerate(all_records)]
    title_strings = [t for t, _ in titles]
    
    matched = set()
    merged = []
    
    for i, (norm_title, idx) in enumerate(titles):
        if i in matched:
            continue
        
        # Busca matches fuzzy em TODOS os outros registros
        matches = process.extract(
            norm_title, title_strings,
            scorer=fuzz.ratio,
            score_cutoff=threshold,
            limit=10
        )
        
        group = [all_records[idx]]
        for match_title, score, match_idx in matches:
            if match_idx != i and match_idx not in matched:
                # Verifica se autores são compatíveis (pelo menos 1 em comum)
                authors1 = set(all_records[idx].authors.lower().split("; "))
                authors2 = set(all_records[match_idx].authors.lower().split("; "))
                # Se não há autores ou score muito alto, aceita
                if not authors1 or not authors2 or (authors1 & authors2) or score >= 95:
                    # Verifica ano (diferença <= 1)
                    year1 = all_records[idx].publication_year
                    year2 = all_records[match_idx].publication_year
                    if year1 == 0 or year2 == 0 or abs(year1 - year2) <= 1:
                        group.append(all_records[match_idx])
                        matched.add(match_idx)
        
        if len(group) > 1:
            group.sort(key=lambda x: min((SOURCE_PRIORITY.get(s, 99) for s in x.source_databases), default=99))
            base = group[0]
            for other in group[1:]:
                base.merge_priority(other)
            merged.append(base)
        else:
            merged.append(all_records[idx])
        matched.add(i)
    
    # Adiciona registros que não foram processados (sem título)
    for i, r in enumerate(all_records):
        if i not in matched and not r._norm_title:
            merged.append(r)
    
    print(f"🔍 Fuzzy title (≥{threshold}%): {len(all_records)} total → {len(merged)} grupos únicos")
    return merged


def unify_records(all_records: Dict[str, List[UnifiedRecord]]) -> List[UnifiedRecord]:
    """Pipeline completo de unificação."""
    # Achata todas as listas
    flat = []
    for source, recs in all_records.items():
        flat.extend(recs)

    print(f"\n📊 Total bruto: {len(flat)} registros")
    label_counts: Dict[str, int] = defaultdict(int)
    for r in flat:
        for label in r.source_databases:
            label_counts[label] += 1
    for label, count in sorted(label_counts.items(), key=lambda x: -x[1]):
        print(f"   {label}: {count}")

    # Fase 1: DOI exato
    step1 = deduplicate_by_doi(flat)

    # Fase 2: Fuzzy title
    step2 = deduplicate_by_title(step1, threshold=90)

    # Ordena por ano desc, título
    step2.sort(key=lambda r: (-r.publication_year, r.title.lower()))

    return step2


def write_output(records: List[UnifiedRecord], output_path: Path, log_path: Path):
    """Escreve CSV unificado e log JSON."""
    output_path.parent.mkdir(parents=True, exist_ok=True)
    
    with open(output_path, "w", encoding="utf-8-sig", newline="") as f:
        writer = csv.writer(f)
        writer.writerow(OUTPUT_HEADERS)
        for r in records:
            writer.writerow(r.to_row())
    
    # Log
    log = {
        "timestamp": datetime.now().isoformat(),
        "total_output_records": len(records),
        "output_columns": OUTPUT_HEADERS,
        "source_distribution": {},
    }
    for r in records:
        for src in r.source_databases:
            log["source_distribution"][src] = log["source_distribution"].get(src, 0) + 1
    
    with open(log_path, "w", encoding="utf-8") as f:
        json.dump(log, f, ensure_ascii=False, indent=2)
    
    print(f"\n✅ CSV unificado salvo em: {output_path}")
    print(f"📝 Log salvo em: {log_path}")
    print(f"📊 Registros finais: {len(records)}")


def main():
    parser = argparse.ArgumentParser(
        description="Unifica CSVs de bases de literatura removendo duplicatas."
    )
    parser.add_argument(
        "-i", "--input-dir", default="research/sources/consolidated",
        help="Diretório com CSVs consolidados (padrão: research/sources/consolidated)"
    )
    parser.add_argument(
        "-o", "--output", default="research/results/06_unified_literature_review.csv",
        help="Arquivo CSV de saída (padrão: research/results/06_unified_literature_review.csv)"
    )
    parser.add_argument(
        "-l", "--log", default="research/results/06_unification_log.json",
        help="Arquivo de log JSON (padrão: research/results/06_unification_log.json)"
    )
    parser.add_argument(
        "-t", "--threshold", type=int, default=90,
        help="Threshold fuzzy matching título (padrão: 90)"
    )
    
    args = parser.parse_args()
    
    input_dir = Path(args.input_dir).resolve()
    output_path = Path(args.output).resolve()
    log_path = Path(args.log).resolve()
    
    if not input_dir.exists():
        print(f"❌ Diretório não encontrado: {input_dir}")
        return 1
    
    print(f"📁 Diretório de entrada: {input_dir}")
    print(f"📄 Saída: {output_path}")
    
    all_records = load_all_records(input_dir)
    unified = unify_records(all_records)
    write_output(unified, output_path, log_path)
    
    return 0


if __name__ == "__main__":
    exit(main())