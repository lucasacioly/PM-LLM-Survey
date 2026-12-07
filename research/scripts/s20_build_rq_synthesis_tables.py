import argparse
import csv
import json
import re
import sys
from collections import Counter, defaultdict
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
DEFAULT_INPUT = ROOT / "research/results/fulltext-triage/17_unified_triage_extraction.csv"
DEFAULT_TAXONOMY = ROOT / "research/docs/new.txt"
DEFAULT_REPORT = ROOT / "research/results/fulltext-triage/17_triage_validation_report.json"
NOTES_DIR = ROOT / "research/results/fulltext-triage"
OUT_DIR = ROOT / "research/results/20_synthesis"

VOCAB_SECTIONS = {
    "Task": "Tax_Task",
    "Role": "Tax_Role",
    "Grounding": "Tax_Grounding",
    "Deployment": "Tax_Deployment",
    "Evaluation": "Tax_Evaluation",
    "Architecture": "Tax_Architecture",
    "Artifact": "Tax_Artifact",
}
VOCAB_COLUMNS = list(VOCAB_SECTIONS.values())
COLUMN_TO_DIMENSION = {column: dimension for dimension, column in VOCAB_SECTIONS.items()}

NEW_VALUE_COUNTS = {
    "Tax_Task": {
        "Declarative Specification Translation": 2,
        "Fairness/Bias Assessment": 1,
    },
    "Tax_Role": {
        "Predictor/Forecaster": 4,
        "Formalizer/Planner": 5,
    },
    "Tax_Grounding": {
        "Ontology/Schema-grounded": 6,
        "Rule/SOP-grounded": 7,
    },
    "Tax_Deployment": {
        "Privacy/Data-sovereign": 2,
        "Cost/Latency-constrained": 2,
    },
    "Tax_Evaluation": {
        "Uncertainty/Confidence": 3,
        "Secondary Study/Position Paper": 6,
    },
    "Tax_Architecture": {
        "NL→Declarative Specification": 6,
        "Symbolic/Compound Orchestration": 9,
    },
    "Tax_Artifact": {
        "Multimodal Artifacts": 7,
        "Normative Rules/Declarative Constraints": 8,
    },
}

EXPECTED_TOTALS = {
    "records": 131,
    "full_text_available": 98,
    "no_pdf": 33,
    "include": 97,
    "exclude": 34,
    "excluded_after_full_text": 1,
}
EXPECTED_CLUSTER_INCLUDE = {
    "C01": 22,
    "C02": 19,
    "C03": 14,
    "C04": 13,
    "C05": 10,
    "C06": 9,
    "C07": 6,
    "C08": 4,
}
EXPECTED_NOTES_GAPS = 77
EXPECTED_NOTES_RESOLVED = 104

REQUIRED_COLUMNS = [
    "Paper_ID",
    "Cluster",
    "Title",
    "Year",
    "Venue",
    "PDF_Status",
    "Include_Exclude",
    "PM_Task",
    "Data_Domain",
    "Datasets",
    "Evaluation_Metrics",
    "Baseline_Comparison",
    "Challenges_Limitations",
    "Reliability_Aspects",
    "Notes",
    "Read_Order",
    "Decision_Rationale",
    *VOCAB_COLUMNS,
    "RQ1_Evidence",
    "RQ3_Evidence",
    "RQ4_Evidence",
    "Evidence_Locator",
    "Figure_Refs",
    "Figure_Evidence_Status",
]
RQ_EVIDENCE_COLUMNS = ["RQ1_Evidence", "RQ3_Evidence", "RQ4_Evidence"]

RQ1_FIELDS = [
    "Paper_ID",
    "Year",
    "Cluster",
    "Venue",
    "Title",
    "PM_Task",
    "Data_Domain",
    "Datasets",
    "RQ1_Evidence",
    "Evidence_Locator",
]
RQ2_MATRIX_FIELDS = [
    "Paper_ID",
    "Cluster",
    *VOCAB_COLUMNS,
    "New_Value_Count",
    "Gap_Markers_Paper_Section",
    "Resolved_Markers_Paper_Section",
]
RQ2_COUNT_FIELDS = [
    "Dimension",
    "Column",
    "Value",
    "n_papers",
    "Paper_IDs",
    "Is_New",
    "Share_of_Include",
]
RQ3_FIELDS = [
    "Paper_ID",
    "Cluster",
    "Datasets",
    "Evaluation_Metrics",
    "Baseline_Comparison",
    "Tax_Evaluation",
    "RQ3_Evidence",
    "Evidence_Locator",
    "Figure_Refs",
    "Figure_Evidence_Status",
]
RQ3_COUNT_FIELDS = ["Value", "n_papers", "Paper_IDs", "Is_New", "Share_of_Include"]
RQ4_FIELDS = [
    "Paper_ID",
    "Cluster",
    "Challenges_Limitations",
    "RQ4_Evidence",
    "Reliability_Aspects",
    "Evidence_Locator",
]
RQ1_COUNT_FIELDS = ["Group", "Value", "n_papers", "Paper_IDs"]


