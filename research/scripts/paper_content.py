import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
RESULTS_TEX = ROOT / "results" / "21_narrative" / "21_results_discussion.tex"

TITLE = "Large Language Models in Process Mining: A Systematic Review, Taxonomy and Research Agenda"

ABSTRACT = r"""Process mining has traditionally relied on structured event logs and deterministic algorithms for discovery, conformance checking and enhancement. Large language models (LLMs) introduce natural-language interaction, semantic interpretation and generative support for these tasks, creating new possibilities across the process-mining lifecycle. Yet the emerging literature is dispersed, prototype-heavy and often framed around autonomous analytics narratives that understate reliability, traceability and privacy risks. This survey synthesizes research at the intersection of LLMs and process mining and addresses four questions: how the field has evolved and which use cases dominate; how integrations can be organized into a taxonomy; how proposals are evaluated; and which open challenges constrain reliable adoption. Following Kitchenham and Charters and reporting the search and selection according to PRISMA 2020, we searched six databases on 6 September 2026, covering 2022--2026 with one online-first 2027 volume label. From 353 identified records, 97 studies were included after deduplication, screening and full-text assessment. The corpus is recent, with 92 studies from 2024 onward, and concentrates on Discovery, Conformance, log extraction/enrichment, reporting and performance tasks. A seven-dimensional taxonomy captures task, role, grounding, deployment, evaluation, architecture and artifact choices; the dominant profile is artifact-grounded, prototype-stage and prompt-centric. Evaluation is broad in surface form but fragmented in metrics, baselines and machine-readable reporting. The main contribution is a challenge-driven agenda spanning hallucination, privacy, domain validation, evaluation standards, latency/cost and traceability, assessed jointly as design trade-offs rather than as isolated fixes."""

HIGHLIGHTS = [
    "Systematic review of 97 studies on LLMs in process mining (2022-2026)",
    "Seven-dimensional taxonomy of tasks, roles, grounding and architectures",
    "Artifact grounding is common; auditable and verified designs are rarer",
    "Evaluation is broad but fragmented, with weak cross-paper comparability",
    "Research agenda links hallucination, privacy, cost and validation gaps",
]

KEYWORDS = [
    "Large language models",
    "Process mining",
    "Event logs",
    "Systematic literature review",
    "Taxonomy",
    "Process discovery",
    "Conformance checking",
    "Reliability and privacy",
]

INTRO_PARAGRAPHS = [
    r"""Surveys in this journal typically open by motivating the domain before stating the gap~\citep{yeshchenko2024survey}. Process mining has traditionally relied on structured event logs and deterministic algorithms for discovery, conformance checking and enhancement. Recent advances in large language models (LLMs) create new possibilities for natural-language interaction, semantic interpretation and decision support across the process-mining lifecycle. These capabilities are especially attractive where process knowledge is trapped in unstructured text, where analysts need conversational access to process models, or where event-log artifacts must be interpreted alongside domain documentation.""",
    r"""The emerging literature also carries a stronger narrative: LLMs are sometimes treated as autonomous analytical engines capable of replacing classical process-mining tools. That framing is premature. Reported risks include hallucinated metrics, weak evidence traceability and privacy exposure when sensitive logs are sent to external services. The central question is therefore not whether LLMs can be applied to process-mining tasks, but how demonstrations can become verified, comparable and operationally robust systems.""",
    r"""This problem is scientifically relevant because the literature is small, dispersed and highly experimental. Without a consolidated map, it is difficult to distinguish durable design patterns from isolated prototypes, to compare evaluation practices, or to identify which barriers actually prevent reliable adoption in information systems. Addressing that gap also clarifies where the field needs shared benchmarks, reporting standards and architectural controls.""",
    r"""This article pursues four research questions. RQ1 asks how research on LLMs in process mining has evolved and which use cases dominate. RQ2 asks: Which taxonomy can map the field, considering the process mining tasks, the artefacts used, the roles played by the LLM and the integration architectures? RQ3 asks: Which strategies, metrics and benchmarks are used to evaluate the correctness, usefulness and performance of these hybrid systems? RQ4 asks: Which open challenges remain for the reliability, validation, privacy and practical adoption of LLM-assisted process mining? Open challenges are treated as a central contribution rather than an afterthought.""",
]

