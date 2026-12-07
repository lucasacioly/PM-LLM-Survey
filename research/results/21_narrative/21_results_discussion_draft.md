# Results and Discussion Draft

**Status:** first-pass manuscript prose derived from `21_rq1_rq4_outline.md`.
**Scope:** 97 included studies; 34 excluded records are used only to document the review flow and limitations.
**Citation convention:** bracketed identifiers such as `[C01_02]` are provenance markers tied to the extracted evidence tables. They should be replaced by author–year citations once the bibliography is assembled. All multi-label counts are reported as numbers of papers and do not sum to the corpus total.

---

## 4. Results

### 4.1 Corpus evolution and documented PM use cases (RQ1)

The included corpus is recent and highly concentrated. Of the 97 studies, 92 (94.8%) were published or assigned to 2024, 2025 or 2026: 22 in 2024, 37 in 2025 and 33 in 2026. Only four studies are dated 2022 or 2023 (`C01_23`, `C01_22`, `C04_12`, `C04_13`). One record carries a 2027 volume label (`C01_01`), consistent with online-first assignment; it is retained in the corpus but is not interpreted as evidence from a future study. These counts are summarized in Table 1.

**Table 1. Included studies by publication year**

| Year | n | Share |
|---|---:|---:|
| 2022 | 1 | 1.0% |
| 2023 | 3 | 3.1% |
| 2024 | 22 | 22.7% |
| 2025 | 37 | 38.1% |
| 2026 | 33 | 34.0% |
| 2027 volume label | 1 | 1.0% |
| **Total** | **97** | **100.0%** |

The screening clusters used during data extraction were C01 (22 studies), C02 (19), C03 (14), C04 (13), C05 (10), C06 (9), C07 (6) and C08 (4). These identifiers are analytical groupings created during screening; they are not venues, subfields or categories that should be reified in the final article.

The documented PM use cases are broad but unevenly distributed. Controlled coding of the taxonomy's Task dimension shows Discovery in 50 studies, Conformance in 31, Log Extraction/Enrichment in 28, Reporting in 27 and Performance in 24. The raw `PM_Task` field, which preserves the wording used during extraction, is much less normalized: 182 distinct strings, 243 assignments and 167 singleton values. Its most frequent exact values are Discovery (17), Reporting (10), Conformance (8), Querying (7) and the lowercase variant `process discovery` (6). This fragmentation is why the controlled taxonomy, rather than the raw field, should support cross-paper comparison.

Representative studies illustrate the main use cases rather than exhaust them. Discovery-oriented work includes `[C01_01]`, `[C01_04]`, `[C01_05]` and `[C04_05]`; Log Extraction/Enrichment includes `[C02_06]`, `[C02_07]`, `[C02_10]` and `[C05_11]`; and Conformance includes `[C01_04]`, `[C01_13]`, `[C02_11]` and `[C03_02]`. Overall, RQ1 establishes a rapidly expanding and task-diverse literature. RQ2 develops the structural vocabulary needed to interpret that diversity.

### 4.2 Taxonomy of LLM–PM integrations (RQ2)

The corpus supports a seven-dimensional taxonomy: Task, Role, Grounding, Deployment, Evaluation, Architecture and Artifact. Each dimension is multi-label; a study may, for example, combine Discovery and Reporting, act as both Interpreter and Annotator, and use both prompt-only and tool-augmented components. The dominant profile across the corpus is artifact-grounded, prototype-stage, prompt-centric integration, concentrated on event logs and Discovery/Conformance tasks.

**Table 2. Dominant values by taxonomy dimension**

| Dimension | Dominant values (n of 97) |
|---|---|
| Task | Discovery 50; Conformance 31; Log Extraction/Enrichment 28; Reporting 27; Performance 24 |
| Role | Interpreter 45; Annotator 39; Interface 32; Code Generator 26; Report Writer 26 |
| Grounding | Artifact-grounded 81; Auditable 50; Human-verified 43; Code-verified 25; Self-correcting 13 |
| Deployment | Prototype 85; Cloud/API 50; Open-source 41; High-stakes 18; Local/Private 18 |
| Evaluation | Case Study 53; PM Metrics 51; Examples 43; Benchmark 41; Expert Review 29 |
| Architecture | Prompt-only 70; Tool-augmented 54; Abstraction-based 28; Human-in-the-loop 28; RAG 20 |
| Artifact | Event Logs 88; Metadata 60; Process Models 57; Visualizations 33; Reports 29 |

