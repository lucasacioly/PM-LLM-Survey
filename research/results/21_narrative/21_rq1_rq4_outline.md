# RQ1–RQ4 Narrative Synthesis Outline

**Status:** first-pass outline; manuscript-ready English structure, not final prose.
**Date:** 2026-11-22.
**Scope:** 97 INCLUDE studies only. The 34 EXCLUDE records appear only in the review method and limitations.
**Source of truth:** `research/results/fulltext-triage/17_unified_triage_extraction.csv`, with derived evidence tables in `research/results/20_synthesis/`.
**Coding rule:** no new thematic coding for RQ3/RQ4 beyond the controlled vocabulary already generated in step 20. RQ4 topics below are evidence anchors for prose, not frequency-coded themes.

---

## 0. Manuscript map

| Manuscript section | Purpose in the argument | Main evidence |
|---|---|---|
| Introduction | Position LLM–PM integration as an emerging surveyed topic; state the four RQs | `research/docs/0-proposal-and-research-questions.md:44-49` |
| Related Work | Position this survey against prior PM/GenAI surveys; do not repeat the full taxonomy here | RQ1 cluster profile |
| Review Method | Eligibility, search, screening, PRISMA flow, data extraction, vocabulary construction | `research/results/19_prisma/19_prisma_flow.pdf`; `20_synthesis_report.json` |
| Results — RQ1 | Corpus evolution, publication profile, documented PM use cases | `20_rq1_evidence.csv`; `20_rq1_counts.csv` |
| Results — RQ2 | Seven-dimension taxonomy and its seven new values per dimension | `20_rq2_taxonomy_matrix.csv`; `20_rq2_taxonomy_counts.csv` |
| Results — RQ3 | Evaluation strategies, metrics, benchmarks, baselines, reporting quality | `20_rq3_evidence.csv`; `20_rq3_evaluation_counts.csv` |
| Results — RQ4 | Reported limitations and reliability concerns, anchored in paper evidence | `20_rq4_evidence.csv` |
| Discussion / Open Challenges and Research Agenda | Synthesize cross-RQ tensions; turn RQ4 anchors into an agenda | RQ2 + RQ3 + RQ4 |
| Threats to Validity | Full-text availability, residual taxonomy gaps, evidence granularity, stale auxiliary note | `20_synthesis_report.json` caveats |
| Conclusion | Recap contributions: corpus, taxonomy, evaluation map, research agenda | All RQs |

**Figure placement:** PRISMA flow in Review Method, immediately after search/screening description.
**Table placement:** RQ1 corpus profile in Results 4.1; taxonomy tables in 4.2; evaluation table in 4.3; challenge-to-agenda table at the RQ4/Discussion transition.

---

## 1. RQ1 — Evolution of the field and documented use cases

**RQ1:** How has the literature on LLMs and process mining evolved, and which PM use cases are documented?

### 1.1 Central claim

The corpus is strongly concentrated in 2024–2026, with 92 of 97 studies published or assigned to those years. The literature is broad in declared PM tasks but unevenly distributed: Discovery, Reporting, Conformance and Querying dominate the controlled readings, while the raw `PM_Task` field remains highly fragmented.

### 1.2 Evidence snapshot

| Dimension | Audited distribution |
|---|---|
| Year | 2025: 37; 2026: 33; 2024: 22; 2023: 3; 2022: 1; 2027: 1 |
| Cluster | C01 22; C02 19; C03 14; C04 13; C05 10; C06 9; C07 6; C08 4 |
| Controlled PM tasks | Discovery 50; Conformance 31; Log Extraction/Enrichment 28; Reporting 27; Performance 24 |
| Raw `PM_Task` top values | Discovery 17; Reporting 10; Conformance 8; Querying 7; `process discovery` 6; Performance 5 |
| Raw-field structure | 182 distinct strings; 243 assignments; 167 singleton values |