INTRO_OUTLINE = r"""Section~\ref{sec:research-design} describes the research design and audit trail. Section~\ref{sec:findings} reports the findings, Section~\ref{sec:discussion} discusses the results and threats to validity, and Section~\ref{sec:conclusions} concludes the article with a six-item research agenda centered on trade-offs among verification, privacy, scalability and evaluation quality."""

RELATED_WORK = r"""\textbf{TODO: Related Work deferred by decision. Insert a substantiated positioning after prior LLM--process-mining surveys and adjacent process-mining surveys have been inspected. Do not claim novelty, priority or comprehensive coverage until those comparisons are evidence-backed.}"""

RESEARCH_DESIGN_INTRO = r"""This survey follows the guidelines for systematic literature reviews by \citet{kitchenham2007guidelines}: we formulated research questions, searched bibliographic databases with predefined strings, selected studies against explicit eligibility criteria and extracted data with a predefined form. The reporting of the search and selection follows the PRISMA~2020 statement~\citep{page2021prisma}. We adopt the PRISMA items that concern information sources, search strategy, eligibility criteria and study selection; the items on risk of bias, certainty of evidence and meta-analysis do not apply to a survey of this kind. Section~\ref{sec:research-objectives} states the research questions, Section~\ref{sec:literature-search} describes the search, Section~\ref{sec:selection} the selection of studies and Section~\ref{sec:classification} the data extraction and classification."""

RESEARCH_OBJECTIVES = r"""\subsection{Research objectives}\label{sec:research-objectives}

An objective of this survey is to organise the emerging literature on the application of LLMs to process mining, to consolidate a taxonomy of the existing approaches, to map how these approaches are evaluated and to expose the open challenges that prevent their reliable adoption in information systems. We address four research questions:

\begin{description}
\item[RQ1.] How has research on LLMs in process mining evolved, and which use cases dominate?
\item[RQ2.] Which taxonomy can map the field, considering the process mining tasks, the artefacts used, the roles played by the LLM and the integration architectures?
\item[RQ3.] Which strategies, metrics and benchmarks are used to evaluate the correctness, usefulness and performance of these hybrid systems?
\item[RQ4.] Which open challenges remain for the reliability, validation, privacy and practical adoption of LLM-assisted process mining?
\end{description}"""

LITERATURE_SEARCH = r"""\subsection{Literature search}\label{sec:literature-search}

The search covered six bibliographic sources: Scopus, Web of Science, IEEE Xplore, ACM Digital Library, Springer Nature Link and arXiv. All searches were executed on 6 September 2026. The conceptual search combines process-mining terms with LLM and generative-AI terms. The period was restricted to 2022--2026; one included record carries an online-first 2027 volume label and is retained because it was available within the review period. Journal articles, conference papers and preprints were eligible where the platform supported such filters. English-language filtering was applied where available; ACM and arXiv do not provide a language filter.

The six exports yielded 353 records: Scopus 159, Web of Science 70, IEEE Xplore 51, ACM Digital Library 9, Springer Nature 16 and arXiv 48. Table~\ref{tab:search-strings} reports the search fields, filters and per-source counts. Semantic and term-based relevance assessments were used later to organize reading, not to exclude records. Sentence embeddings~\citep{reimers2019sentencebert} supported this organization step; all inclusion and exclusion decisions were made during title/abstract and full-text triage with recorded reasons."""