Task and Artifact counts show that event logs remain the central PM object: 88 studies mention Event Logs, followed by Metadata (60) and Process Models (57). Role counts indicate that LLMs are more often cast as Interpreters (45) or Annotators (39) than as Formalizers/Planners (5), the latter appearing only after vocabulary refinement. Grounding counts reveal a graded landscape: Artifact-grounded is common (81), but Auditable (50), Human-verified (43) and Code-verified (25) are less frequent. Deployment is dominated by prototypes (85), while Local/Private deployment appears in 18 studies and High-stakes settings in 18. Architecture counts show that prompt-only designs (70) frequently coexist with tool augmentation (54), abstraction-based designs (28), human-in-the-loop mechanisms (28) and RAG (20).

Vocabulary refinement added fourteen values, two per dimension, to capture configurations not covered by the initial controlled list. Their counts are reported in Table 3; the associated paper identifiers are retained in the audit tables.

**Table 3. Adopted new values by dimension**

| Dimension | New value | n |
|---|---|---:|
| Task | Declarative Specification Translation | 2 |
| Task | Fairness/Bias Assessment | 1 |
| Role | Formalizer/Planner | 5 |
| Role | Predictor/Forecaster | 4 |
| Grounding | Rule/SOP-grounded | 7 |
| Grounding | Ontology/Schema-grounded | 6 |
| Deployment | Cost/Latency-constrained | 2 |
| Deployment | Privacy/Data-sovereign | 2 |
| Evaluation | Secondary Study/Position Paper | 6 |
| Evaluation | Uncertainty/Confidence | 3 |
| Architecture | Symbolic/Compound Orchestration | 9 |
| Architecture | NL→Declarative Specification | 6 |
| Artifact | Normative Rules/Declarative Constraints | 8 |
| Artifact | Multimodal Artifacts | 7 |

These new values are not marginal descriptors. Formalizer/Planner (5), NL→Declarative Specification (6), Normative Rules/Declarative Constraints (8) and Symbolic/Compound Orchestration (9) indicate a smaller but coherent formal/symbolic strand. Rule/SOP-grounded (7) and Ontology/Schema-grounded (6) show how domain knowledge is encoded, while Cost/Latency-constrained (2), Privacy/Data-sovereign (2) and Uncertainty/Confidence (3) anticipate the reliability and adoption concerns developed in RQ4.

### 4.3 Evaluation strategies and measurement (RQ3)

Evaluation is widely reported but methodologically heterogeneous. Case Study (53) and PM Metrics (51) are the most frequent strategies, followed by Examples (43), Benchmark (41) and Expert Review (29). Less frequent strategies are Text Quality (13), User Study (11), LLM-as-judge (7), Secondary Study/Position Paper (6) and Uncertainty/Confidence (3). Table 4 reports counts and shares over the 97 included studies.

**Table 4. Reported evaluation strategies**

| Strategy | n | Share |
|---|---:|---:|
| Case Study | 53 | 54.6% |
| PM Metrics | 51 | 52.6% |
| Examples | 43 | 44.3% |
| Benchmark | 41 | 42.3% |
| Expert Review | 29 | 29.9% |
| Text Quality | 13 | 13.4% |
| User Study | 11 | 11.3% |
| LLM-as-judge | 7 | 7.2% |
| Secondary Study/Position Paper | 6 | 6.2% |
| Uncertainty/Confidence | 3 | 3.1% |

The completeness of extraction was high: `Datasets` was populated for 96 of 97 studies, `Evaluation_Metrics` for 95, `Baseline_Comparison` for 95, `Tax_Evaluation` for 96, `RQ3_Evidence` for 92, `Evidence_Locator` for 97 and `Figure_Refs` for 95. However, completeness of extraction is not the same as rigor of evaluation. The high number of case studies and examples shows that demonstration remains at least as common as standardized comparison: 43 studies report examples and 41 report benchmarks.

Evaluation strategies can be grouped into five pragmatic families. Empirical system evaluation includes case studies, benchmarks, PM metrics and user studies. Expert and textual assessment includes expert review and text quality. Demonstrative evidence includes examples. Automated or model-based assessment includes LLM-as-judge and uncertainty/confidence reporting. Finally, six contributions are secondary studies or position papers rather than primary system evaluations. These families overlap, but the grouping clarifies why the landscape is broad in surface form and thin in comparability.

Figure evidence is also limited in granularity. Of the 97 studies, 93 have `Figure_Evidence_Status = caption-only`; four have no extractable figure evidence (`C01_10`, `C03_12`, `C03_13`, `C06_07`). Accordingly, this synthesis does not attempt fine-grained numerical comparison from plots. Moreover, benchmark, dataset and metric names are heterogeneous, so aggregation would create false comparability. The low counts for LLM-as-judge (7) and Uncertainty/Confidence (3) are especially relevant to RQ4, because they indicate limited use of automated or uncertainty-aware reliability assessment.

