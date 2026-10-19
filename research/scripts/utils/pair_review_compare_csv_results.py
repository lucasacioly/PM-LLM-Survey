# research/scripts/utils/pair_review_compare_csv_results.py
"""Ferramenta avulsa (NÃO faz parte do pipeline).

Compara dois CSVs como conjuntos de registros, casando por DOI exato e, na
falta dele, por título normalizado. Foi usada na auditoria manual do corpus
antes da triagem e não é executada por nenhuma etapa.

ATENÇÃO: os caminhos abaixo são os do momento em que a ferramenta foi usada e
NÃO são padrão da cadeia atual — `research/results/relevance_categories/` não
existe mais (substituído por `13_screening/`). Para usar de novo, ajuste os
dois caminhos ou passe os CSVs como argumentos.
"""
import csv
import sys
import re
import unicodedata
from pathlib import Path
from collections import defaultdict

# ------------------------------------------------------------
# Normalização / Limpeza Profunda
# ------------------------------------------------------------
def clean_doi(doi: str) -> str:
    """Limpa e padroniza o DOI removendo URLs, prefixos e barras finais."""
    if not doi:
        return ""
    doi = doi.lower().strip()
    # Remove prefixos comuns de URL ou protocolo
    doi = re.sub(r'^(https?://(dx\.)?doi\.org/|doi:)', '', doi)
    return doi.strip('/')

def clean_title(text: str) -> str:
    """Normaliza título: remove acentos, pontuação/símbolos e espaços extras."""
    if not text:
        return ""
    # Remove acentuções (NFD)
    text = unicodedata.normalize('NFD', text)
    text = "".join(c for c in text if unicodedata.category(c) != 'Mn')
    # Mantém apenas letras, números e espaços (remove hífens, aspas, pontuação)
    text = re.sub(r'[^a-z0-9\s]', ' ', text.lower())
    return " ".join(text.split())

def find_column(header: list[str], candidates: list[str]) -> str:
    """Encontra o nome real da coluna ignorando maiúsculas/minúsculas."""
    if not header:
        raise ValueError("CSV vazio ou sem cabeçalho.")
    header_lower = {col.lower(): col for col in header}
    for cand in candidates:
        if cand.lower() in header_lower:
            return header_lower[cand.lower()]
    raise ValueError(f"Nenhuma das colunas {candidates} foi encontrada no CSV.")

def read_csv(filepath: Path) -> list[dict]:
    """Lê CSV e devolve dicionários com DOI e Título padronizados + originais."""
    with open(filepath, newline="", encoding="utf-8-sig") as f:
        reader = csv.DictReader(f)
        if not reader.fieldnames:
            return []
        
        # Procura colunas de DOI e Título (dando preferência a Title em vez de Publication Title)
        doi_col = find_column(reader.fieldnames, ["doi", "DOI"])
        title_col = find_column(reader.fieldnames, ["title", "Title", "Document Title", "Article Title", "Publication Title"])
        
        rows = []
        for r in reader:
            raw_doi = r.get(doi_col) or ""
            raw_title = r.get(title_col) or ""
            rows.append({
                "doi_clean": clean_doi(raw_doi),
                "title_clean": clean_title(raw_title),
                "doi_raw": raw_doi.strip(),
                "title_raw": raw_title.strip(),
                "original_row": r
            })
        return rows

