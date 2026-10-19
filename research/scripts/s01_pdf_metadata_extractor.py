#!/usr/bin/env python3
"""
Módulo e CLI para extração de metadados de artigos em PDF com exportação no padrão IEEE Xplore.
"""

import os
import re
import csv
import json
import argparse
import urllib.request
from pathlib import Path
from datetime import datetime

# ==========================================
# Colunas Padrão do IEEE Xplore
# ==========================================
DEFAULT_IEEE_HEADERS = [
    "Document Title", "Authors", "Author Affiliations", "Publication Title",
    "Date Added To Xplore", "Publication Year", "Volume", "Issue",
    "Start Page", "End Page", "Abstract", "ISSN", "ISBNs", "DOI",
    "Funding Information", "PDF Link", "Author Keywords", "IEEE Terms",
    "Mesh_Terms", "Article Citation Count", "Patent Citation Count",
    "Reference Count", "License", "Online Date", "Issue Date",
    "Meeting Date", "Publisher", "Document Identifier"
]


def load_template_headers(template_path=None) -> list:
    """Carrega as colunas exatas de um CSV modelo ou retorna o schema padrão do IEEE."""
    if template_path and os.path.exists(template_path):
        try:
            with open(template_path, 'r', encoding='utf-8-sig') as f:
                reader = csv.reader(f)
                headers = next(reader)
                print(f"✅ Colunas carregadas do modelo IEEE ({len(headers)} colunas).")
                return headers
        except Exception as e:
            print(f"⚠️ Erro ao ler modelo {template_path}: {e}. Usando colunas padrão.")
    return DEFAULT_IEEE_HEADERS


def extract_pdf_info(pdf_path: Path):
    """Extrai texto inicial e metadados embutidos no PDF."""
    text, pdf_meta = "", {}

    # Tenta pypdf
    try:
        from pypdf import PdfReader
        reader = PdfReader(pdf_path)
        pdf_meta = reader.metadata or {}
        for i in range(min(3, len(reader.pages))):
            text += reader.pages[i].extract_text() or ""
        return text, pdf_meta
    except ImportError:
        pass

    # Fallback: PyPDF2
    try:
        from PyPDF2 import PdfReader
        reader = PdfReader(pdf_path)
        pdf_meta = reader.metadata or {}
        for i in range(min(3, len(reader.pages))):
            text += reader.pages[i].extract_text() or ""
        return text, pdf_meta
    except ImportError:
        pass

    # Fallback: PyMuPDF (fitz)
    try:
        import fitz
        doc = fitz.open(pdf_path)
        pdf_meta = doc.metadata or {}
        for i in range(min(3, len(doc))):
            text += doc[i].get_text() or ""
        return text, pdf_meta
    except ImportError:
        pass

    print(f"⚠️ Nenhuma biblioteca de PDF encontrada. Instale com: pip install pypdf")
    return text, pdf_meta


def extract_doi(text: str, pdf_meta: dict) -> str:
    """Localiza a string de DOI no texto ou nos metadados do PDF."""
    for k in ['/doi', '/DOI', 'doi', 'DOI']:
        if k in pdf_meta and pdf_meta[k]:
            match = re.search(r'10\.\d{4,9}/[-._;()/:A-Za-z0-9]+', str(pdf_meta[k]))
            if match:
                return match.group(0).rstrip('.,;) ]}')

    match = re.search(r'10\.\d{4,9}/[-._;()/:A-Za-z0-9]+', text)
    if match:
        return match.group(0).rstrip('.,;) ]}')
    return ""


def fetch_crossref_metadata(doi: str) -> dict:
    """Consulta os metadados oficiais via API REST da Crossref."""
    if not doi:
        return {}
    url = f"https://api.crossref.org/works/{doi}"
    headers = {"User-Agent": "AcademicMetadataExtractor/1.0 (mailto:researcher@example.com)"}
    req = urllib.request.Request(url, headers=headers)
    try:
        with urllib.request.urlopen(req, timeout=10) as resp:
            if resp.status == 200:
                data = json.loads(resp.read().decode('utf-8'))
                return data.get('message', {})
    except Exception as e:
        print(f"  └─ API Crossref: Falha ao consultar DOI {doi} ({e})")
    return {}


