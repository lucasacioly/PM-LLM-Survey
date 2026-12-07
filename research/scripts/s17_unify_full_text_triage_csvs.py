#!/usr/bin/env python3
# research/scripts/s17_unify_full_text_triage_csvs.py
"""Consolida e valida os CSVs de triagem de full text (etapa 17).

Entrada: research/results/fulltext-triage/c01..c08_triage_extraction.csv
Saídas:
  - 17_unified_triage_extraction.csv
  - 17_triage_validation_report.json
  - 17_triage_summary.md
  - 17_missing_pdfs_final.txt

Uso:
  python research/scripts/s17_unify_full_text_triage_csvs.py --check-only
  python research/scripts/s17_unify_full_text_triage_csvs.py
"""
from __future__ import annotations

import argparse
import collections
import csv
import json
import re
import sys
import unicodedata
from collections import defaultdict
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parents[2]
DEFAULT_INPUT_DIR = REPO_ROOT / "research/results/fulltext-triage"
DEFAULT_MASTER = REPO_ROOT / "research/results/16_clusters/16_clustered.csv"
DEFAULT_TAXONOMY = REPO_ROOT / "research/docs/new.txt"
DEFAULT_OUTPUT = DEFAULT_INPUT_DIR / "17_unified_triage_extraction.csv"
DEFAULT_REPORT = DEFAULT_INPUT_DIR / "17_triage_validation_report.json"
DEFAULT_SUMMARY = DEFAULT_INPUT_DIR / "17_triage_summary.md"
DEFAULT_MISSING = DEFAULT_INPUT_DIR / "17_missing_pdfs_final.txt"

EXPECTED_CLUSTERS = tuple(f"C{i:02d}" for i in range(1, 9))
EXPECTED_COLUMNS = [
    "Paper_ID", "Cluster", "Title", "Authors", "Year", "Venue",
    "Decision_Group", "PDF_Status", "Include_Exclude", "Exclusion_Reason",
    "PM_Task", "LLM_Role", "Artifacts", "Architecture", "Data_Domain",
    "Datasets", "Evaluation_Metrics", "Baseline_Comparison",
    "Challenges_Limitations", "Reliability_Aspects", "Notes", "Read_Order",
    "Decision_Rationale", "Tax_Task", "Tax_Role", "Tax_Grounding",
    "Tax_Deployment", "Tax_Evaluation", "Tax_Architecture", "Tax_Artifact",
    "RQ1_Evidence", "RQ3_Evidence", "RQ4_Evidence", "Evidence_Locator",
    "Figure_Refs", "Figure_Evidence_Status",
]
PROVENANCE_COLUMNS = ["Source_Triage_File", "Source_Row", "Reconciliation_Note"]
VOCAB_SECTIONS = {
    "Task": "Tax_Task", "Role": "Tax_Role", "Grounding": "Tax_Grounding",
    "Deployment": "Tax_Deployment", "Evaluation": "Tax_Evaluation",
    "Architecture": "Tax_Architecture", "Artifact": "Tax_Artifact",
}
EXPECTED_TOTALS = {
    "records": 131, "full_text_available": 98, "no_pdf": 33,
    "include": 97, "exclude": 34, "excluded_after_full_text": 1,
}


def normalize_title(value: str) -> str:
    value = unicodedata.normalize("NFKD", value or "")
    value = "".join(ch for ch in value if not unicodedata.combining(ch))
    return re.sub(r"\s+", " ", value).strip().casefold()


def read_csv(path: Path) -> tuple[list[str], list[dict[str, str]]]:
    with path.open(newline="", encoding="utf-8-sig") as fh:
        reader = csv.DictReader(fh)
        rows = list(reader)
        return list(reader.fieldnames or []), rows


def parse_taxonomy(path: Path) -> dict[str, set[str]]:
    result: dict[str, set[str]] = {}
    current: str | None = None
    for raw in path.read_text(encoding="utf-8").splitlines():
        line = raw.strip()
        if line.startswith("### "):
            current = line[4:].split(" ", 1)[0]
        elif line.startswith("* ") and current in VOCAB_SECTIONS:
            result.setdefault(VOCAB_SECTIONS[current], set()).add(line[2:].strip())
    return result