**Paper anchors:**
- Earliest record: `C01_23` (2022).
- 2023 records: `C01_22`, `C04_12`, `C04_13`.
- 2027 record: `C01_01`; treat as online-first metadata volume in prose, not as future evidence.
- Representative Discovery anchors from the controlled taxonomy: `C01_01`, `C01_04`, `C01_05`, `C04_05`.
- Representative Log Extraction/Enrichment anchors: `C02_06`, `C02_07`, `C02_10`, `C05_11`.
- Representative Conformance anchors: `C01_04`, `C01_13`, `C02_11`, `C03_02`.

### 1.3 Writing moves

1. Open with the temporal concentration and PRISMA-validated corpus size.
2. Explain that cluster IDs are analytical groupings created during screening, not publication venues or conceptual categories to be reified.
3. Present the controlled task profile from RQ2 alongside the raw `PM_Task` values; report the raw field as multi-label and non-normalized.
4. Use 2–3 short paper examples to show what "Discovery" or "Log Extraction/Enrichment" means in practice, not to claim exhaustive coverage.
5. Close by stating that RQ1 establishes breadth, while RQ2 explains the structural design space.

### 1.4 Caveats to state

- `PM_Task` counts must not be summed as mutually exclusive categories.
- Raw strings include case/spelling variants such as `Discovery` and `process discovery`.
- The 2027 label is metadata from an online-first/volume assignment and should not be interpreted as a temporal anomaly in the review window.

### 1.5 Suggested table

**Table 1.** Included studies by publication year and screening cluster, with audited totals (n = 97).

---

## 2. RQ2 — Taxonomy of LLM–PM integrations

**RQ2:** Which PM tasks, artifacts, LLM roles and integration architectures are represented, and how can the corpus be organized into a taxonomy?

### 2.1 Central claim

The corpus supports a seven-dimension taxonomy: Task, Role, Grounding, Deployment, Evaluation, Architecture and Artifact. The dominant pattern is artifact-grounded, prototype-stage, prompt-centric integration focused on Discovery, Conformance and log-related artifacts. Fourteen additional values, two per dimension, capture configurations not present in the original controlled vocabulary.

### 2.2 Dimension snapshot

| Dimension | Top values (n of 97) | Interpretation anchor |
|---|---|---|
| Task | Discovery 50; Conformance 31; Log Extraction/Enrichment 28; Reporting 27; Performance 24 | Discovery and Conformance dominate; extraction is a substantial adjacent task |
| Role | Interpreter 45; Annotator 39; Interface 32; Code Generator 26; Report Writer 26 | LLMs are more often interpreters/annotators than formal planners |
| Grounding | Artifact-grounded 81; Auditable 50; Human-verified 43; Code-verified 25; Self-correcting 13 | Artifact grounding is common; stronger verification is less common |
| Deployment | Prototype 85; Cloud/API 50; Open-source 41; High-stakes 18; Local/Private 18 | Prototype-dominated evidence base; private/local deployment is a minority |
| Evaluation | Case Study 53; PM Metrics 51; Examples 43; Benchmark 41; Expert Review 29 | See RQ3 for detailed treatment |
| Architecture | Prompt-only 70; Tool-augmented 54; Abstraction-based 28; Human-in-the-loop 28; RAG 20 | Prompt-centric systems frequently coexist with tool augmentation |
| Artifact | Event Logs 88; Metadata 60; Process Models 57; Visualizations 33; Reports 29 | Event logs are the central PM artifact, followed by metadata and models |

**Representative anchors by dimension:** Task `C01_01`/`C04_05`; Role `C01_05`/`C02_06`; Grounding `C01_03`/`C07_02`; Deployment `C03_02`/`C06_05`; Architecture `C01_01`/`C02_07`; Artifact `C01_02`/`C04_12`.

### 2.3 Adopted new values