SEARCH_STRINGS_TABLE = r"""\begin{table}[pos=t]
\caption{Search strings, fields, filters and records retrieved per source. All searches were executed on 6 September 2026. Concept blocks are defined below the table.}\label{tab:search-strings}
\footnotesize
\begin{tabular*}{\linewidth}{@{\extracolsep{\fill}}>{\raggedright\arraybackslash}p{0.16\linewidth}>{\raggedright\arraybackslash}p{0.15\linewidth}>{\raggedright\arraybackslash}p{0.13\linewidth}>{\raggedright\arraybackslash}p{0.37\linewidth}r@{}}
\toprule
Source & Search field & String & Filters & Records \\
\midrule
Scopus & Title, abstract, keywords & $A_S$ AND $B_S$ & 2022--2026; article or conference paper; English & 159 \\
Web of Science & Topic & $A_S$ AND $B_S$ & 2022--2026; article or proceedings paper; English & 70 \\
IEEE Xplore & All metadata & $A_S$ AND $B_S$ & 2022--2026; journals or conferences; English & 51 \\
ACM Digital Library & Title, abstract, keywords & $A_S$ AND $B_S$ & 2022--2026; research article or proceeding; full-text collection & 9 \\
Springer Nature Link & Full text & $A_S$ AND $B_S$ & 2022--2026; article or conference paper; English & 16 \\
arXiv & Title, abstract & $A_S$ AND $B_S$ & 2022--2026; submitted date; preprints & 48 \\
\midrule
Total & & & & 353 \\
\bottomrule
\multicolumn{5}{@{}p{\linewidth}@{}}{\rule{0pt}{2.5ex}%
$A_S$: ``process mining'' OR ``process discovery'' OR ``conformance checking''.\newline
$B_S$: ``large language model'' OR ``LLM'' OR ``ChatGPT'' OR ``GPT'' OR ``GPT-5'' OR ``GPT-4'' OR ``GPT-3'' OR ``foundation model''.}\\
\end{tabular*}
\end{table}"""

ELIGIBILITY_PROCEDURE = r"""EC1, EC2 and EC4 are largely enforced by the search: the strings require terms from both concept blocks, and the filters restrict language and document type. Three definitions guided the remaining decisions. First, we regard as an LLM any pre-trained transformer language model: an encoder such as BERT, a generative model such as GPT, or a multimodal vision-language model. The term foundation model is retained in the search strings because LLMs are often described as such. Foundation models trained on non-linguistic data, such as time series, do not meet IC1. Second, a study that uses process mining to analyse LLMs, for instance by mining the execution traces of LLM agents, does not apply an LLM to a process mining task and fails IC2. The same holds for process modelling or business process management studies without an analytical process mining task. Third, a study may be described in several reports, such as a conference paper and its extended version. We count such a study once and extract data from its most complete report (EC6)."""

ELIGIBILITY_TABLE = r"""\begin{table}[pos=t]
\caption{Eligibility criteria. A study is included when it meets all inclusion criteria (IC) and none of the exclusion criteria (EC).}\label{tab:eligibility}
\footnotesize
\begin{tabular*}{\linewidth}{@{\extracolsep{\fill}}p{0.06\linewidth}>{\raggedright\arraybackslash}p{0.90\linewidth}@{}}
\toprule
ID & Criterion \\
\midrule
IC1 & The study explicitly combines LLMs with process mining. \\
IC2 & The study applies LLMs to an analytical process mining task, such as process discovery, conformance checking, predictive monitoring, performance analysis or process reporting. \\
IC3 & The study is published in an academic venue (journal or conference proceedings) or in a recognised preprint repository (arXiv). \\
IC4 & The study was published or indexed between 2022 and 2026; one online-first 2027 volume label is retained as an exception. \\
\midrule
EC1 & The study uses classical natural language processing without a process mining, LLM or generative AI component. \\
EC2 & The study addresses traditional process automation or process mining without foundation models or LLMs. \\
EC3 & The document is not a full primary research article: short abstracts, editorials, technical reports, theses, dissertations, books, book chapters and secondary studies. \\
EC4 & The study is not written in English. \\
EC5 & The study lacks the methodological detail needed for comparative data extraction. \\
EC6 & The report duplicates, or is less complete than, another report of an included study. The most complete report is kept; when the content is equivalent, the peer-reviewed report is preferred. \\
\bottomrule
\end{tabular*}
\end{table}"""

