#!/usr/bin/env python3
# research/scripts/utils/csv_list_columns.py
"""
csv_list_columns.py
-------------------
Exibe os nomes das colunas (cabeçalho) de um arquivo CSV.

Uso:
    python csv_list_columns.py <caminho_para_o_csv> [--delimiter DELIM]

Exemplo:
    python csv_list_columns.py research/results/12_unified_categories.csv
    python csv_list_columns.py dados.csv --delimiter ';'
"""

import csv
import sys
from pathlib import Path
import argparse

def list_columns(csv_path: Path, delimiter: str = ',') -> None:
    """
    Lê a primeira linha do CSV e imprime cada coluna com seu índice.
    """
    if not csv_path.is_file():
        sys.exit(f"❌ Arquivo não encontrado: {csv_path}")

    try:
        with csv_path.open(newline='', encoding='utf-8') as f:
            # csv.Sniffer tenta detectar o dialecto caso o delimitador não seja informado
            sample = f.read(1024)
            f.seek(0)
            sniffer = csv.Sniffer()
            if not delimiter:  # deixamos o sniffer decidir se o usuário não passou nada
                dialect = sniffer.sniff(sample)
                reader = csv.reader(f, dialect)
            else:
                reader = csv.reader(f, delimiter=delimiter)

            header = next(reader, None)
            if header is None:
                sys.exit("⚠️  O arquivo CSV está vazio ou não possui cabeçalho.")
    except UnicodeDecodeError:
        # Tenta novamente com latin‑1 caso o arquivo não seja UTF‑8
        with csv_path.open(newline='', encoding='latin-1') as f:
            reader = csv.reader(f, delimiter=delimiter)
            header = next(reader, None)
            if header is None:
                sys.exit("⚠️  O arquivo CSV está vazio ou não possui cabeçalho.")
    except csv.Error as e:
        sys.exit(f"❌ Erro ao ler o CSV: {e}")

    print(f"\n📋 Colunas do arquivo '{csv_path.name}':\n")
    for idx, col_name in enumerate(header):
        # Remove possíveis espaços em branco nas extremidades para exibição limpa
        clean_name = col_name.strip()
        print(f"  [{idx:>3}] {clean_name}")

if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Lista as colunas (cabeçalho) de um arquivo CSV.")
    parser.add_argument("csv_file", type=Path, help="Caminho para o arquivo CSV")
    parser.add_argument(
        "-d", "--delimiter",
        type=str,
        default=",",
        help="Delimitador usado no CSV (padrão: vírgula). Use '\\t' para TSV, etc."
    )
    args = parser.parse_args()

    # Permite que o usuário passe '\\t' como string e o converta para o caractere de tabulação
    delim = args.delimiter
    if delim == r'\t':
        delim = '\t'

    list_columns(args.csv_file, delimiter=delim)