| Dimension | New value | n | Paper IDs |
|---|---|---:|---|
| Task | Declarative Specification Translation | 2 | `C01_04`; `C04_05` |
| Task | Fairness/Bias Assessment | 1 | `C01_10` |
| Role | Formalizer/Planner | 5 | `C01_05`; `C04_05`; `C04_06`; `C04_08`; `C04_12` |
| Role | Predictor/Forecaster | 4 | `C02_02`; `C02_03`; `C02_12`; `C02_17` |
| Grounding | Rule/SOP-grounded | 7 | `C01_05`; `C03_07`; `C03_14`; `C06_04`; `C06_09`; `C07_04`; `C07_05` |
| Grounding | Ontology/Schema-grounded | 6 | `C01_03`; `C01_11`; `C02_03`; `C02_10`; `C07_01`; `C07_02` |
| Deployment | Cost/Latency-constrained | 2 | `C03_02`; `C06_07` |
| Deployment | Privacy/Data-sovereign | 2 | `C01_13`; `C06_05` |
| Evaluation | Secondary Study/Position Paper | 6 | `C01_14`; `C01_23`; `C03_02`; `C03_05`; `C03_08`; `C03_12` |
| Evaluation | Uncertainty/Confidence | 3 | `C01_02`; `C03_10`; `C08_02` |
| Architecture | Symbolic/Compound Orchestration | 9 | `C01_22`; `C03_03`; `C04_06`; `C04_09`; `C04_11`; `C04_13`; `C07_02`; `C07_06`; `C08_03` |
| Architecture | NL→Declarative Specification | 6 | `C01_03`; `C01_05`; `C04_05`; `C04_06`; `C04_08`; `C04_12` |
| Artifact | Normative Rules/Declarative Constraints | 8 | `C03_07`; `C03_14`; `C04_05`; `C04_12`; `C06_04`; `C06_09`; `C07_04`; `C07_05` |
| Artifact | Multimodal Artifacts | 7 | `C02_07`; `C02_15`; `C03_01`; `C03_02`; `C03_13`; `C07_03`; `C07_06` |

### 2.4 Writing moves

1. Define each dimension before reporting counts; explicitly state that dimensions are multi-label.
2. Present the dominant values as a design-space profile, not as mutually exclusive clusters.
3. Use the fourteen new values to demonstrate vocabulary refinement and to connect RQ2 to RQ4 challenges.
4. Interpret the imbalance between Artifact-grounded (81), Auditable (50), Human-verified (43) and Code-verified (25) as a verification gap, not merely a count difference.
5. State that Formalizer/Planner (5), NL→Declarative Specification (6), Normative Rules/Declarative Constraints (8) and Symbolic/Compound Orchestration (9) indicate a smaller but visible formal/symbolic strand.

### 2.5 Caveats to state

- Counts are shares over 97 INCLUDE papers; values within a dimension are not mutually exclusive.
- Curated notes contain 77 `TAXONOMY GAP:` and 104 `TAXONOMY RESOLVED:` markers.
- `C02_11` remains INCLUDE with a pending taxonomy gap and no new value applied.
- The `Notes` column of the unified CSV preserves 112 frozen pre-recode markers; it is not the authoritative post-recode state.
- `new.txt:114` still says 99 included studies; the audited value is 97.

### 2.6 Suggested tables

**Table 2.** Taxonomy dimensions, values, counts and shares over 97 studies.
**Table 3.** Adopted new values by dimension with supporting paper IDs.
**Table 4.** Optional cross-tabulation: architecture × grounding, if space permits.

---

## 3. RQ3 — Evaluation strategies and measurement

**RQ3:** Which evaluation strategies, metrics and benchmarks are used to assess correctness, utility and performance of LLM–PM systems?

### 3.1 Central claim

Evaluation is present in most studies but methodologically heterogeneous. Case studies and PM metrics are the most frequent reported strategies, followed by examples and benchmarks. Expert review is common, whereas LLM-as-judge, uncertainty/confidence reporting and secondary/position-paper evidence are rare. Figure evidence is mostly caption-level, limiting the amount of quantitative detail that can be extracted from visual results.

### 3.2 Evidence snapshot

