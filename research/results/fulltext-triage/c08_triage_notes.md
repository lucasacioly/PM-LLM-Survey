# Triagem de full text — C08

**Rótulo:** 5 papers: python, cpn, automata, security, decision, architecture

**Status:** Concluído em 2026-11-22

**Base:** 131 registros da etapa 16; C08 possui 5 artigos neste recorte. 4 com PDF disponível foram lidos por completo; 1 sem PDF foram excluídos por decisão prévia.

## Critérios

- Full text disponível: leitura integral do `.txt` gerado por `pdftotext -layout`; decisão registrada em `Decision_Rationale`.
- Sem PDF: `EXCLUDE` com `Exclusion_Reason = Full text unavailable`; IDs sequenciais alocados após os artigos com PDF.
- Codificação RQ2: valores restritos ao vocabulário de `new.txt`; artigos fora do escopo são `EXCLUDE` com justificativa.
- Evidência visual: legendas e manifesto; PNGs extraídos com `pdfimages`, sem interpretação por visão.

## Ordem de leitura e decisões

| ID | Ordem | Decisão | Título |
|---|---:|:--:|---|
| C08_01 | 1 | INCLUDE | Architecting software monitors for control-flow anomaly detection through large language models and conformance checking |
| C08_02 | 2 | INCLUDE | MCMAS: Causality-driven collaborative optimization in low-carbon industrial parks with large language models-empowered multi-agent systems |
| C08_03 | 4 | INCLUDE | Trace2Policy: From Expert Behavior Traces to Self-Evolving Decision Agents |
| C08_04 | 5 | INCLUDE | CPN-Py: A Python-Based Tool for Modeling and Analyzing Colored Petri Nets |
| C08_05 | 3 | EXCLUDE | Performance Evaluation of LLMs for Generating and Enriching Application Behavioural Automata |

## Decisões por artigo

### C08_01 — Architecting software monitors for control-flow anomaly detection through large language models and conformance checking

- **Decisão:** INCLUDE: full text documents LLM-generated source-code instrumentation bridging design models to implementation, producing event logs analyzed by conformance checking for control-flow anomaly detection in a safety-critical case study with quantitative evaluation.
- **Notas/correções:** Full-text review 2026-11-22: cluster affiliation list omits University of Applied Sciences and Arts of Southern Switzerland (SUPSI, Lugano), present in the full text; internal numerical inconsistency: abstract reports 82.849% coverage / 95.957% F1 / 93.669% AUC while Introduction l.126-132 reports 84.755% / 96.610% / 93.515% (Tables 3-4 support the abstract values). TAXONOMY GAP: software runtime monitoring / fuzzy runtime verification and control-flow coverage as an instrumentation-quality metric are not explicit taxonomy values; closest values used (Anomaly Detection, Code-verified, Auditable). TAXONOMY RESOLVED: compliance-specific 'Auditable/Compliant' deployment [adopted: Auditable/Compliant, already in taxonomy; gap era obsoleto].
- **Tarefa PM / papel LLM:** LLM-based source-code instrumentation for log generation; alignment-based conformance checking; fuzzy runtime verification; control-flow anomaly detection · Generates logging/instrumentation code linking design-time process models to implementation; assigned the role of software developer in the instrumentation prompt
- **Avaliação:** Fitness; control-flow coverage; average trace length; trace variants; Kruskal-Wallis p-values; accuracy; precision; recall; F1-score; AUC
- **RQ1:** 'The software is instrumented by an LLM, which bridges the high-level design with the low-level structure and control-flow of the software' (C08_01.txt l.102-104); 'The instrumentation technique is based on Large Language Models (LLMs)' (l.135-136).
- **RQ3:** 'up to 82.849% control-flow coverage ... 95.957% F1-score and 93.669% AUC' (C08_01.txt l.46-49; l.1003-1005); 'Kruskal-Wallis test p-values: p_Fitness < 0.001, p_Coverage < 0.001' (l.805).
- **RQ4:** 'LLMs exhibit non-deterministic behavior that produces different outputs for the same prompt' (C08_01.txt l.1081-1083); 'the transferability of our methodology to other domains is predicated on four prerequisites' (l.1021-1022).
- **Localizador:** C08_01.txt l.85-89 (Fig.1 caption); l.102-104; l.135-144; l.236-260 (Table 1); l.324-356; l.526-554; l.746-777 (instrumentation prompt); l.794-805 (Table 3); l.863-875 (Table 4); l.963-975; l.990-1036; l.1053-1089; Table 3 p.12; Table 4 p.13

