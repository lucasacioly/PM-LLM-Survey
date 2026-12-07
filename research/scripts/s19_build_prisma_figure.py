import argparse
import csv
import json
import shutil
import subprocess
import xml.sax.saxutils as sx
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
RESULTS = ROOT / "research" / "results"
OUT_DIR = RESULTS / "19_prisma"
CANVAS_H = 1180
SCALE = 0.6

SOURCE_FILES = {
    "Scopus": "scopus.csv",
    "Web of Science": "web-of-science.csv",
    "IEEE Xplore": "ieee-xplore.csv",
    "arXiv": "arxiv.csv",
    "Springer Nature": "springer-nature.csv",
    "ACM DL": "acm-digital-library.csv",
}

BUCKETS = [
    "No PM component",
    "No LLM/generative component",
    "LLM as object of study (not applied to PM)",
    "Other/out of scope",
]

BUCKET_LABELS = {
    "No PM component": "No PM component",
    "No LLM/generative component": "No LLM/generative component",
    "LLM as object of study (not applied to PM)": "LLM as study object (not applied to PM)",
    "Other/out of scope": "Other/out of scope",
}


def read_csv(path):
    with path.open(newline="", encoding="utf-8-sig") as fh:
        return list(csv.DictReader(fh))


def read_json(path):
    with path.open(encoding="utf-8") as fh:
        return json.load(fh)


def count_rows(path):
    return len(read_csv(path))


def bucket_for(row):
    text = " ".join(
        [
            row.get("Reason") or "",
            row.get("Semantic Reason") or "",
            row.get("Relevance Category") or "",
        ]
    ).lower()
    if "sem acesso" in text:
        return "Other/out of scope"

    llm_as_object = [
        "llm é o que está sendo estudado",
        "llm e o que esta sendo estudado",
        "objetivo final é melhorar a llm",
        "objetivo final é melhoarr a llm",
        "mp é usado para avaliar o llm",
        "mp e usado para avaliar o llm",
        "mp é usado para otimizar/configurar",
        "mp é usado aqui apenas para validar o estudo do uso de llm",
        "utiliza mineração de processos para otimização de prompts",
        "emprega mineração de processos para aprendizado de planos de llms",
        "utiliza mp para melhorar uma abordagem de coding com llm",
        "process mining é utilizado apenas para avaliar os resultados de uma pesquisa que o objetivo é llm",
        "mineração de processos foi usada apenas como ferramenta secundária para analisar interações de estudantes com chatbots",
        "mp é usado para avaliar uma técnica de llm",
        "aqui é usado mp para identificar e llm é puramente o que se quer descobrir",
        "aqui mp é usado para avaliar",
        "utilizando mp para melhorar",
        "desvio de escopo inverso",
    ]
    if any(term in text for term in llm_as_object):
        return "LLM as object of study (not applied to PM)"

    no_pm = [
        "não encontrei nada de mp",
        "nao encontrei nada de mp",
        "não encontrei nada de mineração",
        "nao encontrei nada de mineracao",
        "não tem nada haver com mineração de processos",
        "não tem nada haver com mp",
        "nao tem nada haver com mp",
        "não tem haver com mineração de processos",
        "não fala sobre mp",
        "não vi aplicação em mp",
        "sem aplicação de mineração de processos",
        "sem realização de tarefas analíticas de mineração de processos",
        "não aplicando llms em tarefas de process mining",
        "foco é rpa",
        "foco e rpa",
        "rpa e não mp",
        "bpm e não mp",
        "foco em bpm",
        "foco é bpm",
        "é sobre bpm",
        "sobre bpm",
        "modelagem de processos de negócio",
        "modelagem e edição atômica de diagramas bpmn",
        "não é mineração de processos",
        "não é mp",
        "detecção de bugs não é mp",
        "o foco aqui é monitoramento e não mineração de processos",
        "foco em processo físico/industrial",
        "sem componente de mp",
        "no process mining",
        "not process mining",
        "não é voltado para mp",
        "cita mp só dizendo",
        "nos trabalhos futuros diz que usaria mp",
        "não menciona process mining",
        "nada com mineração de processos",
    ]
    if any(term in text for term in no_pm):
        return "No PM component"

    no_llm = [
        "não encontrei nada de llm",
        "nao encontrei nada de llm",
        "sem llm",
        "no llm",
        "not a large language model",
        "não vi onde está usando llm",
        "não vi onde esta usando llm",
        "onde que cita mp e llm",
        "foundation models > llms",
        "foundation models > llm",
        "parece um survey que no máximo citou mp",
    ]
    if any(term in text for term in no_llm):
        return "No LLM/generative component"

    return "Other/out of scope"


