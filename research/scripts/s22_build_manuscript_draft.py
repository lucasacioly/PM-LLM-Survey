import csv
import json
import pathlib
import re
import unicodedata

ROOT = pathlib.Path(__file__).resolve().parents[2]
DRAFT = ROOT / "research/results/21_narrative/21_results_discussion_draft.md"
TRIAGE = ROOT / "research/results/fulltext-triage/17_unified_triage_extraction.csv"
UNIFIED = ROOT / "research/results/12_unified_categories.csv"
NOTES_DIR = ROOT / "research/results/fulltext-triage"
OUT_DIR = DRAFT.parent

STOPWORDS = set(
    "a an the towards toward from on in for of and with why are can do does is "
    "llm llms large language languages model models process mining using based "
    "via automatic automated".split()
)
PARTICLES = {"das", "de", "del", "della", "der", "el", "van", "von"}
ID_RE = re.compile(r"\bC\d{2}_\d{2}\b")
TABLE_RE = re.compile(r"^\*\*Table\s+(\d+)\.\s*(.+?)\*\*\s*$")
SEP_RE = re.compile(r"^:?-{3,}:?$")


def ascii_text(value):
    value = str(value or "").replace("\xa0", " ")
    normalized = unicodedata.normalize("NFKD", value)
    return "".join(char for char in normalized if not unicodedata.combining(char))


def normalize_title(value):
    return re.sub(r"[^a-z0-9]+", "", ascii_text(value).lower())


def surname(first_author):
    original = ascii_text(first_author).strip()
    parts = original.replace(".", " ").split()
    if not parts:
        return "anon"
    has_initial = any(re.fullmatch(r"[A-Z]\.?", part) for part in original.split())
    if has_initial:
        chosen = [parts[0]]
    else:
        chosen = [parts[-1]]
        if len(parts) > 1 and parts[-2].lower() in PARTICLES:
            chosen = [parts[-2], parts[-1]]
    return re.sub(r"[^A-Za-z0-9]", "", "".join(chosen)).lower()


def title_word(title):
    for token in re.findall(r"[A-Za-z0-9]+", ascii_text(title)):
        lowered = token.lower()
        if len(token) > 2 and lowered not in STOPWORDS:
            return lowered
    return "study"


def bib_key(row):
    first_author = row["Authors"].split(";")[0]
    return f"{surname(first_author)}{row['Year']}{title_word(row['Title'])}"


def load_notes():
    notes = {}
    for path in sorted(NOTES_DIR.glob("c*_triage_notes.md")):
        current = None
        buffer = []
        for line in path.read_text(encoding="utf-8", errors="ignore").splitlines():
            header = re.match(r"^#{2,4}\s+(C\d{2}_\d{2})", line)
            if header:
                if current:
                    notes[current] = "\n".join(buffer)
                current = header.group(1)
                buffer = [line]
            elif current:
                buffer.append(line)
        if current:
            notes[current] = "\n".join(buffer)
    return notes


def stable_identifier(row, unified_row, note):
    blob = " ".join(
        [
            row.get("URL", ""),
            row.get("Venue", ""),
            row.get("Title", ""),
            unified_row.get("URL", "") if unified_row else "",
            unified_row.get("Publication Title", "") if unified_row else "",
            note,
        ]
    )
    arxiv = re.search(r"arxiv:\s*(\d{4}\.\d{4,5}(?:v\d+)?)", blob, re.I)
    if arxiv:
        return f"arXiv:{arxiv.group(1)}"
    scopus = re.search(r"2-s2\.0-\d+", blob)
    if scopus:
        return f"Scopus EID:{scopus.group(0)}"
    ceur = re.search(
        r"vol\.?\s*(\d{3,5})[^\n]*?pp\.?\s*(\d+(?:\s*[-–]\s*\d+)?)",
        note,
        re.I,
    )
    if ceur:
        pages = re.sub(r"\s+", "", ceur.group(2))
        return f"CEUR vol.{ceur.group(1)} pp.{pages}"
    return ""


def bib_raw(value):
    value = re.sub(r"[{}]", " ", ascii_text(value))
    value = value.replace("\\", "")
    return re.sub(r"\s+", " ", value).strip()


def bib_author(value):
    return bib_escape(value).replace(";", " and ")


def bib_escape(value):
    value = re.sub(r"[{}]", " ", ascii_text(value))
    value = value.replace("\\", "")
    for source, target in [
        ("&", r"\&"),
        ("%", r"\%"),
        ("_", r"\_"),
        ("#", r"\#"),
        ("$", r"\$"),
    ]:
        value = value.replace(source, target)
    return re.sub(r"\s+", " ", value).strip()