SELECTION_PROCEDURE = r"""\subsection{Selection procedure}\label{sec:selection}

Records were unified by exact DOI and fuzzy title matching at a 90\% threshold, merging arXiv versions with published versions where applicable. Deduplication removed 149 records, leaving 204. Four book chapters were removed under EC3, leaving 200 records for title and abstract screening.

\paragraph{Screening.} The 200 records were screened against the eligibility criteria on title, abstract and keywords. To organise this step, the pipeline computed two relevance signals, neither of which excluded any record. The first is term-based: a record had to contain at least one term of each concept block in its title, keywords or abstract. The second is semantic: the highest cosine similarity between the embedding of the record (all-MiniLM-L6-v2, Sentence-BERT~\citep{reimers2019sentencebert}) and a set of sentences describing the survey theme, with a threshold of 0.5. Crossing the two signals splits the records into four subsets, which were screened in turn: both signals positive (138 records); term-based signal only (50 records); semantic signal only (1 record); neither signal (11 records). Each record received one of three decisions: approved for full-text assessment, undecided, or excluded with the criterion that motivated the exclusion. The resulting decisions were 84 approved, 47 undecided and 69 excluded. The automated signals agreed only partly with the human decisions: of the 11 records with neither signal, 10 were excluded and none was approved; of the 138 records with both signals, 29 were excluded. The 47 undecided records were retained for full-text retrieval rather than resolved in a completed second screening round. \textbf{TODO: Descrever os revisores: quantos, se a triagem foi independente ou em par, e como as diverg\^{e}ncias foram resolvidas (as abas se chamam ``Revis\~{a}o Pareada'').}

\paragraph{Full-text retrieval and assessment.} We sought the full text of every record retained after screening, that is, all 84 approved and 47 undecided reports. Full texts were obtained through institutional access and through open-access copies located via Unpaywall, Semantic Scholar and OpenAlex, supplemented by manual downloads. Each retrieved report was then read in full against the eligibility criteria. Of the 131 reports sought, 33 could not be retrieved and were recorded as unavailable rather than as eligibility failures. The remaining 98 full texts were assessed; one report was excluded after full-text reading because it studied an event-log-native model rather than an LLM applied to a process mining task, yielding 97 included studies. \textbf{TODO: Confirmar as fontes de texto completo, incluindo o download manual pelos pesquisadores.}

\paragraph{Results.} Figure~\ref{fig:prisma} shows the selection flow and Table~\ref{tab:selection-stages} breaks it down by source. At screening, 69 records were excluded: 23 did not explicitly combine LLMs with process mining (IC1); 4 did not include an LLM or generative component (IC1); 16 used process mining to analyse LLMs or LLM-based agents rather than applying an LLM to a process mining task (IC2); 26 were out of scope for other reasons (EC3/EC5/EC6). Four book chapters had already been removed under EC3 before screening. Of the 131 reports sought, 33 were unavailable, and 98 were assessed in full text. One was excluded after full-text reading as not an LLM--process-mining integration. The review thus includes 97 studies.

\paragraph{Amendments to the protocol.} The protocol was refined during the review, and the criteria in Table~\ref{tab:eligibility} are the refined ones. EC3 was extended to secondary studies and book chapters; EC6 originally covered only preprints of articles with a final accepted version and now covers any duplicate or less complete report; the definition of LLM given above was made explicit after a screening decision on a time-series foundation model. ScienceDirect, listed in the initial protocol, was not searched separately. \textbf{TODO: Justificar: cobertura das revistas da Elsevier pelo Scopus?} The initial protocol also planned reference and citation snowballing, which was not performed. \textbf{TODO: Decidir se entra como etapa ou como limitação.}"""