def collect_data():
    by_source = {}
    for label, filename in SOURCE_FILES.items():
        path = ROOT / "research" / "sources" / "consolidated" / filename
        if not path.exists():
            raise SystemExit(f"arquivo ausente: {path}")
        by_source[label] = count_rows(path)

    identified = sum(by_source.values())
    after_dedup = count_rows(RESULTS / "06_unified_literature_review.csv")
    after_type = count_rows(RESULTS / "08_unified_filtered.csv")
    duplicates_removed = identified - after_dedup
    book_chapters_removed = after_dedup - after_type

    decisions = read_json(RESULTS / "15_finais" / "decision_report.json")["summary"]
    approved = decisions["approved_full_text"]["n"]
    undecided = decisions["undecided"]["n"]
    rejected = decisions["rejected"]["n"]
    sought = approved + undecided

    rejected_rows = read_csv(RESULTS / "15_finais" / "03_rejected.csv")
    if len(rejected_rows) != rejected:
        raise SystemExit("decision_report e 03_rejected.csv divergem")

    reason_rows = []
    for row in rejected_rows:
        bucket = bucket_for(row)
        reason_rows.append(
            {
                "Title": row.get("Title", ""),
                "Reason_original": row.get("Reason", ""),
                "Semantic_Reason": row.get("Semantic Reason", ""),
                "Relevance_Category": row.get("Relevance Category", ""),
                "Bucket": bucket,
            }
        )
    bucket_counts = {bucket: 0 for bucket in BUCKETS}
    for row in reason_rows:
        bucket_counts[row["Bucket"]] += 1

    cluster_report = read_json(RESULTS / "16_clusters" / "16_cluster_report.json")
    cluster_records = cluster_report["records"]

    triage = read_json(
        RESULTS / "fulltext-triage" / "17_triage_validation_report.json"
    )["totals"]
    missing_ids = []
    for line in (RESULTS / "fulltext-triage" / "17_missing_pdfs_final.txt").read_text(
        encoding="utf-8"
    ).splitlines():
        if not line.startswith("|"):
            continue
        cell = line.split("|")[1].strip()
        if cell.startswith("C"):
            missing_ids.append(cell)
    missing = triage["no_pdf"]

    checks = {
        "identified_minus_duplicates": identified - duplicates_removed == after_dedup,
        "after_dedup_minus_book_chapters": after_dedup - book_chapters_removed == after_type,
        "title_abstract_partition": approved + undecided + rejected == after_type,
        "sought_matches_clusters": sought == cluster_records,
        "missing_ids_count": len(missing_ids) == missing,
        "assessed_matches_full_text": sought - missing == triage["full_text_available"],
        "final_partition": triage["include"] + triage["exclude"] == triage["records"],
        "excluded_partition": triage["exclude"] == missing + triage["excluded_after_full_text"],
    }
    if not all(checks.values()):
        raise SystemExit(f"falhas de consistência: {checks}")

    data = {
        "generated_on": "2026-11-22",
        "identification": {
            "by_source": by_source,
            "total": identified,
            "duplicates_removed": duplicates_removed,
            "after_deduplication": after_dedup,
        },
        "screening": {
            "book_chapters_removed": book_chapters_removed,
            "records_screened": after_type,
            "records_excluded": rejected,
            "exclusion_buckets": bucket_counts,
            "reports_sought": sought,
            "approved": approved,
            "undecided": undecided,
            "reports_not_retrieved": missing,
        },
        "eligibility": {
            "reports_assessed": triage["full_text_available"],
            "reports_excluded": triage["excluded_after_full_text"],
            "exclusion_reason": "C02_01: event-log-native model, not LLM+PM",
        },
        "included": triage["include"],
        "checks": checks,
        "sources": [
            "research/results/15_finais/decision_report.json",
            "research/results/15_finais/03_rejected.csv",
            "research/results/16_clusters/16_cluster_report.json",
            "research/results/fulltext-triage/17_triage_validation_report.json",
            "research/results/fulltext-triage/17_missing_pdfs_final.txt",
        ],
    }
    return data, reason_rows