# ------------------------------------------------------------
# Lógica de Comparação em Duas Etapas (DOI ou Título)
# ------------------------------------------------------------
def compare_sets(file_a: Path, file_b: Path):
    rows_a = read_csv(file_a)
    rows_b = read_csv(file_b)

    # Cria mapas de busca para o Arquivo B
    doi_map_b = {}
    title_map_b = {}
    
    for idx_b, r_b in enumerate(rows_b):
        if r_b["doi_clean"]:
            doi_map_b[r_b["doi_clean"]] = idx_b
        if r_b["title_clean"]:
            title_map_b[r_b["title_clean"]] = idx_b

    matched_b_indices = set()
    intersect_pairs = []
    only_a = []

    for r_a in rows_a:
        doi_a = r_a["doi_clean"]
        title_a = r_a["title_clean"]
        
        match_idx_b = None
        
        # 1. Tenta casar por DOI
        if doi_a and doi_a in doi_map_b:
            match_idx_b = doi_map_b[doi_a]
        # 2. Se não encontrou por DOI, tenta casar pelo Título limpo
        elif title_a and title_a in title_map_b:
            match_idx_b = title_map_b[title_a]
            
        if match_idx_b is not None:
            matched_b_indices.add(match_idx_b)
            intersect_pairs.append((r_a, rows_b[match_idx_b]))
        else:
            only_a.append(r_a)

    # O que sobrou em B sem par em A
    only_b = [r_b for idx_b, r_b in enumerate(rows_b) if idx_b not in matched_b_indices]

    # Check de Inconsistências (mesmo título limpo, mas DOIs limpos diferentes)
    inconsistencies = []
    for r_a, r_b in intersect_pairs:
        if r_a["doi_clean"] and r_b["doi_clean"] and r_a["doi_clean"] != r_b["doi_clean"]:
            inconsistencies.append((r_a, r_b))

    # ------------------------------------------------------------
    # Relatório
    # ------------------------------------------------------------
    print(f"\n=== Comparação entre {file_a.name} e {file_b.name} ===\n")
    print(f"Total de registros em {file_a.name}: {len(rows_a)}")
    print(f"Total de registros em {file_b.name}: {len(rows_b)}\n")
    print(f"Interseção (Artigos encontrados em ambos): {len(intersect_pairs)}")
    print(f"Somente em {file_a.name}: {len(only_a)}")
    print(f"Somente em {file_b.name}: {len(only_b)}\n")

    if intersect_pairs:
        print(">>> Exemplo de artigos em comum (primeiros 3):")
        for i, (a, b) in enumerate(intersect_pairs[:3], 1):
            print(f"  {i}. {a['title_raw'][:70]}... (DOI: {a['doi_raw'] or 'N/A'})")
        print()
        
    if only_a:
        print(f"⚠️  Exemplo de artigos SOMENTE em {file_a.name} (primeiros 5):")
        for i, a in enumerate(only_a[:5], 1):
            print(f"  {i}. Título: {a['title_raw']}")
            print(f"     DOI:    {a['doi_raw'] or 'N/A'}")
        print()

    if only_b:
        print(f"⚠️  Exemplo de artigos SOMENTE em {file_b.name} (primeiros 5):")
        for i, b in enumerate(only_b[:5], 1):
            print(f"  {i}. Título: {b['title_raw']}")
            print(f"     DOI:    {b['doi_raw'] or 'N/A'}")
        print()


    if inconsistencies:
        print("⚠️  Divergências de DOI detectadas para o mesmo título:")
        for i, (a, b) in enumerate(inconsistencies[:5], 1):
            print(f"  - Par {i}: {a['title_raw']}")
            print(f"      {file_a.name}: {a['doi_raw']}")
            print(f"      {file_b.name}: {b['doi_raw']}")
        print()
    else:
        print("✅ Nenhuma inconsistência de DOI detectada nos pares pareados.\n")

# ------------------------------------------------------------
# Execução
# ------------------------------------------------------------
if __name__ == "__main__":
    # Caminhos da última auditoria manual (obsoletos: ver nota no topo).
    csv_a = Path("research/results/13_screening/annotated_master.csv")
    csv_b = Path("Mestrado _ Pesquisa - Final.csv")

    if not csv_a.is_file() or not csv_b.is_file():
        sys.exit("❌ Um ou ambos os arquivos CSV não foram encontrados. Verifique os caminhos.")

    compare_sets(csv_a, csv_b)