def read_csv(path):
    with path.open(newline="", encoding="utf-8-sig") as fh:
        reader = csv.DictReader(fh)
        return list(reader.fieldnames or []), list(reader)


def read_json(path):
    with path.open(encoding="utf-8") as fh:
        return json.load(fh)


def clean(value):
    return str(value or "").replace("\r", " ").replace("\n", " ").strip()


def split_tokens(value):
    result = []
    seen = set()
    for token in clean(value).split(";"):
        token = token.strip()
        if token and token not in seen:
            result.append(token)
            seen.add(token)
    return result


def sort_key(row):
    raw_order = clean(row.get("Read_Order"))
    try:
        order = int(raw_order)
    except ValueError:
        order = 9999
    return (clean(row.get("Cluster")), order, clean(row.get("Paper_ID")))


def parse_taxonomy(path):
    result = {}
    current = None
    for raw in path.read_text(encoding="utf-8").splitlines():
        line = raw.strip()
        if line.startswith("### "):
            current = line[4:].split(" ", 1)[0]
        elif line.startswith("* ") and current in VOCAB_SECTIONS:
            result.setdefault(VOCAB_SECTIONS[current], set()).add(line[2:].strip())
    for column in VOCAB_COLUMNS:
        result.setdefault(column, set())
    return result


def parse_note_markers(notes_dir):
    total_gaps = 0
    total_resolved = 0
    per_paper = {}
    file_counts = {}
    for path in sorted(notes_dir.glob("c0*_triage_notes.md")):
        current = None
        file_gaps = 0
        file_resolved = 0
        for raw in path.read_text(encoding="utf-8").splitlines():
            heading = re.match(r"^### (C\d{2}_\d{2})\b", raw)
            if heading:
                current = heading.group(1)
                per_paper.setdefault(current, {"gap": 0, "resolved": 0})
                continue
            if raw.startswith("## "):
                current = None
                continue
            gaps = raw.count("TAXONOMY GAP:")
            resolved = raw.count("TAXONOMY RESOLVED:")
            file_gaps += gaps
            file_resolved += resolved
            if current:
                per_paper[current]["gap"] += gaps
                per_paper[current]["resolved"] += resolved
        total_gaps += file_gaps
        total_resolved += file_resolved
        file_counts[path.name] = {"gaps": file_gaps, "resolved": file_resolved}
    return {
        "gaps_total": total_gaps,
        "resolved_total": total_resolved,
        "per_paper": per_paper,
        "per_file": file_counts,
    }


