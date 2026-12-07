import csv
import json
import re
from pathlib import Path

import paper_content as pc

ROOT = Path(__file__).resolve().parents[1]
RESULTS = ROOT / "results"
NARRATIVE = RESULTS / "21_narrative"
PRISMA = RESULTS / "19_prisma"
MANUSCRIPTS = ROOT / "manuscripts"
SURVEY = ROOT.parent / "survey"

RESULTS_TEX = NARRATIVE / "21_results_discussion.tex"
BIBLIOGRAPHY = NARRATIVE / "21_bibliography.bib"
ID_MAP = NARRATIVE / "21_id_to_bibkey.csv"
UNIFIED = RESULTS / "fulltext-triage" / "17_unified_triage_extraction.csv"
EXCLUSIONS = PRISMA / "19_title_abstract_exclusion_reasons.csv"
OUT_TEX = MANUSCRIPTS / "elsevier_survey.tex"
OUT_REPORT = MANUSCRIPTS / "23_manuscript_build_report.json"

TITLE = pc.TITLE
ABSTRACT = pc.ABSTRACT
HIGHLIGHTS = pc.HIGHLIGHTS
KEYWORDS = pc.KEYWORDS

MANUSCRIPT_TEMPLATE = r"""\documentclass[preprint,12pt,authoryear]{elsarticle}

\usepackage{amssymb}
\usepackage{amsmath}
\usepackage{array}
\usepackage{booktabs}
\usepackage{graphicx}
\usepackage{longtable}
\usepackage{hyperref}
\usepackage{url}

\graphicspath{{../results/19_prisma/}}

\journal{Information Systems}

\begin{document}

\begin{frontmatter}

\title{__TITLE__}

\author[inst1]{TODO: Author Name\corref{cor1}}
\ead{TODO: corresponding.author@example.org}
\cortext[cor1]{TODO: corresponding author name and email}

\affiliation[inst1]{organization={TODO: institution / department},
            addressline={TODO: street address},
            city={TODO: city},
            postcode={TODO: postcode},
            state={TODO: state or region},
            country={TODO: country}}

\begin{abstract}
__ABSTRACT__
\end{abstract}

\begin{highlights}
__HIGHLIGHTS__
\end{highlights}

\begin{keyword}
__KEYWORDS__
\end{keyword}

\end{frontmatter}

\section{Introduction}
\label{sec:introduction}

__INTRODUCTION__

\section{Related Work}
\label{sec:related-work}

__RELATED_WORK__

\section{Research Design}
\label{sec:research-design}
\label{sec:method}

__RESEARCH_DESIGN_INTRO__

__RESEARCH_OBJECTIVES__

__LITERATURE_SEARCH__

__SEARCH_STRINGS_TABLE__

\subsection{Eligibility criteria}\label{sec:eligibility}

__ELIGIBILITY_PROCEDURE__

__ELIGIBILITY_TABLE__

__SELECTION_PROCEDURE__

__SELECTION_STAGES_TABLE__

__RESEARCH_DESIGN_FIGURE__

__CLASSIFICATION_PROCEDURE__

__EXTRACTION_FORM_TABLE__

__FINDINGS__

\section{Discussion}
\label{sec:discussion}

__ANSWERING_RQS__

__RESEARCH_AGENDA__

__RELATED_SURVEYS__

\subsection{Threats to validity}\label{sec:threats}

__THREATS__

\section{Conclusions}
\label{sec:conclusions}

__CONCLUSIONS__

\appendix

\section{PRISMA title and abstract exclusion reasons}
\label{app:exclusions}

\begin{table}[htbp]
\centering
\caption{Audited exclusion buckets after title and abstract screening.}
\label{tab:exclusions}
\begin{tabular}{lr}
\toprule
Bucket & Count \\
\midrule
__EXCLUSION_ROWS__
\bottomrule
\end{tabular}
\end{table}

\section{Legacy C05 identifier mapping}
\label{app:c05}

\begin{longtable}{@{}lll@{}}
\caption{Mapping from legacy C05 identifiers to curated BibTeX keys.}
\label{tab:c05}\\
\toprule
Legacy ID & BibTeX key & Title \\
\midrule
\endfirsthead
\toprule
Legacy ID & BibTeX key & Title \\
\midrule
\endhead
\bottomrule
\endfoot
__C05_ROWS__
\end{longtable}

\section{Declarations}
\label{app:declarations}

\textbf{TODO: Funding statement.}

\textbf{TODO: Competing interests statement.}

\textbf{TODO: Data availability statement pointing to the research/ audit trail.}

\bibliographystyle{elsarticle-harv}
\bibliography{../results/21_narrative/21_bibliography}

\end{document}
"""