def make_bib(entries):
    lines = []
    for entry in entries:
        lines.append(f"@Misc{{{entry['key']},")
        lines.append(f"  author = {{{bib_author(entry['Authors'])}}},")
        lines.append(f"  title = {{{{{bib_escape(entry['Title'])}}}}},")
        lines.append(f"  howpublished = {{{{{bib_escape(entry['Venue'])}}}}},")
        lines.append(f"  year = {{{entry['Year']}}},")
        if entry["DOI"]:
            lines.append(f"  doi = {{{bib_raw(entry['DOI'])}}},")
        if entry["Stable_ID"].startswith("arXiv:"):
            lines.append(
                f"  eprint = {{{bib_raw(entry['Stable_ID'].split(':', 1)[1])}}},"
            )
            lines.append("  archivePrefix = {arXiv},")
        note = f"Internal ID {entry['Paper_ID']}; {entry['Include_Exclude']}"
        if entry["Stable_ID"] and not entry["Stable_ID"].startswith("arXiv:"):
            note += f"; {entry['Stable_ID']}"
        if entry["Paper_ID"] == "C01_01":
            note += "; 2027 volume label, online-first 2026"
        if entry["Paper_ID"] in {"C01_15", "C02_01", "C02_04", "C05_23"}:
            note += "; cited only in review flow and limitations"
        lines.append(f"  note = {{{bib_escape(note)}}}")
        lines.append("}")
        lines.append("")
    return "\n".join(lines).rstrip() + "\n"


def tex_escape(value):
    value = ascii_text(value)
    replacements = [
        ("—", "---"),
        ("–", "--"),
        ("→", " to "),
        ("&", r"\&"),
        ("%", r"\%"),
        ("_", r"\_"),
        ("#", r"\#"),
        ("$", r"\$"),
        ("~", r"\textasciitilde{}"),
        ("^", r"\textasciicircum{}"),
    ]
    for source, target in replacements:
        value = value.replace(source, target)
    value = re.sub(r"[ \t]+", " ", value)
    return value.strip()


def inline_tex(value, cite_tokens):
    value = re.sub(r"`C05_10`\s*[–-]\s*`C05_23`", "legacy C05 identifiers", value)
    value = ID_RE.sub(lambda match: cite_token(match.group(0), cite_tokens), value)
    value = re.sub(r"\*\*(.+?)\*\*", r"@@B@@\1@@BE@@", value)
    value = re.sub(r"`([^`]+)`", r"@@C@@\1@@CE@@", value)
    value = tex_escape(value)
    value = value.replace("@@B@@", r"\textbf{").replace("@@BE@@", "}")
    value = value.replace("@@C@@", r"\texttt{").replace("@@CE@@", "}")

    def restore(match):
        return f"\\citep{{{cite_tokens[match.group(1)]}}}"

    value = re.sub(r"\\texttt\{\[?(CITE\d{3})\]?\}", restore, value)
    value = re.sub(r"(CITE\d{3})", restore, value)
    return value


def cite_token(paper_id, cite_tokens):
    token = f"CITE{len(cite_tokens):03d}"
    cite_tokens[token] = KEY_BY_ID[paper_id]
    return token


def heading_tex(line, cite_tokens):
    match = re.match(r"^(#{2,4})\s+(.+?)\s*$", line)
    if not match:
        return None
    level = len(match.group(1))
    title = re.sub(r"^\d+(?:\.\d+)*\.?\s*", "", match.group(2))
    title = inline_tex(title, cite_tokens)
    return ("\\section" if level == 2 else "\\subsection") + f"{{{title}}}"


def parse_table(lines, start, caption_number, caption_text, cite_tokens):
    rows = []
    index = start
    while index < len(lines) and not lines[index].strip():
        index += 1
    while index < len(lines) and lines[index].lstrip().startswith("|"):
        rows.append(lines[index].strip().strip("|").split("|"))
        index += 1
    if len(rows) < 2:
        return [inline_tex(line, cite_tokens) for line in lines[start:index]], index
    separator = rows[1]
    alignment = []
    for cell in separator:
        cell = cell.strip()
        if cell.startswith(":") and cell.endswith(":"):
            alignment.append("c")
        elif cell.endswith(":"):
            alignment.append("r")
        else:
            alignment.append("l")
    body = [rows[0]] + rows[2:]
    output = [
        "\\begin{table}[htbp]",
        "\\centering",
        f"\\caption{{{inline_tex(caption_text, cite_tokens)}}}",
        f"\\label{{tab:table{caption_number}}}",
        "\\begin{tabular}{" + "".join(alignment) + "}",
        "\\toprule",
    ]
    for row_index, row in enumerate(body):
        cells = [inline_tex(cell.strip(), cite_tokens) for cell in row]
        output.append(" & ".join(cells) + r" \\")
        if row_index == 0:
            output.append("\\midrule")
    output.extend(["\\bottomrule", "\\end{tabular}", "\\end{table}", ""])
    return output, index