### C08_02 — MCMAS: Causality-driven collaborative optimization in low-carbon industrial parks with large language models-empowered multi-agent systems

- **Decisão:** INCLUDE: full text explicitly integrates process mining (historical DFG, conformance/path fitness of scheduling sequences) with LLMs in a multi-agent decision-evaluation mechanism with quantitative case-study evaluation; relevance to LLM+PM maintained despite the energy-scheduling focus.
- **Notas/correções:** Full-text review 2026-11-22: venue/year consistent (Journal of Manufacturing Systems 84 (2026) 451-467), but the article was received 2025-08-31, accepted 2025-12-15 and published online 2025-12-19 (DOI 10.1016/j.jmsy.2025.12.015); cluster affiliations (Donghua University; Guangdong University of Technology) match the full text. Process mining appears only inside the LLM-driven dual-cross decision evaluation (DFG + conformance fitness), not in the core energy optimization; INCLUDE retained because PM, LLMs and MAS are explicitly integrated. TAXONOMY GAP: causal intervention/confounder identification and counterfactual verification of decisions are not covered by the Grounding values; 'Artifact-grounded; Auditable' used as closest. TAXONOMY GAP: Causal Explainability Score has no Evaluation value; TAXONOMY RESOLVED: confidence-vs-expert correlation has no Evaluation value [adopted: Uncertainty/Confidence; 'Expert Review; Text Quality; PM Metrics' used as closest]. TAXONOMY RESOLVED: compliance-specific 'Auditable/Compliant' deployment [adopted: Auditable/Compliant, already in taxonomy; gap era obsoleto].
- **Tarefa PM / papel LLM:** LLM-supported decision evaluation for multi-energy scheduling: process-mining DFG built from historical cases, conformance/path fitness of scheduling sequences, and LLM-generated counterfactual queries/alternatives; multi-step state prediction handled by the MECM model · Cognitive core of the multi-agent scheduling loop; supports confounder identification and causal verification; generates counterfactual queries, alternative strategies and natural-language decision review reports; interprets dual-cross validation results
- **Avaliação:** Overall operation cost; carbon emissions; Sharpe ratio; policy smoothness; Causal Explainability Score (CES); MECM RMSE/MAE at 1/3/6 h; confidence Pearson correlation and MAE vs human experts; BERTScore; ROUGE-L; fidelity/coherence/informativeness
- **RQ1:** 'LLMs are seamlessly embedded across the entire MCMAS decision loop as cognitive enablers' (C08_02.txt l.223-224); 'a domain-specific LLMs-driven dual-cross evaluation mechanism' integrating 'process mining and counterfactual causal inference' (l.149-155).
- **RQ3:** 'MCMAS reduced total operation costs by approximately 37.04 %, decreased carbon emissions by 45.19 %, and improved the Sharpe Ratio by 37.3 %' (C08_02.txt l.744-747); 'correlation coefficient of 0.96 with an error as low as 0.42' (l.990-992).
- **RQ4:** 'the chain of thought (COT) process lacks formal verification, requiring further constraints and auditing' (C08_02.txt l.1043-1045); 'their transferability must be verified across industries and diverse configurations' (l.1048-1050).
- **Localizador:** C08_02.txt l.42-49 (abstract); l.149-155; l.221-226; l.318-327; l.389-396; l.517-556; l.571-588; l.592-607; l.973-987; l.990-1025; l.1043-1065; Table 5 p.461; Table 8 p.465

### C08_03 — Trace2Policy: From Expert Behavior Traces to Self-Evolving Decision Agents