def validate(input_path, taxonomy_path, report_path, notes_dir):
    errors = []
    warnings = []
    checks = {}
    header, rows = read_csv(input_path)
    missing = [column for column in REQUIRED_COLUMNS if column not in header]
    if missing:
        errors.append("colunas ausentes: " + ", ".join(missing))
        return {"errors": errors, "warnings": warnings, "checks": {}}

    include_rows = [
        row for row in rows if clean(row.get("Include_Exclude")).upper() == "INCLUDE"
    ]
    exclude_rows = [
        row for row in rows if clean(row.get("Include_Exclude")).upper() == "EXCLUDE"
    ]
    counts = {
        "records": len(rows),
        "full_text_available": sum(
            1 for row in rows if clean(row.get("PDF_Status")) == "FOUND"
        ),
        "no_pdf": sum(1 for row in rows if clean(row.get("PDF_Status")) == "NOT_FOUND"),
        "include": len(include_rows),
        "exclude": len(exclude_rows),
        "excluded_after_full_text": sum(
            1
            for row in exclude_rows
            if clean(row.get("PDF_Status")) == "FOUND"
        ),
    }
    for key, expected in EXPECTED_TOTALS.items():
        if counts[key] != expected:
            errors.append(
                f"total {key}: esperado {expected}, encontrado {counts[key]}"
            )
    checks["totals"] = counts == EXPECTED_TOTALS

    report = read_json(report_path)
    checks["source_report"] = report.get("totals") == EXPECTED_TOTALS
    if not checks["source_report"]:
        errors.append("17_triage_validation_report.json diverge dos totais esperados")

    cluster_counts = Counter(clean(row.get("Cluster")) for row in include_rows)
    checks["cluster_counts"] = dict(cluster_counts) == EXPECTED_CLUSTER_INCLUDE
    if not checks["cluster_counts"]:
        errors.append(
            "contagens por cluster divergem: " + json.dumps(dict(cluster_counts), sort_keys=True)
        )

    vocab = parse_taxonomy(taxonomy_path)
    token_counts = {column: Counter() for column in VOCAB_COLUMNS}
    vocab_errors = []
    for row in include_rows:
        paper_id = clean(row.get("Paper_ID"))
        for column in VOCAB_COLUMNS:
            for token in split_tokens(row.get(column)):
                if token not in vocab[column]:
                    vocab_errors.append(f"{paper_id} {column}: {token}")
                token_counts[column][token] += 1
    checks["vocab"] = not vocab_errors
    if vocab_errors:
        errors.extend("fora do vocabulário: " + item for item in vocab_errors[:20])

    new_value_actual = {}
    new_value_ok = True
    for column, expected_values in NEW_VALUE_COUNTS.items():
        for value, expected_count in expected_values.items():
            actual = token_counts[column][value]
            new_value_actual[f"{column}|{value}"] = actual
            if actual != expected_count:
                new_value_ok = False
                errors.append(
                    f"novo valor {column}={value}: esperado {expected_count}, encontrado {actual}"
                )
    checks["new_value_counts"] = new_value_ok

    notes = parse_note_markers(notes_dir)
    checks["notes_markers"] = (
        notes["gaps_total"] == EXPECTED_NOTES_GAPS
        and notes["resolved_total"] == EXPECTED_NOTES_RESOLVED
    )
    if not checks["notes_markers"]:
        errors.append(
            "marcadores das notas divergem: "
            f"gaps={notes['gaps_total']} resolved={notes['resolved_total']}"
        )
    warnings.append(
        "os marcadores das notas são contados no arquivo inteiro; as seções RQ2 repetem "
        "parte dos marcadores já registrados nas seções por artigo"
    )
    warnings.append(
        "a coluna Notes do CSV unificado preserva 112 marcadores congelados e não é usada "
        "como estado atual da taxonomia"
    )
    warnings.append("new.txt:114 registra 99 estudos incluídos; o valor auditado é 97")

    by_id = {clean(row.get("Paper_ID")): row for row in rows}
    c02_11 = by_id.get("C02_11")
    if not c02_11 or clean(c02_11.get("Include_Exclude")).upper() != "INCLUDE":
        errors.append("C02_11 não está INCLUDE no CSV unificado")
    else:
        warnings.append(
            "C02_11 segue INCLUDE com gap pendente; nenhum dos 14 novos valores foi aplicado"
        )
    c02_01 = by_id.get("C02_01")
    if not c02_01 or clean(c02_01.get("PDF_Status")) != "FOUND" or clean(
        c02_01.get("Include_Exclude")
    ).upper() != "EXCLUDE":
        errors.append("C02_01 não está FOUND/EXCLUDE como esperado")
    else:
        warnings.append(
            "C02_01 é o único FOUND/EXCLUDE e fica fora de todas as tabelas RQ1–RQ4"
        )

    excluded_with_evidence = []
    for row in exclude_rows:
        if any(clean(row.get(column)) for column in RQ_EVIDENCE_COLUMNS):
            excluded_with_evidence.append(clean(row.get("Paper_ID")))
    checks["exclude_evidence_empty"] = not excluded_with_evidence
    if excluded_with_evidence:
        errors.append(
            "REGISTROS EXCLUDE com evidência RQ: " + ", ".join(excluded_with_evidence)
        )

    checks["all"] = all(value for key, value in checks.items() if key != "all")
    return {
        "errors": errors,
        "warnings": warnings,
        "checks": checks,
        "counts": counts,
        "cluster_counts": dict(cluster_counts),
        "vocab": {column: sorted(values) for column, values in vocab.items()},
        "token_counts": {
            column: dict(sorted(counter.items())) for column, counter in token_counts.items()
        },
        "new_value_actual": new_value_actual,
        "notes": notes,
        "header": header,
        "rows": rows,
        "include_rows": sorted(include_rows, key=sort_key),
        "exclude_rows": sorted(exclude_rows, key=sort_key),
    }