def esc(value):
    return sx.escape(str(value), {'"': "&quot;"})


def text_lines(lines, x, y, anchor="middle"):
    parts = []
    current = y
    for item in lines:
        text, size, weight, color = item
        parts.append(
            f'<text x="{x}" y="{current}" text-anchor="{anchor}" '
            f'font-size="{size}" font-weight="{weight}" fill="{color}">{esc(text)}</text>'
        )
        current += size + 7
    return "\n".join(parts)


def box(x, y, w, h, lines, fill="#FFFFFF", stroke="#334155", align="middle"):
    tx = x + w / 2 if align == "middle" else x + 18
    start = y + 28
    if align == "middle":
        total = sum(size + 7 for _, size, _, _ in lines) - 7
        start = y + (h - total) / 2 + max(lines, key=lambda item: item[1])[1] * 0.78
    return "\n".join(
        [
            f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="10" '
            f'fill="{fill}" stroke="{stroke}" stroke-width="1.6"/>',
            text_lines(lines, tx, start, anchor=align),
        ]
    )


def arrow(x1, y1, x2, y2):
    return (
        f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" '
        f'stroke="#475569" stroke-width="2" marker-end="url(#prisma-arrow)"/>'
    )


def section_label(x, y, label):
    return "\n".join(
        [
            f'<rect x="{x}" y="{y}" width="160" height="34" rx="17" '
            f'fill="#E2E8F0" stroke="#94A3B8"/>',
            f'<text x="{x + 80}" y="{y + 23}" text-anchor="middle" '
            f'font-size="15" font-weight="700" fill="#334155">{esc(label)}</text>',
        ]
    )