| Strategy | n | Share of 97 |
|---|---:|---:|
| Case Study | 53 | 0.5464 |
| PM Metrics | 51 | 0.5258 |
| Examples | 43 | 0.4433 |
| Benchmark | 41 | 0.4227 |
| Expert Review | 29 | 0.2990 |
| Text Quality | 13 | 0.1340 |
| User Study | 11 | 0.1134 |
| LLM-as-judge | 7 | 0.0722 |
| Secondary Study/Position Paper | 6 | 0.0619 |
| Uncertainty/Confidence | 3 | 0.0309 |

**Field coverage:** `Datasets` 96/97; `Evaluation_Metrics` 95/97; `Baseline_Comparison` 95/97; `Tax_Evaluation` 96/97; `RQ3_Evidence` 92/97; `Evidence_Locator` 97/97; `Figure_Refs` 95/97.
**Figure evidence status:** 93 `caption-only`; 4 `none` (`C01_10`, `C03_12`, `C03_13`, `C06_07`).

### 3.3 Writing moves

1. Distinguish **reported evaluation strategy** from **quality of evaluation**; a high count does not imply rigor.
2. Group strategies into pragmatic buckets: empirical system evaluation (case study, benchmark, PM metrics, user study), expert/textual assessment (expert review, text quality), demonstrative evidence (examples), automated/model-based assessment (LLM-as-judge, uncertainty/confidence) and non-empirical contributions (secondary study/position paper).
3. Compare the 41 benchmark studies with the 43 example-based studies to argue that demonstration still rivals standardized comparison.
4. Use the low `Uncertainty/Confidence` count (3) and the 7 `LLM-as-judge` studies to motivate RQ4 reliability concerns.
5. State that figure-derived evidence is predominantly caption-level, so the synthesis does not claim fine-grained numerical comparison from plots.

### 3.4 Caveats to state

- `Tax_Evaluation` is multi-label and `20_rq3_evaluation_counts.csv` mirrors RQ2's Evaluation dimension; shares do not sum to 1.
- Five papers lack extractable `RQ3_Evidence`; two lack `Evaluation_Metrics` and `Baseline_Comparison` text.
- Benchmark, dataset and metric names are heterogeneous; cross-paper metric aggregation is not attempted.
- Caption-only figure status limits replication of numeric results from images.

### 3.5 Suggested table

**Table 5.** Evaluation strategies with counts, shares and representative paper IDs.

---

## 4. RQ4 — Open challenges and reliability concerns

**RQ4:** What open challenges remain for reliability, validation, privacy and practical adoption of LLM–PM systems?

### 4.1 Central claim

The most visible challenges concern factual reliability, sensitive-data handling, the need for domain-expert validation, limited empirical evaluation and scale/latency/cost constraints. These concerns are reported across clusters and recur in papers that otherwise differ strongly in task, architecture and artifact focus. They should be presented as an evidence-led agenda, not as statistically ranked themes.

### 4.2 Evidence anchors — not frequency-coded themes