def format_row(msg: dict, pdf_filename: str, pdf_text: str, pdf_meta: dict, doi: str) -> dict:
    """Mapeia os metadados no dicionário correspondente ao modelo IEEE."""
    title = msg.get('title', [''])[0] if msg.get('title') else ""
    if not title:
        title = str(pdf_meta.get('/Title', '')).strip() or pdf_filename.replace('.pdf', '')

    authors_list = msg.get('author', [])
    authors_formatted = []
    affiliations_set = []
    
    for a in authors_list:
        name = f"{a.get('given', '')} {a.get('family', '')}".strip()
        if name:
            authors_formatted.append(name)
        for aff in a.get('affiliation', []):
            aff_name = aff.get('name', '')
            if aff_name and aff_name not in affiliations_set:
                affiliations_set.append(aff_name)
                
    pub_title = msg.get('container-title', [''])[0] if msg.get('container-title') else ""

    pub_year = ""
    date_parts = (
        msg.get('published-print', {}).get('date-parts') or 
        msg.get('published-online', {}).get('date-parts') or 
        msg.get('created', {}).get('date-parts') or []
    )
    if date_parts and date_parts[0] and date_parts[0][0]:
        pub_year = str(date_parts[0][0])
    if not pub_year:
        year_match = re.search(r'\b(20\d{2})\b', pdf_text)
        if year_match:
            pub_year = year_match.group(1)

    page = msg.get('page', '')
    start_page, end_page = "", ""
    if page:
        if '-' in page:
            parts = page.split('-', 1)
            start_page, end_page = parts[0].strip(), parts[1].strip()
        else:
            start_page = page

    abstract = msg.get('abstract', '')
    if abstract:
        abstract = re.sub(r'<[^>]+>', '', abstract).strip()
    else:
        abs_match = re.search(r'Abstract[:\s\n]+(.*?)(?=\n\s*\n|Keywords|1\.\s|Introduction)', pdf_text, re.DOTALL | re.IGNORECASE)
        if abs_match:
            abstract = abs_match.group(1).replace('\n', ' ').strip()

    issns = msg.get('ISSN', [])
    issn_str = ", ".join(issns) if isinstance(issns, list) else str(issns)

    licenses = msg.get('license', [])
    license_str = licenses[0].get('URL', '') if licenses else ""
    ref_count = msg.get('reference-count', '')
    citation_count = msg.get('is-referenced-by-count', '')

    return {
        "Document Title": title,
        "Authors": "; ".join(authors_formatted),
        "Author Affiliations": "; ".join(affiliations_set),
        "Publication Title": pub_title,
        "Date Added To Xplore": datetime.now().strftime("%Y-%m-%d"),
        "Publication Year": pub_year,
        "Volume": msg.get('volume', ''),
        "Issue": msg.get('issue', ''),
        "Start Page": start_page,
        "End Page": end_page,
        "Abstract": abstract,
        "ISSN": issn_str,
        "ISBNs": "",
        "DOI": doi,
        "Funding Information": "",
        "PDF Link": f"https://doi.org/{doi}" if doi else pdf_filename,
        "Author Keywords": "",
        "IEEE Terms": "",
        "Mesh_Terms": "",
        "Article Citation Count": str(citation_count) if citation_count is not None else "",
        "Patent Citation Count": "",
        "Reference Count": str(ref_count) if ref_count is not None else "",
        "License": license_str,
        "Online Date": "",
        "Issue Date": "",
        "Meeting Date": "",
        "Publisher": msg.get('publisher', ''),
        "Document Identifier": doi or pdf_filename
    }


def extract_metadata_from_dir(input_dir: str, output_dir: str, output_filename: str = "extracted_metadata.csv", template_csv: str = None) -> Path:
    """
    Função principal exportável para processar diretórios de PDFs.
    """
    in_path = Path(input_dir).resolve()
    out_dir_path = Path(output_dir).resolve()
    out_csv_path = out_dir_path / output_filename

    headers = load_template_headers(template_csv)
    out_dir_path.mkdir(parents=True, exist_ok=True)

    pdf_files = list(in_path.glob("*.pdf"))
    if not pdf_files:
        print(f"❌ Nenhum arquivo .pdf encontrado em: {in_path}")
        return out_csv_path

    print(f"🚀 Processando {len(pdf_files)} PDFs de: {in_path}")

    extracted_rows = []
    for idx, pdf_path in enumerate(pdf_files, start=1):
        filename = pdf_path.name
        print(f"[{idx}/{len(pdf_files)}] {filename}")

        pdf_text, pdf_meta = extract_pdf_info(pdf_path)
        doi = extract_doi(pdf_text, pdf_meta)

        msg = fetch_crossref_metadata(doi) if doi else {}
        if doi:
            print(f"  └─ DOI: {doi}")
        else:
            print("  └─ ⚠️ DOI não encontrado. Usando extração local.")

        row_dict = format_row(msg, filename, pdf_text, pdf_meta, doi)
        extracted_rows.append(row_dict)

    with open(out_csv_path, 'w', encoding='utf-8-sig', newline='') as f:
        writer = csv.DictWriter(f, fieldnames=headers, extrasaction='ignore')
        writer.writeheader()
        writer.writerows(extracted_rows)

    print(f"\n🎉 Concluído! CSV salvo em: {out_csv_path}\n")
    return out_csv_path


# ==========================================
# Interface de Linha de Comando (CLI)
# ==========================================
def main():
    parser = argparse.ArgumentParser(
        description="Extrai metadados de PDFs em um diretório e gera um CSV formatado no padrão IEEE Xplore."
    )
    parser.add_argument(
        "-i", "--input", required=True,
        help="Caminho do diretório de origem contendo os arquivos PDF."
    )
    parser.add_argument(
        "-o", "--output", required=True,
        help="Caminho do diretório de destino onde o arquivo CSV será salvo."
    )
    parser.add_argument(
        "-f", "--filename", default="extracted_metadata.csv",
        help="Nome do arquivo CSV de saída (Padrão: extracted_metadata.csv)."
    )
    parser.add_argument(
        "-t", "--template", default=None,
        help="Caminho opcional para um arquivo CSV do IEEE Xplore para usar como modelo de colunas."
    )

    args = parser.parse_args()

    extract_metadata_from_dir(
        input_dir=args.input,
        output_dir=args.output,
        output_filename=args.filename,
        template_csv=args.template
    )

if __name__ == "__main__":
    main()