- **Decisão:** INCLUDE: full text explicitly positions Trace2Policy against process mining ('discovers activity flows ... but not why'), uses behavior traces/structured records and a BPIC 2012 process-mining decision benchmark, and evaluates LLM-driven rule discovery/refinement in a deployed enterprise setting; relevance is indirect but substantive.
- **Notas/correções:** Full-text review 2026-11-22: arXiv preprint (arXiv:2606.10457v1, 9 Jun 2026) under NeurIPS double-blind review (acknowledgments redacted); authors affiliated with SF Express; cluster metadata otherwise matches. Internal inconsistencies: section 4 reports benchmark_1000 n=993 waybills while Appendix F reports 987; abstract/section 4 claim 3,349 deployed cases while listed benchmark sizes differ; NeurIPS checklist Q2 lists eight limitations while Appendix B enumerates eleven. Figure image files absent from figures/C08_03; Figure_Refs taken from captions only. TAXONOMY RESOLVED: self-evolving externalized decision policies and 'execution form' (compiled Python vs LLM prompt) are not represented in Role/Architecture values [adopted: Symbolic/Compound Orchestration; 'Agent; Code Generator; NL->Code; Self-correcting' used as closest]. TAXONOMY GAP: production data flywheel / natural ground truth from human review has no Evaluation value; 'Human-verified; Case Study' used as closest. TAXONOMY RESOLVED: compliance-specific 'Auditable/Compliant' deployment [adopted: Auditable/Compliant, already in taxonomy; gap era obsoleto].
- **Tarefa PM / papel LLM:** Discovery of interpretable decision rules ('why') from expert behavior traces; structurization/enrichment of trace records; rule-based decision support for audit/compliance; transfer probe on the BPIC 2012 loan-decision event log · VLM/LLM structurizes raw multimodal traces into decision records; LLM distills an initial rule document; LLM-as-optimizer diagnoses errors and refines rules (Auto-EISR); generates compiled Python code; serves as the deployed decision agent
- **Avaliação:** Action accuracy; category accuracy; rejection precision/recall/F1; bootstrap 95% CIs; McNemar exact tests; LLM call rate; API cost per refinement cycle; expert-hours
- **RQ1:** 'Process Mining [Van der Aalst, 2016] discovers activity flows from event logs but not why particular decisions were made' (C08_03.txt l.51-52); 'extract decision policies-the why behind expert actions-from natural work behavior' (l.56-57).
- **RQ3:** 'one-shot distillation plateaus near ~70% on the deployed pool, while eight EISR rounds lift the same rules to 79.6% when compiled into deterministic Python-zero LLM calls at inference' (C08_03.txt l.23-26); 'a 9.8 pp accuracy gap' (l.333-334).
- **RQ4:** 'auditor labels in deployment are observed under agent recommendation, so anchoring may inflate headline accuracies' (C08_03.txt l.532-533); 'Pipeline confidence is not a reliable trigger for selective LLM fallback' (l.919-920).
- **Localizador:** C08_03.txt l.15-35; l.51-57; l.162-169; l.193-196; l.219-224; l.230-272; l.298-323; l.423-432; l.444-477; l.498-519; l.529-537; l.658-682; l.907-925; Table 1 p.6; Table 4 p.8; Table 11 p.19

### C08_04 — CPN-Py: A Python-Based Tool for Modeling and Analyzing Colored Petri Nets