SELECTION_STAGES_TABLE = r"""\begin{table}[pos=t]
\caption{Records per selection stage and source. A record indexed by several sources is counted once in each identification cell. Later stages are documented only as audited totals; dashes indicate that no per-source value is reported.}\label{tab:selection-stages}
\begin{tabular*}{\linewidth}{@{}LRRRRR@{}}
\toprule
Source & Identified & Screened & Sought & Included & Only source \\
\midrule
Scopus & 159 & -- & -- & -- & -- \\
Web of Science & 70 & -- & -- & -- & -- \\
IEEE Xplore & 51 & -- & -- & -- & -- \\
ACM Digital Library & 9 & -- & -- & -- & -- \\
Springer Nature & 16 & -- & -- & -- & -- \\
arXiv & 48 & -- & -- & -- & -- \\
\midrule
Total & 353 & 200 & 131 & 97 & -- \\
\bottomrule
\end{tabular*}
\end{table}"""

PRISMA_DIAGRAM = r"""\newcommand{\nScopus}{159}%
\newcommand{\nWoS}{70}%
\newcommand{\nIEEE}{51}%
\newcommand{\nACM}{9}%
\newcommand{\nSpringer}{16}%
\newcommand{\nArxiv}{48}%
\newcommand{\nIdentified}{353}%
\newcommand{\nDuplicates}{149}%
\newcommand{\nRemovedType}{4}%
\newcommand{\nScreened}{200}%
\newcommand{\nExcluded}{69}%
\newcommand{\nNoPM}{23}%
\newcommand{\nNoLLM}{4}%
\newcommand{\nLLMObject}{16}%
\newcommand{\nOther}{26}%
\newcommand{\nSought}{131}%
\newcommand{\nApproved}{84}%
\newcommand{\nUndecided}{47}%
\newcommand{\nNotRetrieved}{33}%
\newcommand{\nAssessed}{98}%
\newcommand{\nExFullText}{1}%
\newcommand{\nIncluded}{97}%
\begin{tikzpicture}[
    node distance=10mm and 9mm,
    box/.style={draw, rectangle, align=left, text width=62mm, inner sep=5pt, font=\footnotesize},
    side/.style={box, text width=84mm},
    arr/.style={-{Latex[length=2mm]}, thick},
    phase/.style={font=\footnotesize\bfseries, rotate=90}]
  \node[box] (id) {\textbf{Records identified from databases}\\ (n = \nIdentified)\\[2pt]
    Scopus (n = \nScopus); Web of Science (n = \nWoS);\\
    IEEE Xplore (n = \nIEEE); ACM DL (n = \nACM);\\
    Springer Nature (n = \nSpringer); arXiv (n = \nArxiv)};
  \node[side, right=of id] (dup) {\textbf{Records removed before screening}\\[2pt]
    Duplicate records (n = \nDuplicates)\\
    Book chapters (EC3, n = \nRemovedType)};
  \node[box, below=of id] (scr) {\textbf{Records screened} (title and abstract)\\ (n = \nScreened)};
  \node[side, anchor=north west] (exc) at ([xshift=9mm]scr.north east) {\textbf{Records excluded} (n = \nExcluded)\\[2pt]
    \textendash{} No process mining component (n = \nNoPM)\\
    \textendash{} No LLM or generative component (n = \nNoLLM)\\
    \textendash{} LLM as object of study rather than PM application (n = \nLLMObject)\\
    \textendash{} Other or out of scope (n = \nOther)};
  \node[box, below=4mm of exc] (sought) {\textbf{Reports sought for retrieval}\\ (n = \nSought)\\[2pt]
    Approved (n = \nApproved); undecided (n = \nUndecided)};
  \node[side, right=of sought] (nr) {\textbf{Reports not retrieved} (n = \nNotRetrieved)};
  \node[box, below=of sought] (ass) {\textbf{Reports assessed for eligibility}\\ (n = \nAssessed)};
  \node[side, right=of ass] (exc2) {\textbf{Reports excluded} (n = \nExFullText)\\[2pt]
    \textendash{} Not an LLM--PM integration after full-text reading};
  \node[box, below=of ass] (inc) {\textbf{Studies included in review} (n = \nIncluded)};
  \draw[arr] (id) -- (scr);
  \draw[arr] (id) -- (dup);
  \draw[arr] (scr.east) -- (scr.east -| exc.west);
  \draw[arr] (scr) -- (sought);
  \draw[arr] (sought) -- (nr);
  \draw[arr] (sought) -- (ass);
  \draw[arr] (ass) -- (exc2);
  \draw[arr] (ass) -- (inc);
  \foreach \ptop/\pbot/\pname in {id/id/Identification, scr/ass/Screening, inc/inc/Included} {
    \draw[fill=gray!15, rounded corners=2pt]
      ([xshift=-11mm, yshift=3.5mm]id.west |- \ptop.north) rectangle ([xshift=-4mm, yshift=-3.5mm]id.west |- \pbot.south);
    \path ([xshift=-7.5mm]id.west |- \ptop.north) -- ([xshift=-7.5mm]id.west |- \pbot.south)
      node[midway, phase] {\pname};
  }
\end{tikzpicture}"""