### 4.4 Reported challenges and reliability concerns (RQ4)

The challenge fields were complete for all 97 included studies, but they were not recoded into a new theme frequency scheme. The following synthesis therefore organizes the evidence into five narrative anchors supported by verbatim excerpts and associated reliability mechanisms. These anchors are not statistically ranked themes.

**Factual reliability and hallucination.** Papers repeatedly note that natural-language ambiguity and LLM generation can produce incorrect or biased outputs. One study observes that "the inherent ambiguity of natural language can result not only in misinterpretation of user intents, but also in hallucinations or biased responses" `[C01_02]`. Another warns that "LLMs may hallucinate metrics or fabricate algorithmic outcomes" `[C06_03]`. In BPM-oriented integration, "there are some challenges to integrating LLMs into BPM. Such as data privacy and security" `[C03_08]`. Mitigations include semantic entropy for answer uncertainty and event-log abstractions as grounding `[C01_02]`; hybrid Transformer–GNN validation, conflict flags, confidence scores and human review `[C02_07]`; and formal checks of generated LTL/DL artifacts with counterexamples fed back to the LLM `[C04_12]`.

**Privacy, confidentiality and data sovereignty.** Sensitive process data constrains the use of public LLM services. One study notes that "companies may be reticent to upload their core data to public LLMs" `[C01_13]`; another states that "Patient data cannot be made available, due to privacy reasons" `[C07_02]`. A third explicitly identifies the risk of "sending large, sensitive logs to external AI services" `[C06_03]`. Reported responses include local/private deployment, schema- or metadata-only prompts, data minimization, API whitelisting, static analysis and sandboxed execution `[C06_03]`. These mechanisms suggest that privacy is not merely an organizational concern but an architectural design constraint.

**Domain knowledge and expert validation.** Several papers emphasize that fluent LLM outputs do not guarantee domain correctness. One study reports that "LLM-generated recommendations still require validation through domain experts due to potential limitations such as domain-specific knowledge gaps and context understanding" `[C06_04]`. Another frames LLMs as useful for "rapid prototyping assistance or ... iterative refinement by human experts" despite "potential errors in domain logic" and "lack of deep semantic understanding" `[C08_04]`. In procurement text extraction, expert validation was required for heterogeneous structures `[C05_10]`. SOP-derived follow-up matrices, ontology/schema grounding, human-in-the-loop checking and formal CPN semantics with JSON schema validation are concrete responses `[C06_04]`, `[C07_02]`, `[C08_04]`.

**Limited or qualitative evaluation.** Some contributions explicitly acknowledge that their evidence is preliminary. One paper describes evaluation as "primarily qualitative" `[C02_08]`; a conceptual contribution notes that its procedures "are not guaranteed to terminate, as the LLM module might be incapable of finding successful candidates" `[C04_12]`; and another presents a methodology without an implemented system or reported results `[C07_06]`. These cases do not invalidate the contributions, but they show that prototype-stage evidence, conceptual analysis and empirical validation are often interleaved.

**Scale, latency, cost and integration barriers.** Operational constraints appear in several forms. One study reports that a "250-millisecond latency, while acceptable for most process mining applications, may prove inadequate for time-critical scenarios" `[C02_07]`. Another notes that "the GPT-based parser lacks predictability (even with the use of the seed parameter)" `[C01_03]`. A broader diagnosis describes convergence as constrained by "super-linear integration barriers" rather than by component availability alone `[C03_02]`, while another reports approximately 227 hours of training for fine-tuning `[C06_09]`. These observations connect directly to the Cost/Latency-constrained and Symbolic/Compound Orchestration values in RQ2.

Taken together, RQ4 shows that the main barriers are not isolated model deficiencies. They arise at the interface between language models, PM artifacts, domain rules, operational constraints and evaluation practice.

---

## 5. Discussion

### 5.1 Growth without consolidation

The corpus expanded sharply from 2024 onward, yet 85 of 97 studies are classified as Prototype. The field is therefore growing faster than it is consolidating into deployable systems. This pattern is consistent with the prominence of case studies and examples in RQ3 and with the limited number of studies addressing high-stakes (18) or local/private (18) deployment. The central research problem is no longer whether LLMs can be applied to PM tasks; the included studies already demonstrate that they can. The problem is how to turn promising demonstrations into verified, comparable and operationally robust systems.

### 5.2 Artifact grounding without full verification