def validate(
    input_dir: Path, master_path: Path, taxonomy_path: Path, artifacts_dir: Path
) -> tuple[list[dict[str, str]], list[str], list[str], dict[str, int], dict[str, dict[str, int]]]:
    errors: list[str] = []
    warnings: list[str] = []
    unified: list[dict[str, str]] = []
    seen_ids: set[str] = set()

    master_header, master_rows = read_csv(master_path)
    if not {"Cluster ID", "Rank in Cluster", "Title"}.issubset(master_header):
        errors.append("master 16_clustered.csv sem Cluster ID/Rank in Cluster/Title")
        return unified, errors, warnings, {}, {}

    title_by_cluster: dict[str, set[str]] = defaultdict(set)
    rank_by_cluster: dict[str, dict[str, int]] = defaultdict(dict)
    title_by_rank: dict[str, dict[int, str]] = defaultdict(dict)
    for row in master_rows:
        cluster = row["Cluster ID"].strip()
        title = normalize_title(row["Title"])
        title_by_cluster[cluster].add(title)
        try:
            rank_by_cluster[cluster][title] = int(row["Rank in Cluster"])
        except ValueError:
            pass
        try:
            title_by_rank[cluster][int(row["Rank in Cluster"])] = title
        except ValueError:
            pass

    vocab = parse_taxonomy(taxonomy_path)

    used_ranks: dict[str, set[int]] = defaultdict(set)

    for cluster in EXPECTED_CLUSTERS:
        path = input_dir / f"c{cluster[1:]}_triage_extraction.csv"
        if not path.exists():
            errors.append(f"arquivo ausente: {path}")
            continue
        header, rows = read_csv(path)
        if header != EXPECTED_COLUMNS:
            errors.append(
                f"{path.name}: cabeçalho divergente "
                f"(esperado {len(EXPECTED_COLUMNS)}, encontrado {len(header)})"
            )
            continue

        for line_no, row in enumerate(rows, start=2):
            notes: list[str] = []
            paper_id = row["Paper_ID"].strip()
            if not re.fullmatch(rf"{cluster}_\d{{2}}", paper_id):
                errors.append(f"{path.name}:{line_no} Paper_ID inválido '{paper_id}'")
            if paper_id in seen_ids:
                errors.append(f"{path.name}:{line_no} Paper_ID duplicado '{paper_id}'")
            seen_ids.add(paper_id)
            if row["Cluster"].strip() != cluster:
                errors.append(f"{path.name}:{line_no} Cluster divergente")

            title = normalize_title(row["Title"])
            if cluster == "C05" and title not in title_by_cluster[cluster]:
                errors.append(f"{path.name}:{line_no} título não reconhecido no master")

            if row["PDF_Status"] not in {"FOUND", "NOT_FOUND"}:
                errors.append(f"{path.name}:{line_no} PDF_Status inválido")
            if row["Include_Exclude"] not in {"INCLUDE", "EXCLUDE"}:
                errors.append(f"{path.name}:{line_no} Include_Exclude inválido")
            if row["Include_Exclude"] == "EXCLUDE" and not row["Exclusion_Reason"].strip():
                errors.append(f"{path.name}:{line_no} EXCLUDE sem Exclusion_Reason")
            if row["PDF_Status"] == "NOT_FOUND" and (
                row["Include_Exclude"] != "EXCLUDE"
                or row["Exclusion_Reason"].strip() != "Full text unavailable"
            ):
                errors.append(f"{path.name}:{line_no} NOT_FOUND inconsistente")

            for column, allowed in vocab.items():
                used = {x.strip() for x in row[column].split(";") if x.strip()}
                unknown = used - allowed
                if unknown:
                    errors.append(
                        f"{path.name}:{line_no} {column} fora do vocabulário: "
                        + ", ".join(sorted(unknown))
                    )

            master_rank = rank_by_cluster[cluster].get(title)
            raw_rank = row["Read_Order"].strip()
            current_rank = int(raw_rank) if raw_rank.isdigit() else None

            if cluster == "C05":
                if current_rank is None and master_rank is not None:
                    row["Read_Order"] = str(master_rank)
                    notes.append("Read_Order preenchido do master (C05 legado)")
                    warnings.append(f"{paper_id}: Read_Order preenchido do master")
                elif current_rank is None:
                    errors.append(f"{path.name}:{line_no} C05 sem Read_Order e sem rank no master")
            else:
                if current_rank is None or current_rank not in title_by_rank[cluster]:
                    errors.append(
                        f"{path.name}:{line_no} Read_Order {current_rank} não existe no master"
                    )
                else:
                    used_ranks[cluster].add(current_rank)
                    master_title = title_by_rank[cluster][current_rank]
                    if title != master_title:
                        notes.append("Título corrigido no full text")
                        warnings.append(
                            f"{paper_id}: título do full text difere do master no rank {current_rank}"
                        )

            txt_path = artifacts_dir / "text" / f"{paper_id}.txt"
            fig_path = artifacts_dir / "figures" / paper_id
            if row["PDF_Status"] == "FOUND" and not txt_path.exists():
                errors.append(f"{path.name}:{line_no} texto ausente: {txt_path.name}")
            if row["PDF_Status"] == "NOT_FOUND" and txt_path.exists():
                errors.append(f"{path.name}:{line_no} texto inesperado: {txt_path.name}")
            if row["PDF_Status"] == "FOUND" and not fig_path.is_dir():
                errors.append(f"{path.name}:{line_no} diretório de figuras ausente: {paper_id}")

            output_row = dict(row)
            output_row["Source_Triage_File"] = path.name
            output_row["Source_Row"] = str(line_no)
            output_row["Reconciliation_Note"] = "; ".join(notes)
            unified.append(output_row)

        if cluster == "C05":
            found_titles = {normalize_title(r["Title"]) for r in rows}
            missing = title_by_cluster[cluster] - found_titles
            extra = found_titles - title_by_cluster[cluster]
            if missing:
                errors.append(f"{cluster}: {len(missing)} título(s) do master ausente(s) no CSV")
            if extra:
                errors.append(f"{cluster}: {len(extra)} título(s) inesperado(s) no CSV")
        else:
            expected_ranks = set(title_by_rank[cluster])
            missing_ranks = expected_ranks - used_ranks[cluster]
            duplicate_ranks = [
                rank for rank, count in
                collections.Counter(
                    int(r["Read_Order"]) for r in rows if r["Read_Order"].strip().isdigit()
                ).items()
                if count > 1
            ]
            if missing_ranks:
                errors.append(f"{cluster}: ranks ausentes no CSV: {sorted(missing_ranks)}")
            if duplicate_ranks:
                errors.append(f"{cluster}: ranks duplicados no CSV: {sorted(duplicate_ranks)}")

    counts = {
        "records": len(unified),
        "full_text_available": sum(r["PDF_Status"] == "FOUND" for r in unified),
        "no_pdf": sum(r["PDF_Status"] == "NOT_FOUND" for r in unified),
        "include": sum(r["Include_Exclude"] == "INCLUDE" for r in unified),
        "exclude": sum(r["Include_Exclude"] == "EXCLUDE" for r in unified),
        "excluded_after_full_text": sum(
            r["PDF_Status"] == "FOUND" and r["Include_Exclude"] == "EXCLUDE"
            for r in unified
        ),
    }
    for key, expected in EXPECTED_TOTALS.items():
        if counts.get(key) != expected:
            errors.append(f"total {key}={counts.get(key)}; esperado {expected}")

    per_cluster: dict[str, dict[str, int]] = {}
    for cluster in EXPECTED_CLUSTERS:
        subset = [r for r in unified if r["Cluster"] == cluster]
        per_cluster[cluster] = {
            "records": len(subset),
            "full_text_available": sum(r["PDF_Status"] == "FOUND" for r in subset),
            "no_pdf": sum(r["PDF_Status"] == "NOT_FOUND" for r in subset),
            "include": sum(r["Include_Exclude"] == "INCLUDE" for r in subset),
            "exclude": sum(r["Include_Exclude"] == "EXCLUDE" for r in subset),
        }

    unified.sort(
        key=lambda r: (
            EXPECTED_CLUSTERS.index(r["Cluster"]),
            int(r["Read_Order"] or 9999),
            r["Paper_ID"],
        )
    )
    return unified, errors, warnings, counts, per_cluster