EXTRACTION_FORM_TABLE = r"""\begin{table}[pos=t]
\caption{Data extraction form and the research question each field supports.}\label{tab:extraction-form}
\footnotesize
\begin{tabular*}{\linewidth}{@{\extracolsep{\fill}}>{\raggedright\arraybackslash}p{0.22\linewidth}>{\raggedright\arraybackslash}p{0.66\linewidth}l@{}}
\toprule
Field & Description & RQ \\
\midrule
Publication year & Supports the temporal analysis & RQ1 \\
Venue type & Conference, journal or preprint & RQ1 \\
Application domain & Industry or domain of the case, e.g. manufacturing, healthcare, software engineering & RQ1 \\
LLM application & Business problem the solution addresses, e.g. conversational process mining, explanation of process models and bottlenecks, conformance or root-cause analysis & RQ1 \\
LLM used & Model and version; proprietary or open & RQ2 \\
Process mining task & Task addressed, e.g. discovery, conformance checking, anomaly detection & RQ2 \\
Role of the LLM & How the model acts in the system, e.g. interpreter of results, natural-language interface, code generator & RQ2 \\
Input artefact & What is given to the LLM, e.g. textual directly-follows graph, JSON, XML or plain text & RQ2 \\
Output artefact & What the LLM produces, e.g. BPMN model, variants, graphs & RQ2 \\
Integration architecture & Prompting only, retrieval-augmented generation, tool calling, agents or symbolic orchestration & RQ2 \\
Level of automation & Decision support or human-in-the-loop & RQ2 \\
Dataset & Public or private; size, for benchmarking & RQ3 \\
Evaluation type & Empirical, human, benchmark, example or LLM-as-a-judge & RQ3 \\
Evaluation metrics & Accuracy, RMSE, precision and recall, fitness or domain-specific measures & RQ3 \\
Grounding & Whether answers are checked against actual process data or domain constraints & RQ3 \\
Privacy and security & How sensitive data in event logs is handled & RQ4 \\
Reproducibility & Availability of source code, prompts, datasets and models & RQ4 \\
Hallucination mitigation & Self-reflection, constraints in the prompt or executable checks & RQ4 \\
Reported limitations & Scale, evaluation bias, computational cost, latency and integration barriers & RQ4 \\
\bottomrule
\end{tabular*}
\end{table}"""

CLASSIFICATION_PROCEDURE = r"""\subsection{Data extraction and classification}\label{sec:classification}

Full texts were read from layout-preserving text extraction; figures were inspected through extracted captions and images, without visual interpretation beyond the available artifacts. Extraction captured bibliographic metadata, process-mining tasks, LLM roles, artifacts, architecture, grounding, domains, datasets, evaluation metrics, baselines, challenges and reliability mechanisms. Table~\ref{tab:extraction-form} maps the extraction fields to the research questions.

The RQ2 taxonomy was adopted from the curated vocabulary after 14 new values were introduced and 68 recodings were applied across 46 included papers. The post-recode state is authoritative; 112 earlier marker strings in the unified extraction are retained only as history. RQ1 and RQ2 are synthesized through descriptive counts over the 97 included studies. RQ3 and RQ4 use evidence-anchored narrative synthesis rather than new heuristic topic coding. No meta-analysis, effect-size aggregation or statistical significance testing was performed."""