- **Decisão:** INCLUDE (peripheral): full text describes a Python process-mining library with dedicated LLM-based generation/refinement of CPN models through a JSON schema and LLM-assisted XML-to-JSON expression conversion; the LLM+PM link is explicit, though no quantitative LLM evaluation is reported.
- **Notas/correções:** Full-text review 2026-11-22: metadata match (arXiv:2506.12238v1 [cs.DB]; header dated 27 Mar 2025 despite the 2506 identifier). Tool/library paper: LLMs are explicitly integrated for CPN generation/refinement and SML-to-Python conversion, but demonstrated only via illustrative examples, so INCLUDE (peripheral) rather than EXCLUDE. TAXONOMY GAP: Colored Petri Nets / data-aware Petri nets are not an Artifact value; 'Process Models' used as closest. TAXONOMY GAP: tool/library contributions demonstrated by illustrative examples have no dedicated Evaluation value; 'Examples' used as closest.
- **Tarefa PM / papel LLM:** Process discovery from event logs and decision mining via PM4Py integration; stochastic replay; conformance checking on generated logs; object-centric event log (OCEL) generation; LLM-based generation/refinement of Colored Petri Net models · Co-designer that generates, interprets or modifies JSON CPN specifications from natural-language descriptions; LLM-assisted Standard ML to Python conversion of guards and arc expressions
- **RQ1:** 'offers a dedicated JSON-based interchange format that can be consumed or refined by large language models (LLMs) such as GPT-4-like systems' (C08_04.txt l.104-106); 'LLMs may produce an initial CPN in JSON. Later, that model can be validated or refined by humans' (l.185-188).
- **RQ4:** 'Although LLMs have limitations (e.g., potential errors in domain logic, lack of deep semantic understanding), they can provide rapid prototyping assistance or serve as a basis for iterative refinement by human experts' (C08_04.txt l.159-161); 'While not foolproof, this approach can accelerate early-stage modeling' (l.627-629).
- **Localizador:** C08_04.txt l.16-30; l.100-110; l.155-164; l.178-190; l.372-383; l.426-448; l.464-480; l.619-629; l.641-655; l.657-669; Fig.1 p.2

## Excluídos por indisponibilidade de full text

| ID | Ordem | Título | Motivo |
|---|---:|---|---|
| C08_05 | 3 | Performance Evaluation of LLMs for Generating and Enriching Application Behavioural Automata | Full text unavailable |

## Evidências para as RQs

### RQ1 — casos de uso documentados

- **C08_01:** 'The software is instrumented by an LLM, which bridges the high-level design with the low-level structure and control-flow of the software' (C08_01.txt l.102-104); 'The instrumentation technique is based on Large Language Models (LLMs)' (l.135-136).
- **C08_02:** 'LLMs are seamlessly embedded across the entire MCMAS decision loop as cognitive enablers' (C08_02.txt l.223-224); 'a domain-specific LLMs-driven dual-cross evaluation mechanism' integrating 'process mining and counterfactual causal inference' (l.149-155).
- **C08_03:** 'Process Mining [Van der Aalst, 2016] discovers activity flows from event logs but not why particular decisions were made' (C08_03.txt l.51-52); 'extract decision policies-the why behind expert actions-from natural work behavior' (l.56-57).
- **C08_04:** 'offers a dedicated JSON-based interchange format that can be consumed or refined by large language models (LLMs) such as GPT-4-like systems' (C08_04.txt l.104-106); 'LLMs may produce an initial CPN in JSON. Later, that model can be validated or refined by humans' (l.185-188).

### RQ2 — taxonomia observada em C08

| Dimensão | Valores observados |
|---|---|
| Task | Anomaly Detection, Conformance, Discovery, Log Extraction/Enrichment, Recommendation |
| Role | Agent, Annotator, Code Generator, Hypothesis Generator, Interpreter, Report Writer |
| Grounding | Artifact-grounded, Auditable, Code-verified, Human-verified, Self-correcting |
| Deployment | Auditable/Compliant, Cloud/API, Enterprise, High-stakes, Local/Private, Open-source, Prototype |
| Evaluation | Benchmark, Case Study, Examples, Expert Review, PM Metrics, Text Quality, Uncertainty/Confidence |
| Architecture | Abstraction-based, Fine-tuning, Human-in-the-loop, Multi-agent, NL→Code, Prompt-only, RAG, Symbolic/Compound Orchestration, Tool-augmented |
| Artifact | DFGs, Event Logs, OCEL, Process Models, Reports |

**Gaps de vocabulário sinalizados:**