CAS_MAIN = r"""\documentclass[a4paper,fleqn]{cas-sc}

\input{preamble}

\begin{document}
\let\WriteBookmarks\relax
\def\floatpagepagefraction{1}
\def\textpagefraction{.001}

\input{frontmatter/metadata}
\input{frontmatter/abstract}
\input{frontmatter/highlights}
\input{frontmatter/keywords}

\maketitle

\inputchapter{1_introduction}
\inputchapter{2_background}
\inputchapter{3_research_design}
\inputchapter{4_findings}
\inputchapter{5_discussion}
\inputchapter{6_conclusions}

\input{backmatter/declarations}

\appendix
\input{backmatter/appendix}

\bibliographystyle{elsarticle-num-names}
\bibliography{references}

\end{document}
"""

CAS_METADATA = r"""\shorttitle{Large Language Models in Process Mining}
\shortauthors{TODO: Author Name et al.}

\title[mode=title]{__TITLE__}

\author[1]{TODO: Author Name}[orcid=0000-0000-0000-0000]
\cormark[1]
\ead{TODO: corresponding.author@example.org}

\affiliation[1]{organization={TODO: institution / department},
            city={TODO: city},
            state={TODO: state or region},
            country={TODO: country}}

\cortext[1]{Corresponding author}
"""


def latex_escape(value: str) -> str:
    return (
        value.replace("\\", "\\textbackslash{}")
        .replace("&", "\\&")
        .replace("%", "\\%")
        .replace("$", "\\$")
        .replace("#", "\\#")
        .replace("_", "\\_")
        .replace("{", "\\{")
        .replace("}", "\\}")
        .replace("~", "\\textasciitilde{}")
        .replace("^", "\\textasciicircum{}")
    )


def word_count(text: str) -> int:
    return len(re.findall(r"\b[\w'-]+\b", re.sub(r"\\[A-Za-z]+", " ", text)))


def load_exclusion_rows() -> list[tuple[str, int]]:
    with EXCLUSIONS.open(newline="", encoding="utf-8-sig") as handle:
        reader = csv.DictReader(handle)
        counts: dict[str, int] = {}
        for row in reader:
            bucket = (row.get("Bucket") or "Other/out of scope").strip()
            counts[bucket] = counts.get(bucket, 0) + 1
    return sorted(counts.items())


def load_c05_rows() -> list[dict[str, str]]:
    with ID_MAP.open(newline="", encoding="utf-8-sig") as handle:
        keys = {
            row["Paper_ID"]: row["BibTeX_Key"]
            for row in csv.DictReader(handle)
            if row["Paper_ID"].startswith("C05")
        }
    with UNIFIED.open(newline="", encoding="utf-8-sig") as handle:
        rows = [
            {
                "Paper_ID": row["Paper_ID"],
                "BibTeX_Key": keys.get(row["Paper_ID"], "not in draft bibliography"),
                "Title": row["Title"],
            }
            for row in csv.DictReader(handle)
            if row["Paper_ID"].startswith("C05")
        ]
    return sorted(rows, key=lambda row: row["Paper_ID"])


def bibliography_keys(text: str) -> set[str]:
    return set(re.findall(r"@\w+\{([^,]+),", text))