RESEARCH_DESIGN_FIGURE = r"""\begin{figure}[htbp]
\centering
\includegraphics[width=0.95\textwidth]{19_prisma_flow.pdf}
\caption{PRISMA 2020 flow of study identification, screening and inclusion.}
\label{fig:prisma}
\end{figure}"""

ANSWERING_RQS = r"""\subsection{Answering the research questions}

RQ1 shows a rapidly expanding and task-diverse literature. Of the 97 included studies, 92 are dated 2024, 2025 or 2026, with activity concentrated on Discovery, Conformance, log extraction/enrichment, reporting and performance tasks.

RQ2 shows that integrations cluster around a seven-dimensional profile: artifact-grounded, prototype-stage and prompt-centric. Tool augmentation, abstraction layers, human-in-the-loop mechanisms and retrieval-augmented generation coexist with prompt-only designs rather than replacing them.

RQ3 shows broad but fragmented evaluation. Case studies, PM metrics, examples and benchmarks are frequent, but metric definitions, baselines and machine-readable results are heterogeneous, and figure evidence is predominantly caption-level.

RQ4 shows that the main barriers arise at the interface between language models, PM artifacts, domain rules, operational constraints and evaluation practice. The resulting research agenda should evaluate fixes jointly because stronger verification, local deployment and expert validation introduce trade-offs with latency, model capability and scalability."""

RESEARCH_AGENDA = r"""\subsection{Research agenda}

The RQ4 evidence supports six actionable agenda items derived from reported challenges and observed mitigation mechanisms. These items should be evaluated jointly rather than as isolated fixes.

\begin{table}[htbp]
\centering
\caption{Research agenda derived from reported challenges and mitigation mechanisms.}
\label{tab:agenda}
\begin{tabular}{@{}p{0.38\textwidth}p{0.55\textwidth}@{}}
\toprule
Reported challenge & Research response \\
\midrule
Hallucination and fabricated metrics & Artifact-grounded generation, executable verification, uncertainty reporting and counterexample feedback \\
Privacy and data sovereignty & Local/private deployment, schema/metadata-only prompts, data minimization and controlled API execution \\
Domain-knowledge gaps & SOP/ontology grounding, domain-expert validation and human-in-the-loop review \\
Limited or qualitative evaluation & Shared benchmarks, baselines, reproducible artifacts and mixed-method evaluation \\
Latency, cost and integration barriers & Cost/latency-aware architectures, abstraction layers, real-time evaluation and maturity-oriented assessment \\
Weak traceability from figures/results & Machine-readable result tables, explicit metric definitions and complete numeric reporting alongside figures \\
\bottomrule
\end{tabular}
\end{table}"""

RELATED_SURVEYS = r"""\subsection{Related surveys}

\textbf{TODO: Related Work deferred by decision. Insert a substantiated positioning after prior LLM--process-mining surveys and adjacent process-mining surveys have been inspected. Do not claim novelty, priority or comprehensive coverage until those comparisons are evidence-backed.}"""

