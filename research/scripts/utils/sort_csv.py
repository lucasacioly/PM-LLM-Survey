# research/scripts/utils/sort_csv.py
import sys
from pathlib import Path
import pandas as pd

def sort_csv(input_path: Path, col_name: str, output_path: Path):
    if not input_path.is_file():
        sys.exit(f"❌ Arquivo não encontrado: {input_path}")

    # 1. Lê o CSV tratando BOM e mantendo tudo como texto puro
    df = pd.read_csv(
        input_path, 
        encoding="utf-8-sig", 
        dtype=str, 
        keep_default_na=False
    )

    # 2. Encontra a coluna ignorando maiúsculas/minúsculas
    target_col = next((col for col in df.columns if col.lower() == col_name.strip().lower()), None)

    if not target_col:
        sys.exit(f"❌ Coluna '{col_name}' não encontrada. Colunas: {list(df.columns)}")

    # 3. Ordena sem diferenciar maiúsculas/minúsculas
    df_sorted = df.sort_values(
        by=target_col, 
        key=lambda col: col.str.lower()
    )

    # 4. Salva o resultado
    df_sorted.to_csv(output_path, index=False, encoding="utf-8")
    print(f"✅ Ordenado via Pandas pela coluna '{target_col}'!")

if __name__ == "__main__":
    if len(sys.argv) < 3:
        print("Uso: python order_csv_pandas.py <entrada> <coluna> [saida]")
        sys.exit(1)

    in_file = Path(sys.argv[1])
    column = sys.argv[2]
    out_file = Path(sys.argv[3]) if len(sys.argv) > 3 else in_file

    sort_csv(in_file, column, out_file)