def write_output(path: Path, unified: list[dict[str, str]]) -> None:
    columns = EXPECTED_COLUMNS + PROVENANCE_COLUMNS
    with path.open("w", newline="", encoding="utf-8-sig") as fh:
        writer = csv.DictWriter(fh, fieldnames=columns, extrasaction="ignore")
        writer.writeheader()
        writer.writerows(unified)


def write_report(
    path: Path,
    counts: dict[str, int],
    per_cluster: dict[str, dict[str, int]],
    errors: list[str],
    warnings: list[str],
) -> None:
    payload = {
        "generated_on": "2026-11-22",
        "source_files": [f"c{c[1:]}_triage_extraction.csv" for c in EXPECTED_CLUSTERS],
        "expected": EXPECTED_TOTALS,
        "totals": counts,
        "per_cluster": per_cluster,
        "errors": errors,
        "warnings": warnings,
        "balanced": not errors,
    }
    path.write_text(
        json.dumps(payload, ensure_ascii=False, indent=2) + "\n", encoding="utf-8"
    )


def write_summary(
    path: Path, counts: dict[str, int], per_cluster: dict[str, dict[str, int]]
) -> None:
    lines = [
        "# Resumo da triagem de full text — 2026-11-22",
        "",
        "Fonte de verdade: `17_unified_triage_extraction.csv`.",
        "",
        "| Cluster | Registros | Full text lido | INCLUDE | EXCLUDE |",
        "|---|---:|---:|---:|---:|",
    ]
    for cluster in EXPECTED_CLUSTERS:
        values = per_cluster[cluster]
        lines.append(
            f"| {cluster} | {values['records']} | {values['full_text_available']} | "
            f"{values['include']} | {values['exclude']} |"
        )
    lines += [
        f"| **Total** | **{counts['records']}** | **{counts['full_text_available']}** | "
        f"**{counts['include']}** | **{counts['exclude']}** |",
        "",
        "## Fluxo PRISMA da triagem de full text",
        "",
        "```text",
        f"{counts['records']} registros da etapa 16",
        f"├─ {counts['no_pdf']} sem PDF → EXCLUDE (Full text unavailable)",
        f"└─ {counts['full_text_available']} com PDF lido",
        f"   ├─ {counts['include']} INCLUDE",
        f"   └─ {counts['excluded_after_full_text']} EXCLUDE (C02_01: modelo nativo de event logs, não LLM+PM)",
        "```",
        "",
        "C05 preserva os IDs legados `C05_10`–`C05_23`; os `Read_Order` vazios "
        "dos excluídos foram preenchidos com o `Rank in Cluster` do master.",
        "",
    ]
    path.write_text("\n".join(lines), encoding="utf-8")