Artifact-grounded designs are common (81), but Auditable (50), Human-verified (43) and Code-verified (25) are less frequent. This gap helps explain the hallucination and expert-validation concerns identified in RQ4. Grounding an LLM response in an event log, process model or metadata table reduces free-form generation, but it does not by itself establish correctness. Verification requires executable checks, formal constraints, expert confirmation or explicit uncertainty reporting. The smaller formal/symbolic strand in RQ2 — including Formalizer/Planner, NL→Declarative Specification, Normative Rules/Declarative Constraints and Symbolic/Compound Orchestration — is therefore strategically important: it offers design patterns for converting grounding into verifiability.

### 5.3 From prompt-centric interfaces to hybrid architectures

Prompt-only designs appear in 70 studies and tool-augmented designs in 54; RAG appears in 20 and human-in-the-loop mechanisms in 28. These counts should not be read as mutually exclusive architectural camps. Instead, they suggest a spectrum from prompt-centric interfaces to hybrid systems that combine retrieval, tools, formal models and human supervision. The research agenda should compare these configurations directly, especially under conditions of noisy logs, domain shift, latency pressure and sensitive data.

### 5.4 Evaluation breadth without comparability

RQ3 shows a rich but fragmented evaluation landscape. Case studies, PM metrics, examples and benchmarks all appear frequently, but benchmark and metric names are heterogeneous, figure evidence is mostly caption-level, and automated or uncertainty-aware assessment is rare. This combination weakens cross-paper comparison. A useful next step for the field is not simply "more evaluation", but evaluation with shared reporting standards: explicit metric definitions, baseline descriptions, machine-readable results, uncertainty estimates and reproducible artifacts.

### 5.5 Research agenda

The RQ4 evidence supports six actionable agenda items. These are derived from reported challenges and observed mitigation mechanisms, not from new theme frequencies.

| Reported challenge | Research response |
|---|---|
| Hallucination and fabricated metrics | Artifact-grounded generation, executable verification, uncertainty reporting and counterexample feedback |
| Privacy and data sovereignty | Local/private deployment, schema/metadata-only prompts, data minimization and controlled API execution |
| Domain-knowledge gaps | SOP/ontology grounding, domain-expert validation and human-in-the-loop review |
| Limited or qualitative evaluation | Shared benchmarks, baselines, reproducible artifacts and mixed-method evaluation |
| Latency, cost and integration barriers | Cost/latency-aware architectures, abstraction layers, real-time evaluation and maturity-oriented assessment |
| Weak traceability from figures/results | Machine-readable result tables, explicit metric definitions and complete numeric reporting alongside figures |

A cross-cutting requirement is to evaluate these responses jointly. For example, stronger verification may increase latency; local deployment may reduce privacy risk but limit model capability; and expert validation improves correctness but constrains scalability. Future work should therefore characterize trade-offs rather than propose isolated fixes.

---

## 6. Threats to validity

Several limitations qualify the synthesis. First, 33 records could not be screened at full text because the PDF was unavailable. `C01_15` and `C02_04` were excluded on this basis, so the included corpus may omit relevant work. Second, `C02_01` was the only record found and subsequently excluded after full-text assessment. Third, residual taxonomy gaps remain: the curated notes contain 77 unresolved `TAXONOMY GAP:` markers, and `C02_11` remains included with a pending gap and no newly applied value.

Fourth, the `Notes` column of the unified extraction preserves 112 frozen markers from before the taxonomy recoding. These markers document the extraction history and were not treated as the authoritative post-recode state. Fifth, C05 retains legacy identifiers from `C05_10` to `C05_23`; mappings must be preserved in appendices to avoid ambiguity. Sixth, figure-derived evidence is predominantly caption-level, and five papers lack direct RQ3 evidence text, limiting the granularity of evaluation comparison.

Finally, the RQ4 groups are narrative anchors rather than a frequency-coded theme model. This choice avoids inventing quantitative claims from fields that were designed to preserve evidence and reliability aspects, not to support automated topic counting. The resulting synthesis is traceable and conservative: it supports qualitative generalization across the corpus without overstating the prevalence of individual challenges.

---

## Production notes — not for manuscript

- Provenance: `research/results/21_narrative/21_rq1_rq4_outline.md`; generated tables in `research/results/20_synthesis/`; PRISMA flow in `research/results/19_prisma/`.
- Replace `[Cxx_yy]` markers with author–year citations after bibliography assembly.
- Internal caveat: `new.txt:114` still states 99 included studies; the audited value used throughout this draft is 97.
- Internal caveat: the sole full-text exclusion is `C02_01`; verify that it remains absent from all manuscript tables.