def citation_keys(texts: list[str]) -> set[str]:
    keys: set[str] = set()
    for text in texts:
        keys |= set(re.findall(r"\\citep\{([^}]+)\}", text))
        keys |= set(re.findall(r"\\citet\{([^}]+)\}", text))
    return keys


def merge_bibliography() -> str:
    text = BIBLIOGRAPHY.read_text(encoding="utf-8").rstrip()
    keys = bibliography_keys(text)
    blocks = [block.strip() for block in pc.SURVEY_BIB_ENTRIES.strip().split("\n\n")]
    missing = [
        block
        for block in blocks
        if next(iter(bibliography_keys(block)), "") not in keys
    ]
    if missing:
        text += "\n\n" + "\n\n".join(missing)
    BIBLIOGRAPHY.write_text(text + "\n", encoding="utf-8")
    return text + "\n"


def write(path: Path, content: str) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(content.rstrip() + "\n", encoding="utf-8")


def build_findings() -> str:
    sections = pc.load_results_sections()
    keys = [
        "Corpus evolution and documented PM use cases (RQ1)",
        "Taxonomy of LLM--PM integrations (RQ2)",
        "Evaluation strategies and measurement (RQ3)",
        "Reported challenges and reliability concerns (RQ4)",
    ]
    blocks = [
        f"\\subsection{{{key}}}\n\n{sections[key]}" for key in keys
    ]
    return "\n\n".join(blocks)


def render_elsarticle(
    findings: str,
    exclusion_tex: str,
    c05_tex: str,
) -> str:
    replacements = {
        "__TITLE__": latex_escape(TITLE),
        "__ABSTRACT__": ABSTRACT,
        "__HIGHLIGHTS__": "\n".join(
            "\\item " + latex_escape(highlight) for highlight in HIGHLIGHTS
        ),
        "__KEYWORDS__": " \\sep ".join(latex_escape(keyword) for keyword in KEYWORDS),
        "__INTRODUCTION__": "\n\n".join(pc.INTRO_PARAGRAPHS + [pc.INTRO_OUTLINE]),
        "__RELATED_WORK__": pc.RELATED_WORK,
        "__RESEARCH_DESIGN_INTRO__": pc.RESEARCH_DESIGN_INTRO,
        "__RESEARCH_OBJECTIVES__": pc.RESEARCH_OBJECTIVES,
        "__LITERATURE_SEARCH__": pc.LITERATURE_SEARCH,
        "__SEARCH_STRINGS_TABLE__": pc.SEARCH_STRINGS_TABLE,
        "__ELIGIBILITY_PROCEDURE__": pc.ELIGIBILITY_PROCEDURE,
        "__ELIGIBILITY_TABLE__": pc.ELIGIBILITY_TABLE,
        "__SELECTION_PROCEDURE__": pc.SELECTION_PROCEDURE,
        "__SELECTION_STAGES_TABLE__": pc.SELECTION_STAGES_TABLE,
        "__RESEARCH_DESIGN_FIGURE__": pc.RESEARCH_DESIGN_FIGURE,
        "__CLASSIFICATION_PROCEDURE__": pc.CLASSIFICATION_PROCEDURE,
        "__EXTRACTION_FORM_TABLE__": pc.EXTRACTION_FORM_TABLE,
        "__FINDINGS__": "\\section{Findings}\n\\label{sec:findings}\n\n" + findings,
        "__ANSWERING_RQS__": pc.ANSWERING_RQS,
        "__RESEARCH_AGENDA__": pc.RESEARCH_AGENDA,
        "__RELATED_SURVEYS__": pc.RELATED_SURVEYS,
        "__THREATS__": pc.load_section("Threats to validity"),
        "__CONCLUSIONS__": pc.CONCLUSIONS,
        "__EXCLUSION_ROWS__": exclusion_tex,
        "__C05_ROWS__": c05_tex,
    }
    manuscript = MANUSCRIPT_TEMPLATE
    for placeholder, value in replacements.items():
        manuscript = manuscript.replace(placeholder, value)
    return (
        manuscript.replace("[pos=t]", "[t]")
        .replace("{@{}LRRRRR@{}}", "{@{}lrrrrr@{}}")
    )