def write_missing(path: Path, unified: list[dict[str, str]]) -> None:
    missing = [r for r in unified if r["PDF_Status"] == "NOT_FOUND"]
    lines = [
        "# PDFs ausentes após a triagem de full text (2026-11-22)",
        "",
        f"Total: {len(missing)} registros.",
        "",
        "| ID | Cluster | Título |",
        "|---|---|---|",
    ]
    for row in missing:
        title = row["Title"].replace("|", "\\|")
        lines.append(f"| {row['Paper_ID']} | {row['Cluster']} | {title} |")
    lines.append("")
    path.write_text("\n".join(lines), encoding="utf-8")


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(
        description="Etapa 17 — unificar e validar CSVs de triagem de full text",
        formatter_class=argparse.RawDescriptionHelpFormatter,
    )
    parser.add_argument("--input-dir", type=Path, default=DEFAULT_INPUT_DIR)
    parser.add_argument("--master", type=Path, default=DEFAULT_MASTER)
    parser.add_argument("--taxonomy", type=Path, default=DEFAULT_TAXONOMY)
    parser.add_argument("--artifacts-dir", type=Path, default=DEFAULT_INPUT_DIR)
    parser.add_argument("--output", type=Path, default=DEFAULT_OUTPUT)
    parser.add_argument("--report", type=Path, default=DEFAULT_REPORT)
    parser.add_argument("--summary", type=Path, default=DEFAULT_SUMMARY)
    parser.add_argument("--missing", type=Path, default=DEFAULT_MISSING)
    parser.add_argument(
        "--check-only", action="store_true", help="valida sem escrever saídas finais"
    )
    args = parser.parse_args(argv)

    for path in (args.input_dir, args.master, args.taxonomy, args.artifacts_dir):
        if not path.exists():
            print(f"ERRO: caminho inexistente: {path}", file=sys.stderr)
            return 1

    print("=== S17 — unificação da triagem de full text ===")
    unified, errors, warnings, counts, per_cluster = validate(
        args.input_dir, args.master, args.taxonomy, args.artifacts_dir
    )
    args.report.parent.mkdir(parents=True, exist_ok=True)
    write_report(args.report, counts, per_cluster, errors, warnings)

    print(
        f"Registros: {counts.get('records')} | "
        f"Full text: {counts.get('full_text_available')} | "
        f"INCLUDE: {counts.get('include')} | EXCLUDE: {counts.get('exclude')}"
    )
    print(f"Integridade: {'OK' if not errors else 'FALHOU'} | warnings: {len(warnings)}")

    if errors:
        for error in errors:
            print(f"ERRO: {error}", file=sys.stderr)
        print(f"Relatório: {args.report}", file=sys.stderr)
        return 1
    if args.check_only:
        print("Validação concluída sem erros.")
        return 0

    write_output(args.output, unified)
    write_summary(args.summary, counts, per_cluster)
    write_missing(args.missing, unified)
    print(f"CSV: {args.output}")
    print(f"Relatório: {args.report}")
    print(f"Resumo: {args.summary}")
    print(f"PDFs ausentes: {args.missing}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