def build_svg(data):
    ident = data["identification"]
    screen = data["screening"]
    elig = data["eligibility"]
    buckets = screen["exclusion_buckets"]

    source_line = " · ".join(
        f"{name} {value}" for name, value in ident["by_source"].items()
    )
    bucket_lines = [
        (f"n = {screen['records_excluded']}", 17, 700, "#991B1B"),
    ]
    for bucket in BUCKETS:
        bucket_lines.append(
            (f"{BUCKET_LABELS[bucket]}: {buckets[bucket]}", 12, 400, "#7F1D1D")
        )

    elements = [
        '<svg xmlns="http://www.w3.org/2000/svg" width="1200" height="1180" viewBox="0 0 1200 1180">',
        '<defs><marker id="prisma-arrow" viewBox="0 0 10 10" refX="9" refY="5" '
        'markerWidth="7" markerHeight="7" orient="auto-start-reverse">'
        '<path d="M 0 0 L 10 5 L 0 10 z" fill="#475569"/></marker></defs>',
        '<rect width="1200" height="1180" fill="#FFFFFF"/>',
        '<text x="600" y="42" text-anchor="middle" font-size="25" font-weight="700" '
        'fill="#0F172A">PRISMA 2020 flow diagram</text>',
        '<text x="600" y="70" text-anchor="middle" font-size="15" font-weight="400" '
        'fill="#475569">Large Language Models in Process Mining · search period 2022–2026</text>',
        section_label(40, 112, "Identification"),
        section_label(40, 462, "Screening"),
        section_label(40, 842, "Eligibility"),
        section_label(40, 1028, "Included"),
        box(
            320,
            104,
            560,
            104,
            [
                ("Records identified from 6 databases", 19, 700, "#0F172A"),
                (f"(n = {ident['total']})", 18, 700, "#0F172A"),
                (source_line, 11, 400, "#475569"),
            ],
            fill="#EFF6FF",
            stroke="#2563EB",
        ),
        arrow(600, 208, 600, 300),
        box(
            920,
            222,
            250,
            80,
            [
                ("Duplicates removed", 15, 700, "#991B1B"),
                (f"n = {ident['duplicates_removed']}", 17, 700, "#991B1B"),
                ("DOI + fuzzy title", 11, 400, "#64748B"),
            ],
            fill="#FEF2F2",
            stroke="#DC2626",
            align="left",
        ),
        arrow(600, 248, 916, 248),
        box(
            320,
            300,
            560,
            72,
            [
                (
                    f"Records after deduplication (n = {ident['after_deduplication']})",
                    18,
                    700,
                    "#0F172A",
                )
            ],
            fill="#EFF6FF",
            stroke="#2563EB",
        ),
        arrow(600, 372, 600, 462),
        box(
            920,
            388,
            250,
            72,
            [
                ("Book chapters removed", 14, 700, "#991B1B"),
                (f"n = {screen['book_chapters_removed']}", 17, 700, "#991B1B"),
            ],
            fill="#FEF2F2",
            stroke="#DC2626",
            align="left",
        ),
        arrow(600, 412, 916, 412),
        box(
            320,
            462,
            560,
            72,
            [
                (
                    f"Records screened by title/abstract (n = {screen['records_screened']})",
                    18,
                    700,
                    "#0F172A",
                )
            ],
            fill="#ECFDF5",
            stroke="#059669",
        ),
        arrow(600, 534, 600, 650),
        box(920, 540, 260, 170, bucket_lines, fill="#FEF2F2", stroke="#DC2626", align="left"),
        arrow(600, 580, 916, 580),
        box(
            320,
            650,
            560,
            88,
            [
                (
                    "Reports sought for full-text retrieval",
                    18,
                    700,
                    "#0F172A",
                ),
                (f"n = {screen['reports_sought']}", 17, 700, "#0F172A"),
                (
                    f"{screen['approved']} approved + {screen['undecided']} undecided",
                    12,
                    400,
                    "#475569",
                ),
            ],
            fill="#ECFDF5",
            stroke="#059669",
        ),
        arrow(600, 738, 600, 842),
        box(
            920,
            758,
            250,
            104,
            [
                ("Reports not retrieved", 15, 700, "#991B1B"),
                (f"n = {screen['reports_not_retrieved']}", 17, 700, "#991B1B"),
                ("Full text unavailable", 12, 400, "#64748B"),
            ],
            fill="#FEF2F2",
            stroke="#DC2626",
            align="left",
        ),
        arrow(600, 790, 916, 790),
        box(
            320,
            842,
            560,
            76,
            [
                (
                    f"Reports assessed for eligibility (n = {elig['reports_assessed']})",
                    18,
                    700,
                    "#0F172A",
                )
            ],
            fill="#FFFBEB",
            stroke="#D97706",
        ),
        arrow(600, 918, 600, 1028),
        box(
            920,
            936,
            250,
            112,
            [
                ("Reports excluded", 15, 700, "#991B1B"),
                (f"n = {elig['reports_excluded']}", 17, 700, "#991B1B"),
                ("C02_01: event-log-native", 11, 400, "#64748B"),
                ("model, not LLM+PM", 11, 400, "#64748B"),
            ],
            fill="#FEF2F2",
            stroke="#DC2626",
            align="left",
        ),
        arrow(600, 970, 916, 970),
        box(
            320,
            1028,
            560,
            90,
            [
                ("Studies included in review", 19, 700, "#0F172A"),
                (f"n = {data['included']}", 20, 700, "#0F172A"),
            ],
            fill="#F5F3FF",
            stroke="#7C3AED",
        ),
        '<text x="600" y="1150" text-anchor="middle" font-size="11" fill="#64748B">'
        "Generated by s19_build_prisma_figure.py · source data under research/results/"
        "</text>",
        "</svg>",
    ]
    return "\n".join(elements) + "\n"