| Challenge anchor | Representative evidence | Locator |
|---|---|---|
| Hallucination / factual fidelity | "the inherent ambiguity of natural language can result not only in misinterpretation of user intents, but also in hallucinations or biased responses" | `C01_02.txt l.72-74` |
| Hallucination / factual fidelity | "LLMs may hallucinate metrics or fabricate algorithmic outcomes" | `C06_03.txt l.79-81` |
| Hallucination / factual fidelity | "there are some challenges to integrating LLMs into BPM. Such as data privacy and security" | `C03_08.txt l.74-77` |
| Privacy / confidentiality | "companies may be reticent to upload their core data to public LLMs" | `C01_13.txt l.527-531` |
| Privacy / confidentiality | "Patient data cannot be made available, due to privacy reasons" | `C07_02.txt l.411-412` |
| Privacy / confidentiality | "sending large, sensitive logs to external AI services" | `C06_03.txt l.78-90` |
| Domain knowledge / expert validation | "LLM-generated recommendations still require validation through domain experts due to potential limitations such as domain-specific knowledge gaps and context understanding" | `C06_04.txt l.1075-1084` |
| Domain knowledge / expert validation | "Although LLMs have limitations (e.g., potential errors in domain logic, lack of deep semantic understanding), they can provide rapid prototyping assistance or serve as a basis for iterative refinement by human experts" | `C08_04.txt l.641-655` |
| Domain knowledge / expert validation | expert validation required for heterogeneous procurement text | `C05_10.txt p.3-9` |
| Limited / qualitative evaluation | "Evaluation primarily qualitative" | `C02_08.txt l.24-35` |
| Limited / qualitative evaluation | "The procedures sketched above are not guaranteed to terminate, as the LLM module might be incapable of finding successful candidates" | `C04_12.txt l.141-142` |
| Limited / qualitative evaluation | conceptual methodology with no implemented system or reported results | `C07_06.txt l.8-20; l.313-333` |
| Scale / latency / cost | "The 250-millisecond latency, while acceptable for most process mining applications, may prove inadequate for time-critical scenarios" | `C02_07.txt l.1667-1669` |
| Scale / latency / cost | "the GPT-based parser lacks predictability (even with the use of the seed parameter)" | `C01_03.txt l.474-478` |
| Scale / latency / cost | "convergence appears constrained less by component technology availability and more by what we characterize as super-linear integration barriers" | `C03_02.txt l.1217-1222` |
| Scale / latency / cost | high fine-tuning cost, approximately 227 hours of training | `C06_09.txt l.148-190` |

### 4.3 Reliability aspects already reported

Use these as examples of how papers mitigate, rather than merely identify, RQ4 risks:
- Semantic entropy for answer uncertainty and event-log abstraction as artifact grounding (`C01_02`).
- Hybrid Transformer–GNN validation, conflict flagging, confidence scoring and human review (`C02_07`).
- Data minimization, API whitelisting, static analysis and sandboxed execution (`C06_03`).
- SOP-derived follow-up matrices as domain ground truth and expert confirmation (`C06_04`).
- Formal checks of generated LTL/DL artifacts with counterexamples fed back to the LLM (`C04_12`).
- Formal CPN semantics plus JSON schema validation and expert refinement (`C08_04`).
- Dual-cross validation combining empirical DFG conformance and counterfactual causal simulation (`C08_02`).

### 4.4 Challenge-to-agenda mapping

| Reported challenge | Research response to propose |
|---|---|
| Hallucination and fabricated metrics | Artifact-grounded generation, executable verification, uncertainty reporting, counterexample feedback |
| Privacy and data sovereignty | Local/private deployment, schema/metadata-only prompts, data minimization, controlled API execution |
| Domain-knowledge gaps | SOP/ontology grounding, domain-expert validation, human-in-the-loop review |
| Limited or qualitative evaluation | Shared benchmarks, baselines, reproducible artifacts, mixed-method evaluation |
| Latency, cost and integration barriers | Cost/latency-aware architectures, abstraction layers, empirical TRL-style assessment, real-time evaluation |
| Weak traceability from figures/results | Machine-readable result tables, explicit metric definitions, full caption plus numeric reporting |

### 4.5 Writing moves

1. Start with the four substantive RQ4 fields being complete for all 97 papers, but do not infer theme frequencies from them.
2. Organize the Results subsection around the five challenge anchors above.
3. For each anchor, use one short quotation and one mitigation example; keep attribution explicit.
4. In Discussion, convert each anchor into a concrete research agenda item.
5. Connect back to RQ2: Formalizer/Planner, Rule/SOP-grounded, Ontology/Schema-grounded, Cost/Latency-constrained, Privacy/Data-sovereign and Symbolic/Compound Orchestration are taxonomy signals that anticipate RQ4 concerns.

### 4.6 Caveats to state