def field_fill(rows, fields):
    total = len(rows)
    return {
        field: {
            "filled": sum(1 for row in rows if clean(row.get(field))),
            "total": total,
        }
        for field in fields
    }


def build_rq1_evidence(context):
    result = []
    for row in context["include_rows"]:
        result.append({field: clean(row.get(field)) for field in RQ1_FIELDS})
    return result


def build_rq1_counts(context):
    grouped = defaultdict(lambda: defaultdict(list))
    for row in context["include_rows"]:
        paper_id = clean(row.get("Paper_ID"))
        grouped["Year"][clean(row.get("Year"))].append(paper_id)
        grouped["Cluster"][clean(row.get("Cluster"))].append(paper_id)
        for task in split_tokens(row.get("PM_Task")):
            grouped["PM_Task"][task].append(paper_id)
    result = []
    for group in ["Year", "Cluster", "PM_Task"]:
        values = grouped[group]
        for value in sorted(values, key=lambda item: (-len(values[item]), item)):
            paper_ids = sorted(set(values[value]))
            result.append(
                {
                    "Group": group,
                    "Value": value,
                    "n_papers": len(paper_ids),
                    "Paper_IDs": "; ".join(paper_ids),
                }
            )
    return result


def build_rq2_matrix(context):
    result = []
    per_paper = context["notes"]["per_paper"]
    for row in context["include_rows"]:
        paper_id = clean(row.get("Paper_ID"))
        markers = per_paper.get(paper_id, {"gap": 0, "resolved": 0})
        new_count = 0
        for column, values in NEW_VALUE_COUNTS.items():
            new_count += sum(1 for token in split_tokens(row.get(column)) if token in values)
        item = {field: clean(row.get(field)) for field in VOCAB_COLUMNS}
        item.update(
            {
                "Paper_ID": paper_id,
                "Cluster": clean(row.get("Cluster")),
                "New_Value_Count": new_count,
                "Gap_Markers_Paper_Section": markers["gap"],
                "Resolved_Markers_Paper_Section": markers["resolved"],
            }
        )
        result.append({field: item.get(field, "") for field in RQ2_MATRIX_FIELDS})
    return result


def build_rq2_counts(context):
    result = []
    paper_tokens = {
        clean(row.get("Paper_ID")): {
            column: split_tokens(row.get(column)) for column in VOCAB_COLUMNS
        }
        for row in context["include_rows"]
    }
    for column in VOCAB_COLUMNS:
        values = sorted(
            set(context["vocab"][column]) | set(context["token_counts"][column]),
            key=lambda value: (-context["token_counts"][column][value], value),
        )
        for value in values:
            paper_ids = sorted(
                paper_id
                for paper_id, tokens in paper_tokens.items()
                if value in tokens[column]
            )
            is_new = value in NEW_VALUE_COUNTS.get(column, {})
            result.append(
                {
                    "Dimension": COLUMN_TO_DIMENSION[column],
                    "Column": column,
                    "Value": value,
                    "n_papers": len(paper_ids),
                    "Paper_IDs": "; ".join(paper_ids),
                    "Is_New": "yes" if is_new else "no",
                    "Share_of_Include": round(len(paper_ids) / len(context["include_rows"]), 4),
                }
            )
    return result


def build_rq3_evidence(context):
    result = []
    for row in context["include_rows"]:
        result.append({field: clean(row.get(field)) for field in RQ3_FIELDS})
    return result


def build_rq3_evaluation_counts(context):
    column = "Tax_Evaluation"
    paper_tokens = {
        clean(row.get("Paper_ID")): split_tokens(row.get(column))
        for row in context["include_rows"]
    }
    result = []
    values = sorted(
        set(context["vocab"][column]) | set(context["token_counts"][column]),
        key=lambda value: (-context["token_counts"][column][value], value),
    )
    for value in values:
        paper_ids = sorted(pid for pid, tokens in paper_tokens.items() if value in tokens)
        result.append(
            {
                "Value": value,
                "n_papers": len(paper_ids),
                "Paper_IDs": "; ".join(paper_ids),
                "Is_New": "yes" if value in NEW_VALUE_COUNTS[column] else "no",
                "Share_of_Include": round(len(paper_ids) / len(context["include_rows"]), 4),
            }
        )
    return result