def markdown_to_latex(markdown, cite_tokens):
    lines = markdown.splitlines()
    start = next(index for index, line in enumerate(lines) if line.startswith("## 4."))
    lines = lines[start:]
    output = []
    index = 0
    while index < len(lines):
        line = lines[index]
        if not line.strip():
            output.append("")
            index += 1
            continue
        if line.strip() == "---":
            index += 1
            continue
        caption = TABLE_RE.match(line.strip())
        if caption:
            table_lines, index = parse_table(
                lines, index + 1, caption.group(1), caption.group(2), cite_tokens
            )
            output.extend(table_lines)
            continue
        heading = heading_tex(line, cite_tokens)
        if heading:
            output.append(heading)
            output.append("")
            index += 1
            continue
        output.append(inline_tex(line, cite_tokens))
        index += 1
    result = "\n".join(output)
    result = re.sub(r"\n{3,}", "\n\n", result)
    return result.rstrip() + "\n"


def load_entries():
    raw = DRAFT.read_text(encoding="utf-8")
    manuscript = raw.split("## Production notes")[0]
    ids = sorted(set(ID_RE.findall(manuscript)))
    triage = {
        row["Paper_ID"]: row
        for row in csv.DictReader(TRIAGE.open(encoding="utf-8-sig", newline=""))
    }
    unified = {}
    for row in csv.DictReader(UNIFIED.open(encoding="utf-8-sig", newline="")):
        unified.setdefault(normalize_title(row["Title"]), row)
    notes = load_notes()
    entries = []
    for paper_id in ids:
        row = dict(triage[paper_id])
        unified_row = unified.get(normalize_title(row["Title"]))
        row["DOI"] = (unified_row or {}).get("DOI", "")
        row["Stable_ID"] = stable_identifier(row, unified_row, notes.get(paper_id, ""))
        row["key"] = bib_key(row)
        row["Paper_ID"] = paper_id
        entries.append(row)
    collisions = {}
    for entry in entries:
        collisions.setdefault(entry["key"], []).append(entry["Paper_ID"])
    duplicates = {key: value for key, value in collisions.items() if len(value) > 1}
    if duplicates:
        raise ValueError(f"BibTeX key collision: {duplicates}")
    return entries


KEY_BY_ID = {}


def main():
    global KEY_BY_ID
    entries = load_entries()
    KEY_BY_ID = {entry["Paper_ID"]: entry["key"] for entry in entries}
    raw = DRAFT.read_text(encoding="utf-8")
    manuscript = raw.split("## Production notes")[0]
    cite_tokens = {}
    latex = markdown_to_latex(manuscript, cite_tokens)
    OUT_DIR.mkdir(parents=True, exist_ok=True)
    (OUT_DIR / "21_bibliography.bib").write_text(make_bib(entries), encoding="utf-8")
    with (OUT_DIR / "21_id_to_bibkey.csv").open("w", encoding="utf-8", newline="") as handle:
        writer = csv.writer(handle)
        writer.writerow(
            [
                "Paper_ID",
                "Include_Exclude",
                "BibTeX_Key",
                "Authors",
                "Year",
                "Title",
                "Venue",
                "DOI",
                "Stable_ID",
            ]
        )
        for entry in entries:
            writer.writerow(
                [
                    entry["Paper_ID"],
                    entry["Include_Exclude"],
                    entry["key"],
                    entry["Authors"],
                    entry["Year"],
                    entry["Title"],
                    entry["Venue"],
                    entry["DOI"]
                    if isinstance(entry["DOI"], str)
                    else "",
                    entry["Stable_ID"],
                ]
            )
    (OUT_DIR / "21_results_discussion.tex").write_text(latex, encoding="utf-8")
    report = {
        "entries": len(entries),
        "included": sum(entry["Include_Exclude"] == "INCLUDE" for entry in entries),
        "excluded": sum(entry["Include_Exclude"] == "EXCLUDE" for entry in entries),
        "doi_filled": sum(bool(entry["DOI"]) for entry in entries),
        "citations_in_tex": latex.count(r"\citep{"),
        "tables_in_tex": latex.count(r"\begin{table}"),
    }
    (OUT_DIR / "21_manuscript_build_report.json").write_text(
        json.dumps(report, indent=2, ensure_ascii=False) + "\n",
        encoding="utf-8",
    )
    print(json.dumps(report))


if __name__ == "__main__":
    main()