CONCLUSIONS = r"""This review makes four connected contributions. It maps the recent LLM--process-mining literature through an audited PRISMA flow; consolidates a seven-dimensional taxonomy of integrations; characterizes an evaluation landscape that is broad but weakly comparable; and derives a challenge-driven research agenda from reported evidence and mitigation mechanisms. The open challenges are the main contribution because they explain why promising demonstrations have not yet become reliable, deployable systems.

The corpus shows rapid growth without equivalent consolidation. Most studies remain prototype-stage, and activity concentrates on Discovery, Conformance, event-log extraction/enrichment, reporting and performance tasks. Artifact grounding is common, yet auditable, human-verified and code-verified designs are less frequent. Architectures range from prompt-centric interfaces to hybrid systems combining retrieval, tools, formal models and human supervision, but these configurations are rarely compared directly under noisy logs, domain shift, latency pressure or sensitive data.

Evaluation is similarly fragmented. Case studies, PM metrics, examples and benchmarks appear frequently, yet metric definitions, baselines and machine-readable results are heterogeneous. This weakens cross-paper comparison and limits cumulative learning. Shared reporting standards, explicit baselines, uncertainty estimates and reproducible artifacts are prerequisites for turning the field from a collection of demonstrations into a comparable body of evidence.

The six agenda items address hallucination, privacy, domain validation, evaluation standards, latency/cost and traceability. They should be evaluated jointly: stronger verification may increase latency; local deployment may reduce privacy exposure while limiting model capability; and expert validation improves correctness while constraining scalability. Future work should therefore characterize trade-offs instead of proposing isolated fixes. These conclusions are qualified by unavailable full texts, residual taxonomy gaps, caption-level figure evidence and the narrative treatment of challenge anchors."""

SURVEY_BIB_ENTRIES = r"""@article{yeshchenko2024survey,
  author  = {Yeshchenko, Anton and Mendling, Jan},
  title   = {A survey of approaches for event sequence analysis and visualization},
  journal = {Information Systems},
  volume  = {120},
  pages   = {102283},
  year    = {2024},
  doi     = {10.1016/j.is.2023.102283}
}

@article{page2021prisma,
  author  = {Page, Matthew J. and McKenzie, Joanne E. and Bossuyt, Patrick M. and Boutron, Isabelle and Hoffmann, Tammy C. and Mulrow, Cynthia D. and Shamseer, Larissa and Tetzlaff, Jennifer M. and Akl, Elie A. and Brennan, Sue E. and Chou, Roger and Glanville, Julie and Grimshaw, Jeremy M. and Hr{\'o}bjartsson, Asbj{\o}rn and Lalu, Manoj M. and Li, Tianjing and Loder, Elizabeth W. and Mayo-Wilson, Evan and McDonald, Steve and McGuinness, Luke A. and Stewart, Lesley A. and Thomas, James and Tricco, Andrea C. and Welch, Vivian A. and Whiting, Penny and Moher, David},
  title   = {The {PRISMA} 2020 statement: an updated guideline for reporting systematic reviews},
  journal = {BMJ},
  volume  = {372},
  pages   = {n71},
  year    = {2021},
  doi     = {10.1136/bmj.n71}
}

@inproceedings{reimers2019sentencebert,
  author    = {Reimers, Nils and Gurevych, Iryna},
  title     = {{Sentence-BERT}: Sentence Embeddings using {Siamese} {BERT}-Networks},
  booktitle = {Proceedings of the 2019 Conference on Empirical Methods in Natural Language Processing and the 9th International Joint Conference on Natural Language Processing (EMNLP-IJCNLP)},
  pages     = {3982--3992},
  year      = {2019},
  doi       = {10.18653/v1/D19-1410}
}

@techreport{kitchenham2007guidelines,
  author      = {Kitchenham, Barbara and Charters, Stuart},
  title       = {Guidelines for performing Systematic Literature Reviews in Software Engineering},
  institution = {Keele University and Durham University},
  number      = {EBSE-2007-01},
  year        = {2007}
}
"""


def load_results_sections() -> dict[str, str]:
    text = RESULTS_TEX.read_text(encoding="utf-8")
    pattern = r"(?ms)^\\subsection\{([^}]+)\}\n(.*?)(?=^\\(?:section|subsection)\{|\Z)"
    return {match.group(1): match.group(2).strip() for match in re.finditer(pattern, text)}


def load_section(title: str) -> str:
    text = RESULTS_TEX.read_text(encoding="utf-8")
    pattern = rf"(?ms)^\\section\{{{re.escape(title)}\}}\n(.*?)(?=^\\section\{{|\Z)"
    match = re.search(pattern, text)
    if match is None:
        raise RuntimeError(f"Section not found: {title}")
    return match.group(1).strip()
