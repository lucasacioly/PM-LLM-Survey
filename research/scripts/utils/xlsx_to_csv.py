#!/usr/bin/env python3
"""Convert Excel (.xls/.xlsx) files to CSV."""

import argparse
import csv
import sys
from pathlib import Path

try:
    import openpyxl
except ImportError:
    print("openpyxl not installed. Install with: pip install openpyxl")
    sys.exit(1)

try:
    import xlrd
except ImportError:
    xlrd = None


def convert_xls_to_csv(input_path: Path, output_path: Path, sheet_name: str = None) -> None:
    """Convert .xls file to CSV using xlrd."""
    if xlrd is None:
        print("xlrd not installed. Install with: pip install xlrd==1.2.0")
        sys.exit(1)
    
    workbook = xlrd.open_workbook(str(input_path))
    sheet = workbook.sheet_by_name(sheet_name) if sheet_name else workbook.sheet_by_index(0)
    
    with open(output_path, 'w', newline='', encoding='utf-8') as f:
        writer = csv.writer(f)
        for row_idx in range(sheet.nrows):
            writer.writerow(sheet.row_values(row_idx))
    
    print(f"Converted {input_path} -> {output_path} ({sheet.nrows} rows)")


def convert_xlsx_to_csv(input_path: Path, output_path: Path, sheet_name: str = None) -> None:
    """Convert .xlsx file to CSV using openpyxl."""
    workbook = openpyxl.load_workbook(input_path, read_only=True)
    sheet = workbook[sheet_name] if sheet_name else workbook.active
    
    with open(output_path, 'w', newline='', encoding='utf-8') as f:
        writer = csv.writer(f)
        for row in sheet.iter_rows(values_only=True):
            writer.writerow(row)
    
    print(f"Converted {input_path} -> {output_path}")


def main() -> None:
    parser = argparse.ArgumentParser(description="Convert Excel files to CSV")
    parser.add_argument("input", help="Input .xls or .xlsx file")
    parser.add_argument("-o", "--output", help="Output CSV file (default: same name with .csv)")
    parser.add_argument("--sheet", help="Sheet name to convert (default: first sheet)")
    
    args = parser.parse_args()
    
    input_path = Path(args.input)
    if not input_path.exists():
        print(f"Error: {input_path} not found")
        sys.exit(1)
    
    output_path = Path(args.output) if args.output else input_path.with_suffix('.csv')
    
    if input_path.suffix.lower() == '.xls':
        convert_xls_to_csv(input_path, output_path, args.sheet)
    elif input_path.suffix.lower() == '.xlsx':
        convert_xlsx_to_csv(input_path, output_path, args.sheet)
    else:
        print(f"Error: Unsupported file type {input_path.suffix}")
        sys.exit(1)


if __name__ == "__main__":
    main()