def build_rq4_evidence(context):
    result = []
    for row in context["include_rows"]:
        result.append({field: clean(row.get(field)) for field in RQ4_FIELDS})
    return result


def build_report_payload(context, tables):
    notes = context["notes"]
    return {
        "generated_on": "2026-11-22",
        "source_files": [
            "research/results/fulltext-triage/17_unified_triage_extraction.csv",
            "research/results/fulltext-triage/17_triage_validation_report.json",
            "research/results/fulltext-triage/c0X_triage_notes.md",
            "new.txt",
        ],
        "scope": {
            "records_screened_in_triage": context["counts"]["records"],
            "included_for_synthesis": context["counts"]["include"],
            "excluded_from_synthesis": context["counts"]["exclude"],
        },
        "checks": context["checks"],
        "errors": context["errors"],
        "warnings": context["warnings"],
        "counts": context["counts"],
        "per_cluster_include": context["cluster_counts"],
        "notes_markers": {
            "gaps_total": notes["gaps_total"],
            "resolved_total": notes["resolved_total"],
            "per_paper_mapped_gaps": sum(
                values["gap"] for values in notes["per_paper"].values()
            ),
            "per_paper_mapped_resolved": sum(
                values["resolved"] for values in notes["per_paper"].values()
            ),
            "per_file": notes["per_file"],
            "unified_csv_notes_status": "frozen pre-recode markers; not used as current state",
        },
        "taxonomy": {
            "new_value_counts": context["new_value_actual"],
            "counts_by_dimension": context["token_counts"],
        },
        "field_fill_rates": {
            "rq1": field_fill(
                context["include_rows"],
                [
                    "Year",
                    "Venue",
                    "PM_Task",
                    "Data_Domain",
                    "Datasets",
                    "RQ1_Evidence",
                    "Evidence_Locator",
                ],
            ),
            "rq3": field_fill(
                context["include_rows"],
                [
                    "Datasets",
                    "Evaluation_Metrics",
                    "Baseline_Comparison",
                    "Tax_Evaluation",
                    "RQ3_Evidence",
                    "Evidence_Locator",
                    "Figure_Refs",
                ],
            ),
            "rq4": field_fill(
                context["include_rows"],
                [
                    "Challenges_Limitations",
                    "RQ4_Evidence",
                    "Reliability_Aspects",
                    "Evidence_Locator",
                ],
            ),
        },
        "table_rows": {name: len(rows) for name, rows in tables.items()},
        "caveats": [
            "C02_11: INCLUDE, PDF corrigido, gap de taxonomia ainda pendente",
            "C02_01: único FOUND/EXCLUDE, fora das tabelas RQ1–RQ4",
            "C01_15 e C02_04: EXCLUDE por full text indisponível",
            "C05 conserva IDs legados C05_10–C05_23",
        ],
    }