- TAXONOMY GAP: Causal Explainability Score has no Evaluation value; TAXONOMY RESOLVED: confidence-vs-expert correlation has no Evaluation value [adopted: Uncertainty/Confidence]
- Colored Petri Nets / data-aware Petri nets are not an Artifact value
- causal intervention/confounder identification and counterfactual verification of decisions are not covered by the Grounding values
- TAXONOMY RESOLVED: compliance-specific 'Auditable/Compliant' deployment has no distinct value [adopted: Auditable/Compliant, already in taxonomy; gap era obsoleto]
- production data flywheel / natural ground truth from human review has no Evaluation value
- TAXONOMY RESOLVED: self-evolving externalized decision policies and 'execution form' (compiled Python vs LLM prompt) are not represented in Role/Architecture values [adopted: Symbolic/Compound Orchestration]
- software runtime monitoring / fuzzy runtime verification and control-flow coverage as an instrumentation-quality metric are not explicit taxonomy values
- tool/library contributions demonstrated by illustrative examples have no dedicated Evaluation value

### RQ3 — avaliação, métricas e benchmarks

- **C08_01:** 'up to 82.849% control-flow coverage ... 95.957% F1-score and 93.669% AUC' (C08_01.txt l.46-49; l.1003-1005); 'Kruskal-Wallis test p-values: p_Fitness < 0.001, p_Coverage < 0.001' (l.805).
- **C08_02:** 'MCMAS reduced total operation costs by approximately 37.04 %, decreased carbon emissions by 45.19 %, and improved the Sharpe Ratio by 37.3 %' (C08_02.txt l.744-747); 'correlation coefficient of 0.96 with an error as low as 0.42' (l.990-992).
- **C08_03:** 'one-shot distillation plateaus near ~70% on the deployed pool, while eight EISR rounds lift the same rules to 79.6% when compiled into deterministic Python-zero LLM calls at inference' (C08_03.txt l.23-26); 'a 9.8 pp accuracy gap' (l.333-334).

### RQ4 — desafios em aberto

- **C08_01:** 'LLMs exhibit non-deterministic behavior that produces different outputs for the same prompt' (C08_01.txt l.1081-1083); 'the transferability of our methodology to other domains is predicated on four prerequisites' (l.1021-1022).
- **C08_02:** 'the chain of thought (COT) process lacks formal verification, requiring further constraints and auditing' (C08_02.txt l.1043-1045); 'their transferability must be verified across industries and diverse configurations' (l.1048-1050).
- **C08_03:** 'auditor labels in deployment are observed under agent recommendation, so anchoring may inflate headline accuracies' (C08_03.txt l.532-533); 'Pipeline confidence is not a reliable trigger for selective LLM fallback' (l.919-920).
- **C08_04:** 'Although LLMs have limitations (e.g., potential errors in domain logic, lack of deep semantic understanding), they can provide rapid prototyping assistance or serve as a basis for iterative refinement by human experts' (C08_04.txt l.159-161); 'While not foolproof, this approach can accelerate early-stage modeling' (l.627-629).

## Manifesto de figuras (C08)

- Diretório: `figures/C08_<ID>/` com PNGs extraídos por `pdfimages -png`.
- Status padrão: `caption-only`; nenhuma figura foi interpretada por visão.

| ID | Figuras/Tabelas | Status |
|---|---|:--:|
| C08_01 | Fig.1 p.2 methodology; Fig.6 p.8 three-phase methodology; Fig.9 p.12 fitness distributions and top-5 misalignments; Fig.10 p.14 metrics and ROC; Fig.11 p.14 inter-LLM ROC; Table 3 p.12; Table 4 p.13 | caption-only |
| C08_02 | Fig.1 p.452 traditional vs MCMAS; Fig.2 p.454 architecture; Fig.4 p.457 LLMs-driven dual-cross evaluation; Fig.6 p.462 causal heatmaps; Fig.8 p.465 confidence scores; Table 5 p.461; Table 8 p.465 | caption-only |
| C08_03 | Fig.1 p.3 five-phase pipeline; Fig.2 p.6 LLM call rate vs accuracy; Fig.3 p.18 EISR per-round convergence; Table 1 p.6; Table 4 p.8; Table 11 p.19 | caption-only |
| C08_04 | Fig.1 p.2 tool feature overview (LLM-based creation/refinement); Fig.3 p.7 discovery from logs with decision mining; Fig.5 p.10 CPN XML to JSON conversion | caption-only |