def render_cas(
    findings: str,
    bib_text: str,
    exclusion_tex: str,
    c05_tex: str,
) -> list[tuple[str, str]]:
    sections = pc.load_results_sections()
    files: list[tuple[str, str]] = [
        ("main.tex", CAS_MAIN),
        ("frontmatter/metadata.tex", CAS_METADATA.replace("__TITLE__", latex_escape(TITLE))),
        (
            "frontmatter/abstract.tex",
            "\\begin{abstract}\n" + ABSTRACT + "\n\\end{abstract}",
        ),
        (
            "frontmatter/highlights.tex",
            "\\begin{highlights}\n"
            + "\n".join(
                "\\item " + latex_escape(highlight) for highlight in HIGHLIGHTS
            )
            + "\n\\end{highlights}",
        ),
        (
            "frontmatter/keywords.tex",
            "\\begin{keywords}\n"
            + " \\sep ".join(latex_escape(keyword) for keyword in KEYWORDS)
            + "\n\\end{keywords}",
        ),
        (
            "chapters/1_introduction/chapter.tex",
            "\\chapterdir{chapters/1_introduction}\n"
            "\\section{Introduction}\\label{sec:introduction}\n\n"
            "\\inputsection{1_context}\n"
            "\\inputsection{2_problem}\n"
            "\\inputsection{3_contributions}\n"
            "\\inputsection{4_outline}",
        ),
        ("chapters/1_introduction/1_context.tex", pc.INTRO_PARAGRAPHS[0]),
        (
            "chapters/1_introduction/2_problem.tex",
            "\n\n".join(pc.INTRO_PARAGRAPHS[1:3]),
        ),
        ("chapters/1_introduction/3_contributions.tex", pc.INTRO_PARAGRAPHS[3]),
        ("chapters/1_introduction/4_outline.tex", pc.INTRO_OUTLINE),
        (
            "chapters/3_research_design/chapter.tex",
            "\\chapterdir{chapters/3_research_design}\n"
            "\\section{Research design}\\label{sec:research-design}\n\n"
            + pc.RESEARCH_DESIGN_INTRO
            + "\n\n\\inputsection{1_research_objectives}\n"
            "\\inputsection{2_literature_search}\n"
            "\\inputsection{3_selection_procedure}\n"
            "\\inputsection{4_classification_procedure}",
        ),
        (
            "chapters/3_research_design/1_research_objectives.tex",
            pc.RESEARCH_OBJECTIVES,
        ),
        (
            "chapters/3_research_design/2_literature_search.tex",
            pc.LITERATURE_SEARCH + "\n\n\\inputtable{search_strings}",
        ),
        (
            "chapters/3_research_design/3_selection_procedure.tex",
            "\\subsection{Eligibility criteria}\\label{sec:eligibility}\n\n"
            + pc.ELIGIBILITY_PROCEDURE
            + "\n\n"
            + pc.ELIGIBILITY_TABLE
            + "\n\n"
            + pc.SELECTION_PROCEDURE
            + "\n\n\\inputtable{selection_stages}\n\n\\inputfigure{selection_flow}",
        ),
        (
            "chapters/3_research_design/4_classification_procedure.tex",
            pc.CLASSIFICATION_PROCEDURE + "\n\n\\inputtable{extraction_form}",
        ),
        (
            "chapters/3_research_design/tables/search_strings.tex",
            pc.SEARCH_STRINGS_TABLE,
        ),
        (
            "chapters/3_research_design/tables/eligibility.tex",
            pc.ELIGIBILITY_TABLE,
        ),
        (
            "chapters/3_research_design/tables/selection_stages.tex",
            pc.SELECTION_STAGES_TABLE,
        ),
        (
            "chapters/3_research_design/tables/extraction_form.tex",
            pc.EXTRACTION_FORM_TABLE,
        ),
        (
            "chapters/3_research_design/images/prisma_diagram.tex",
            pc.PRISMA_DIAGRAM,
        ),
        (
            "chapters/3_research_design/images/selection_flow.tex",
            "\\begin{figure}[pos=t]\n"
            "  \\centering\n"
            "  \\resizebox{\\linewidth}{!}{\\includegraphics{../research/results/19_prisma/19_prisma_flow.pdf}}\n"
            "  \\caption{PRISMA 2020 flow diagram of the search and selection process.}"
            "\\label{fig:prisma}\n"
            "\\end{figure}",
        ),
        (
            "chapters/4_findings/chapter.tex",
            "\\chapterdir{chapters/4_findings}\n"
            "\\section{Findings}\\label{sec:findings}\n\n"
            "\\inputsection{1_overview}\n"
            "\\inputsection{2_category_a}\n"
            "\\inputsection{3_evaluation}\n"
            "\\inputsection{4_challenges}",
        ),
        (
            "chapters/4_findings/1_overview.tex",
            sections["Corpus evolution and documented PM use cases (RQ1)"],
        ),
        (
            "chapters/4_findings/2_category_a.tex",
            sections["Taxonomy of LLM--PM integrations (RQ2)"],
        ),
        (
            "chapters/4_findings/3_evaluation.tex",
            sections["Evaluation strategies and measurement (RQ3)"],
        ),
        (
            "chapters/4_findings/4_challenges.tex",
            sections["Reported challenges and reliability concerns (RQ4)"],
        ),
        (
            "chapters/5_discussion/chapter.tex",
            "\\chapterdir{chapters/5_discussion}\n"
            "\\section{Discussion}\\label{sec:discussion}\n\n"
            "\\inputsection{1_answering_rqs}\n"
            "\\inputsection{2_research_agenda}\n"
            "\\inputsection{3_related_surveys}\n"
            "\\inputsection{4_threats_to_validity}",
        ),
        ("chapters/5_discussion/1_answering_rqs.tex", pc.ANSWERING_RQS),
        ("chapters/5_discussion/2_research_agenda.tex", pc.RESEARCH_AGENDA),
        ("chapters/5_discussion/3_related_surveys.tex", pc.RELATED_SURVEYS),
        (
            "chapters/5_discussion/4_threats_to_validity.tex",
            "\\subsection{Threats to validity}\\label{sec:threats}\n\n"
            + pc.load_section("Threats to validity"),
        ),
        (
            "chapters/6_conclusions/chapter.tex",
            "\\chapterdir{chapters/6_conclusions}\n"
            "\\section{Conclusions}\\label{sec:conclusions}\n\n"
            "\\inputsection{1_conclusions}",
        ),
        ("chapters/6_conclusions/1_conclusions.tex", pc.CONCLUSIONS),
        (
            "backmatter/appendix.tex",
            "\\section{PRISMA title and abstract exclusion reasons}\n"
            "\\label{app:exclusions}\n\n"
            "\\begin{table}[pos=t]\n"
            "\\centering\n"
            "\\caption{Audited exclusion buckets after title and abstract screening.}\n"
            "\\label{tab:exclusions}\n"
            "\\begin{tabular}{lr}\n"
            "\\toprule\n"
            "Bucket & Count \\\\\n"
            "\\midrule\n"
            + exclusion_tex
            + "\n\\bottomrule\n"
            "\\end{tabular}\n"
            "\\end{table}\n\n"
            "\\section{Legacy C05 identifier mapping}\n"
            "\\label{app:c05}\n\n"
            "\\begin{longtable}{@{}lll@{}}\n"
            "\\caption{Mapping from legacy C05 identifiers to curated BibTeX keys.}\n"
            "\\label{tab:c05}\\\\\n"
            "\\toprule\n"
            "Legacy ID & BibTeX key & Title \\\\\n"
            "\\midrule\n"
            "\\endfirsthead\n"
            "\\toprule\n"
            "Legacy ID & BibTeX key & Title \\\\\n"
            "\\midrule\n"
            "\\endhead\n"
            "\\bottomrule\n"
            "\\endfoot\n"
            + c05_tex
            + "\n\\end{longtable}\n\n"
            "\\section{Declarations}\n"
            "\\label{app:declarations}\n\n"
            "\\textbf{TODO: Funding statement.}\n\n"
            "\\textbf{TODO: Competing interests statement.}\n\n"
            "\\textbf{TODO: Data availability statement pointing to the research/ audit trail.}",
        ),
        ("references.bib", bib_text),
    ]
    return files