- No new coding scheme was applied; groups are narrative anchors supported by verbatim evidence.
- `C02_11` is INCLUDE with a pending taxonomy gap.
- `C02_01` is the only FOUND/EXCLUDE record and is absent from all RQ tables.
- Four `Figure_Evidence_Status = none` rows in RQ3 should be checked before making claims about figure availability in RQ4.

---

## 5. Cross-RQ synthesis

### 5.1 Growth without consolidation

RQ1 shows rapid growth from 2024 onward; RQ2 shows that 85 of 97 studies are labeled Prototype. The field is expanding faster than it is consolidating into deployable systems.

### 5.2 Artifact grounding without full verification

Artifact-grounded approaches are common (81), but Auditable (50), Human-verified (43) and Code-verified (25) are less frequent. RQ4's hallucination and expert-validation concerns explain why grounding alone is insufficient.

### 5.3 Prompt-centric but increasingly hybrid

Prompt-only appears in 70 studies and Tool-augmented in 54; RAG in 20 and Human-in-the-loop in 28. The taxonomy should describe a spectrum from prompt-centric interfaces to verified, tool-augmented and human-supervised systems.

### 5.4 Evaluation breadth without comparability

RQ3 shows many strategies but few LLM-as-judge (7) and uncertainty/confidence (3) reports, with caption-only figure evidence in 93 papers. This supports a research agenda centered on comparability, reproducibility and uncertainty-aware evaluation.

### 5.5 Formal and symbolic strand as a bridge to RQ4

The new values Formalizer/Planner, NL→Declarative Specification, Normative Rules/Declarative Constraints, Rule/SOP-grounded, Ontology/Schema-grounded and Symbolic/Compound Orchestration form a smaller but coherent strand connecting PM formalisms to reliability concerns.

---

## 6. Threats to validity and review limitations

1. **Full-text availability:** 33 records could not be screened at full text; `C01_15` and `C02_04` are EXCLUDE for this reason.
2. **Post-full-text exclusion:** `C02_01` is the sole FOUND, EXCLUDE record.
3. **Taxonomy residual gaps:** 77 gap markers remain in curated notes; `C02_11` is still pending.
4. **Frozen vocabulary state:** the unified CSV `Notes` column preserves pre-recode markers and should not be treated as current coding.
5. **Auxiliary stale count:** `new.txt:114` says 99 included studies; the audited number is 97.
6. **Legacy IDs:** C05 retains `C05_10`–`C05_23`; mappings should be preserved in appendices.
7. **Evidence granularity:** figure evidence is mostly caption-level, and five papers lack direct RQ3 evidence text.
8. **No new thematic coding:** RQ4 topics are anchored narratives; they are not frequency-ranked themes.

---

## 7. Artifact index

| Section | Primary artifact | Role |
|---|---|---|
| Method | `research/results/19_prisma/19_prisma_flow.pdf` | Audited PRISMA flow |
| Method / caveats | `research/results/20_synthesis/20_synthesis_report.json` | Checks, counts, table row counts, caveats |
| RQ1 | `research/results/20_synthesis/20_rq1_evidence.csv` | Paper-level year, cluster, venue, task, domain, datasets, evidence |
| RQ1 | `research/results/20_synthesis/20_rq1_counts.csv` | Aggregates by Year, Cluster and PM_Task with paper IDs |
| RQ2 | `research/results/20_synthesis/20_rq2_taxonomy_matrix.csv` | Seven-dimension paper-level matrix |
| RQ2 | `research/results/20_synthesis/20_rq2_taxonomy_counts.csv` | Counts, shares, new-value flags and paper IDs |
| RQ3 | `research/results/20_synthesis/20_rq3_evidence.csv` | Evaluation evidence, metrics, baselines, figures |
| RQ3 | `research/results/20_synthesis/20_rq3_evaluation_counts.csv` | Controlled evaluation-strategy counts |
| RQ4 | `research/results/20_synthesis/20_rq4_evidence.csv` | Challenges, evidence, reliability aspects, locators |
| All | `research/results/20_synthesis/20_synthesis.md` | Human-readable audit summary |