def tex_escape(value):
    text = str(value)
    for old, new in [
        ("\\", r"\textbackslash{}"),
        ("·", " - "),
        ("–", "-"),
        ("—", "---"),
        ("×", "x"),
        ("→", "->"),
        ("&", r"\&"),
        ("%", r"\%"),
        ("_", r"\_"),
        ("#", r"\#"),
        ("~", r"\textasciitilde{}"),
        ("^", r"\textasciicircum{}"),
    ]:
        text = text.replace(old, new)
    return text


def pt(value):
    return round(value * SCALE, 1)


def pic_y(y):
    return pt(CANVAS_H - y)


def size_command(size):
    if size >= 19:
        return r"\large"
    if size >= 15:
        return r"\normalsize"
    if size >= 12:
        return r"\small"
    return r"\footnotesize"


def text_tex(x, y, text, size=15, bold=False, anchor="middle"):
    command = r"\textbf{" + tex_escape(text) + "}" if bold else tex_escape(text)
    position = "c" if anchor == "middle" else "l"
    return (
        "\\put("
        + str(pt(x))
        + ","
        + str(pic_y(y))
        + ")"
        + "{\\makebox(0,0)["
        + position
        + "]{"
        + size_command(size)
        + " "
        + command
        + "}}"
    )


def box_tex(x, y, w, h, lines, align="middle"):
    inner = []
    for text, size, weight, _ in lines:
        command = r"\textbf{" + tex_escape(text) + "}" if weight >= 700 else tex_escape(text)
        inner.append(size_command(size) + " " + command)
    alignment = r"\centering" if align == "middle" else r"\raggedright"
    content = r" \\ ".join(inner)
    return (
        "\\put("
        + str(pt(x))
        + ","
        + str(pic_y(y + h))
        + ")"
        + "{\\framebox("
        + str(pt(w))
        + ","
        + str(pt(h))
        + ")"
        + "{\\parbox[c]{"
        + str(pt(w) - 8)
        + "pt}{"
        + alignment
        + " "
        + content
        + "}}}"
    )


def arrow_tex(x1, y1, x2, y2):
    px = pt(x1)
    py = pic_y(y1)
    if x1 == x2:
        direction = "0,-1" if y2 > y1 else "0,1"
        length = pt(abs(y2 - y1))
    else:
        direction = "1,0" if x2 > x1 else "-1,0"
        length = pt(abs(x2 - x1))
    return (
        "\\put("
        + str(px)
        + ","
        + str(py)
        + ")"
        + "{\\vector("
        + direction
        + "){"
        + str(length)
        + "}}"
    )


def section_label_tex(x, y, label):
    return (
        "\\put("
        + str(pt(x))
        + ","
        + str(pic_y(y + 34))
        + ")"
        + "{\\framebox("
        + str(pt(160))
        + ","
        + str(pt(34))
        + ")"
        + "{\\small\\textbf{"
        + tex_escape(label)
        + "}}}"
    )