def main() -> None:
    MANUSCRIPTS.mkdir(parents=True, exist_ok=True)

    bib_text = merge_bibliography()
    findings = build_findings()
    exclusion_rows = load_exclusion_rows()
    exclusion_tex = "\n".join(
        f"{latex_escape(bucket)} & {count} \\\\" for bucket, count in exclusion_rows
    )
    c05_rows = load_c05_rows()
    c05_tex = "\n".join(
        "{} & {} & {} \\\\".format(
            latex_escape(row["Paper_ID"]),
            latex_escape(row["BibTeX_Key"]),
            latex_escape(row["Title"][:110]),
        )
        for row in c05_rows
    )

    manuscript = render_elsarticle(findings, exclusion_tex, c05_tex)
    write(OUT_TEX, manuscript)
    cas_files = render_cas(findings, bib_text, exclusion_tex, c05_tex)
    for relative_path, content in cas_files:
        write(SURVEY / relative_path, content)

    all_texts = [manuscript] + [content for _, content in cas_files]
    used_keys = citation_keys(all_texts)
    keys = bibliography_keys(bib_text)
    missing_keys = sorted(used_keys - keys)
    if missing_keys:
        raise RuntimeError(f"Citations missing from bibliography: {missing_keys}")

    abstract_words = word_count(ABSTRACT)
    highlight_lengths = [len(highlight) for highlight in HIGHLIGHTS]
    if not 150 <= abstract_words <= 250:
        raise RuntimeError(f"Abstract word count out of range: {abstract_words}")
    if any(length > 85 for length in highlight_lengths):
        raise RuntimeError(f"Highlight longer than 85 characters: {highlight_lengths}")

    pipe_table_lines = [
        index + 1
        for index, line in enumerate(manuscript.splitlines())
        if line.startswith("|") and line.endswith("|")
    ]
    if pipe_table_lines:
        raise RuntimeError(f"Markdown pipe tables remain at lines: {pipe_table_lines}")

    report = {
        "title": TITLE,
        "formats": ["elsarticle", "cas"],
        "manuscript": str(OUT_TEX.relative_to(ROOT)),
        "cas_manuscript": "survey/main.tex",
        "bibliography": str(BIBLIOGRAPHY.relative_to(ROOT)),
        "prisma_figure": str((PRISMA / "19_prisma_flow.pdf").relative_to(ROOT)),
        "abstract_words": abstract_words,
        "highlight_lengths": highlight_lengths,
        "keywords": len(KEYWORDS),
        "citation_keys_used": len(used_keys),
        "bibliography_keys": len(keys),
        "missing_citation_keys": missing_keys,
        "findings_sections": 4,
        "cas_files_written": len(cas_files),
        "exclusion_buckets": dict(exclusion_rows),
        "c05_mapping_rows": len(c05_rows),
        "pipe_table_lines": pipe_table_lines,
        "author_placeholders": True,
        "related_work_placeholder": True,
        "elsarticle_compile": "external build required; see research/docs/5-full-text-triage.md",
        "cas_compile": "external build required; see research/docs/2-PRISMA_next_steps.md",
    }
    OUT_REPORT.write_text(json.dumps(report, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    print(json.dumps(report, indent=2, ensure_ascii=False))


if __name__ == "__main__":
    main()