def build_markdown(context, tables, payload):
    lines = [
        "# Síntese RQ1–RQ4 — auditoria",
        "",
        f"Gerado em {payload['generated_on']}. Escopo: "
        f"**{payload['scope']['included_for_synthesis']} estudos INCLUDE**.",
        "",
        "Fonte de verdade: "
        "`research/results/fulltext-triage/17_unified_triage_extraction.csv`. "
        "Este arquivo é gerado; não editar manualmente.",
        "",
        "## Verificações",
        "",
        "| Verificação | Resultado |",
        "|---|---|",
    ]
    for key, value in context["checks"].items():
        lines.append(f"| `{key}` | {'OK' if value else 'FALHOU'} |")
    lines.extend(
        [
            "",
            "## Cobertura de campos por RQ",
            "",
            "| RQ | Campo | Preenchidos |",
            "|---|---|---:|",
        ]
    )
    for rq, fields in payload["field_fill_rates"].items():
        for field, values in fields.items():
            lines.append(f"| {rq.upper()} | `{field}` | {values['filled']}/{values['total']} |")
    lines.extend(
        [
            "",
            "## Marcadores de taxonomia",
            "",
            f"- `TAXONOMY GAP:` nas notas curadas: **{context['notes']['gaps_total']}**",
            f"- `TAXONOMY RESOLVED:` nas notas curadas: "
            f"**{context['notes']['resolved_total']}**",
            "- A coluna `Notes` do CSV unificado mantém marcadores congelados do pré-recode "
            "e não define o estado atual.",
            "",
            "## RQ2 — valores adotados em 2026-11-22",
            "",
            "| Dimensão | Valor | n |",
            "|---|---|---:|",
        ]
    )
    for column, values in NEW_VALUE_COUNTS.items():
        for value in values:
            key = f"{column}|{value}"
            lines.append(
                f"| {COLUMN_TO_DIMENSION[column]} | {value} | "
                f"{context['new_value_actual'][key]} |"
            )
    lines.extend(["", "## Ressalvas", ""])
    for caveat in payload["caveats"]:
        lines.append(f"- {caveat}")
    lines.extend(["", "## Arquivos", ""])
    for name, rows in tables.items():
        lines.append(f"- `{name}` — {len(rows)} linhas")
    lines.extend(
        [
            "- `20_synthesis_report.json` — verificações, contagens e ressalvas",
            "- `20_synthesis.md` — este resumo",
            "",
        ]
    )
    return "\n".join(lines)


def write_csv(path, fieldnames, rows):
    with path.open("w", newline="", encoding="utf-8-sig") as fh:
        writer = csv.DictWriter(fh, fieldnames=fieldnames, extrasaction="ignore")
        writer.writeheader()
        writer.writerows(rows)


def write_outputs(context):
    OUT_DIR.mkdir(parents=True, exist_ok=True)
    tables = {
        "20_rq1_evidence.csv": (RQ1_FIELDS, build_rq1_evidence(context)),
        "20_rq1_counts.csv": (RQ1_COUNT_FIELDS, build_rq1_counts(context)),
        "20_rq2_taxonomy_matrix.csv": (RQ2_MATRIX_FIELDS, build_rq2_matrix(context)),
        "20_rq2_taxonomy_counts.csv": (RQ2_COUNT_FIELDS, build_rq2_counts(context)),
        "20_rq3_evidence.csv": (RQ3_FIELDS, build_rq3_evidence(context)),
        "20_rq3_evaluation_counts.csv": (RQ3_COUNT_FIELDS, build_rq3_evaluation_counts(context)),
        "20_rq4_evidence.csv": (RQ4_FIELDS, build_rq4_evidence(context)),
    }
    paths = []
    for filename, (fieldnames, rows) in tables.items():
        path = OUT_DIR / filename
        write_csv(path, fieldnames, rows)
        paths.append(path)
    payload = build_report_payload(
        context, {name: rows for name, (_, rows) in tables.items()}
    )
    json_path = OUT_DIR / "20_synthesis_report.json"
    md_path = OUT_DIR / "20_synthesis.md"
    json_path.write_text(
        json.dumps(payload, ensure_ascii=False, indent=2) + "\n", encoding="utf-8"
    )
    md_path.write_text(
        build_markdown(context, {name: rows for name, (_, rows) in tables.items()}, payload),
        encoding="utf-8",
    )
    return paths + [json_path, md_path]


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--input", type=Path, default=DEFAULT_INPUT)
    parser.add_argument("--taxonomy", type=Path, default=DEFAULT_TAXONOMY)
    parser.add_argument("--report", type=Path, default=DEFAULT_REPORT)
    parser.add_argument("--notes-dir", type=Path, default=NOTES_DIR)
    parser.add_argument("--check-only", action="store_true")
    args = parser.parse_args()

    context = validate(args.input, args.taxonomy, args.report, args.notes_dir)
    if context["errors"]:
        for error in context["errors"]:
            print(f"ERRO: {error}", file=sys.stderr)
        return 1
    print("Síntese RQ1–RQ4: validação OK")
    print(f"include={context['counts']['include']} exclude={context['counts']['exclude']}")
    print(
        "notes: "
        f"gaps={context['notes']['gaps_total']} "
        f"resolved={context['notes']['resolved_total']}"
    )
    if args.check_only:
        return 0
    paths = write_outputs(context)
    print("Artefatos escritos:")
    for path in paths:
        print(f"  {path}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