def build_tex(data):
    ident = data["identification"]
    screen = data["screening"]
    elig = data["eligibility"]
    buckets = screen["exclusion_buckets"]
    source_line = " · ".join(
        f"{name} {value}" for name, value in ident["by_source"].items()
    )
    bucket_lines = [(f"n = {screen['records_excluded']}", 17, 700, "")]
    for bucket in BUCKETS:
        bucket_lines.append((f"{BUCKET_LABELS[bucket]}: {buckets[bucket]}", 12, 400, ""))

    elements = [
        r"\documentclass[11pt]{article}",
        r"\usepackage[utf8]{inputenc}",
        r"\usepackage[T1]{fontenc}",
        r"\usepackage[margin=0.35in,paperwidth=11in,paperheight=12in]{geometry}",
        r"\renewcommand{\familydefault}{\sfdefault}",
        r"\pagestyle{empty}",
        r"\setlength{\unitlength}{1pt}",
        r"\begin{document}",
        r"\begin{picture}(720,708)(0,0)",
        text_tex(600, 42, "PRISMA 2020 flow diagram", 25, True),
        text_tex(
            600,
            70,
            "Large Language Models in Process Mining - search period 2022-2026",
            15,
        ),
        section_label_tex(40, 112, "Identification"),
        section_label_tex(40, 462, "Screening"),
        section_label_tex(40, 842, "Eligibility"),
        section_label_tex(40, 1028, "Included"),
        box_tex(
            320,
            104,
            560,
            104,
            [
                ("Records identified from 6 databases", 19, 700, ""),
                (f"(n = {ident['total']})", 18, 700, ""),
                (source_line, 11, 400, ""),
            ],
        ),
        arrow_tex(600, 208, 600, 300),
        box_tex(
            920,
            222,
            250,
            80,
            [
                ("Duplicates removed", 15, 700, ""),
                (f"n = {ident['duplicates_removed']}", 17, 700, ""),
                ("DOI + fuzzy title", 11, 400, ""),
            ],
            align="left",
        ),
        arrow_tex(600, 248, 916, 248),
        box_tex(
            320,
            300,
            560,
            72,
            [(f"Records after deduplication (n = {ident['after_deduplication']})", 18, 700, "")],
        ),
        arrow_tex(600, 372, 600, 462),
        box_tex(
            920,
            388,
            250,
            72,
            [
                ("Book chapters removed", 14, 700, ""),
                (f"n = {screen['book_chapters_removed']}", 17, 700, ""),
            ],
            align="left",
        ),
        arrow_tex(600, 412, 916, 412),
        box_tex(
            320,
            462,
            560,
            72,
            [(f"Records screened by title/abstract (n = {screen['records_screened']})", 18, 700, "")],
        ),
        arrow_tex(600, 534, 600, 650),
        box_tex(920, 540, 260, 170, bucket_lines, align="left"),
        arrow_tex(600, 580, 916, 580),
        box_tex(
            320,
            650,
            560,
            88,
            [
                ("Reports sought for full-text retrieval", 18, 700, ""),
                (f"n = {screen['reports_sought']}", 17, 700, ""),
                (f"{screen['approved']} approved + {screen['undecided']} undecided", 12, 400, ""),
            ],
        ),
        arrow_tex(600, 738, 600, 842),
        box_tex(
            920,
            758,
            250,
            104,
            [
                ("Reports not retrieved", 15, 700, ""),
                (f"n = {screen['reports_not_retrieved']}", 17, 700, ""),
                ("Full text unavailable", 12, 400, ""),
            ],
            align="left",
        ),
        arrow_tex(600, 790, 916, 790),
        box_tex(
            320,
            842,
            560,
            76,
            [(f"Reports assessed for eligibility (n = {elig['reports_assessed']})", 18, 700, "")],
        ),
        arrow_tex(600, 918, 600, 1028),
        box_tex(
            920,
            936,
            250,
            112,
            [
                ("Reports excluded", 15, 700, ""),
                (f"n = {elig['reports_excluded']}", 17, 700, ""),
                ("C02_01: event-log-native", 11, 400, ""),
                ("model, not LLM+PM", 11, 400, ""),
            ],
            align="left",
        ),
        arrow_tex(600, 970, 916, 970),
        box_tex(
            320,
            1028,
            560,
            90,
            [
                ("Studies included in review", 19, 700, ""),
                (f"n = {data['included']}", 20, 700, ""),
            ],
        ),
        text_tex(
            600,
            1150,
            "Generated by s19_build_prisma_figure.py - source data under research/results/",
            11,
        ),
        r"\end{picture}",
        r"\end{document}",
    ]
    return "\n".join(elements) + "\n"


def build_markdown(data):
    ident = data["identification"]
    screen = data["screening"]
    elig = data["eligibility"]
    buckets = screen["exclusion_buckets"]
    lines = [
        "# PRISMA 2020 flow — LLM × Process Mining",
        "",
        f"Generated: {data['generated_on']}. Labels in English for manuscript use.",
        "",
        "## Identification",
        "",
        f"- Records identified from 6 databases: **{ident['total']}**",
    ]
    lines += [f"  - {name}: {value}" for name, value in ident["by_source"].items()]
    lines += [
        f"- Duplicates removed: **{ident['duplicates_removed']}**",
        f"- Records after deduplication: **{ident['after_deduplication']}**",
        "",
        "## Screening",
        "",
        f"- Book chapters removed: **{screen['book_chapters_removed']}**",
        f"- Records screened by title/abstract: **{screen['records_screened']}**",
        f"- Records excluded: **{screen['records_excluded']}**",
    ]
    lines += [f"  - {bucket}: {value}" for bucket, value in buckets.items()]
    lines += [
        f"- Reports sought for full-text retrieval: **{screen['reports_sought']}** "
        f"({screen['approved']} approved + {screen['undecided']} undecided)",
        f"- Reports not retrieved: **{screen['reports_not_retrieved']}** (full text unavailable)",
        "",
        "## Eligibility",
        "",
        f"- Reports assessed for eligibility: **{elig['reports_assessed']}**",
        f"- Reports excluded: **{elig['reports_excluded']}** — {elig['exclusion_reason']}",
        "",
        "## Included",
        "",
        f"- Studies included in review: **{data['included']}**",
        "",
        "## Files",
        "",
        "- `19_prisma_flow.svg` — vector source",
        "- `19_prisma_flow.tex` — LaTeX source used for the PDF",
        "- `19_prisma_flow.pdf` — figure for LaTeX inclusion",
        "- `19_prisma_flow.png` — preview",
        "- `19_prisma_flow_data.json` — audited counts",
        "- `19_title_abstract_exclusion_reasons.csv` — original reasons and buckets",
        "",
    ]
    return "\n".join(lines)


def write_outputs(data, reason_rows):
    OUT_DIR.mkdir(parents=True, exist_ok=True)
    svg_path = OUT_DIR / "19_prisma_flow.svg"
    tex_path = OUT_DIR / "19_prisma_flow.tex"
    pdf_path = OUT_DIR / "19_prisma_flow.pdf"
    png_path = OUT_DIR / "19_prisma_flow.png"
    json_path = OUT_DIR / "19_prisma_flow_data.json"
    md_path = OUT_DIR / "19_prisma_flow.md"
    csv_path = OUT_DIR / "19_title_abstract_exclusion_reasons.csv"

    svg_path.write_text(build_svg(data), encoding="utf-8")
    tex_path.write_text(build_tex(data), encoding="utf-8")
    json_path.write_text(
        json.dumps(data, ensure_ascii=False, indent=2) + "\n", encoding="utf-8"
    )
    md_path.write_text(build_markdown(data), encoding="utf-8")
    with csv_path.open("w", newline="", encoding="utf-8") as fh:
        writer = csv.DictWriter(
            fh,
            fieldnames=[
                "Title",
                "Reason_original",
                "Semantic_Reason",
                "Relevance_Category",
                "Bucket",
            ],
        )
        writer.writeheader()
        writer.writerows(reason_rows)

    pdflatex = shutil.which("pdflatex")
    pdftoppm = shutil.which("pdftoppm")
    if not pdflatex or not pdftoppm:
        raise SystemExit("pdflatex/pdftoppm unavailable; SVG, TeX, JSON, MD and CSV were written")
    subprocess.run(
        [
            pdflatex,
            "-interaction=nonstopmode",
            "-halt-on-error",
            "-output-directory",
            str(OUT_DIR),
            str(tex_path),
        ],
        check=True,
        stdout=subprocess.DEVNULL,
    )
    subprocess.run(
        [pdftoppm, "-png", "-r", "150", "-singlefile", str(pdf_path), str(png_path.with_suffix(""))],
        check=True,
    )
    for suffix in [".aux", ".log"]:
        (OUT_DIR / ("19_prisma_flow" + suffix)).unlink(missing_ok=True)
    return svg_path, tex_path, pdf_path, png_path, json_path, md_path, csv_path


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--check-only", action="store_true")
    args = parser.parse_args()
    data, reason_rows = collect_data()
    if args.check_only:
        print("PRISMA counts: OK")
        print(f"identified={data['identification']['total']} included={data['included']}")
        print(f"exclusion buckets={data['screening']['exclusion_buckets']}")
        return
    paths = write_outputs(data, reason_rows)
    print("PRISMA figure written:")
    for path in paths:
        print(f"  {path}")


if __name__ == "__main__":
    main()
