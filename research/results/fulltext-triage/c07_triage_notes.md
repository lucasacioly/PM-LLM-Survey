# Triagem de full text — C07

**Rótulo:** 8 papers: guidelines, checking medical, textual, normative, algorithms, traces

**Status:** Concluído em 2026-11-22

**Base:** 131 registros da etapa 16; C07 possui 8 artigos neste recorte. 6 com PDF disponível foram lidos por completo; 2 sem PDF foram excluídos por decisão prévia.

## Critérios

- Full text disponível: leitura integral do `.txt` gerado por `pdftotext -layout`; decisão registrada em `Decision_Rationale`.
- Sem PDF: `EXCLUDE` com `Exclusion_Reason = Full text unavailable`; IDs sequenciais alocados após os artigos com PDF.
- Codificação RQ2: valores restritos ao vocabulário de `new.txt`; artigos fora do escopo são `EXCLUDE` com justificativa.
- Evidência visual: legendas e manifesto; PNGs extraídos com `pdfimages`, sem interpretação por visão.

## Ordem de leitura e decisões

| ID | Ordem | Decisão | Título |
|---|---:|:--:|---|
| C07_01 | 1 | INCLUDE | From Discharge Letters to Process Traces with LLMs: A Human-in-the-Loop Pipeline |
| C07_02 | 3 | INCLUDE | LLM-Orchestrated Conformance Checking in Stroke Care Without Computer-Interpretable Guidelines |
| C07_03 | 5 | INCLUDE | Multimodal predictive process monitoring and its application to explainable clinical pathways |
| C07_04 | 6 | INCLUDE | Checking Medical Process Conformance by Exploiting LLMs |
| C07_05 | 7 | INCLUDE | Exploiting LLMs for Supporting Conformance Checking on Medical Processes |
| C07_06 | 8 | INCLUDE | Surgery AI: Multimodal Process Mining and Mixed Reality for Real-time Surgical Conformance Checking and Guidance |
| C07_07 | 2 | EXCLUDE | LLM-Assisted Conformance Checking for Medical Processes |
| C07_08 | 4 | EXCLUDE | Multimodal Interpretable Feedback for Phlebotomy Training: A Conformance-Oriented Prototype with Time-Aligned Video and LLM-Based Reports |

## Decisões por artigo

### C07_01 — From Discharge Letters to Process Traces with LLMs: A Human-in-the-Loop Pipeline

- **Decisão:** Full text confirms task-specific LLM prompting to produce PM-ready XES traces from clinical narratives with expert validation; direct LLM application to process mining.
- **Notas/correções:** Full-text review 2026-11-22: abstract reports 466 letters (l.30) whereas the discussion reports 463 (l.78); LLM is OpenAI GPT-5 (l.65); venue vol.336, pp.1037-1038. TAXONOMY RESOLVED: ontology/terminology grounding (SNOMED-CT plus lexical-variant dictionary) is not covered by the Grounding values. [adopted: Ontology/Schema-grounded] TAXONOMY GAP: SNOMED-CT-aligned clinical event dictionary as an artifact beyond Metadata.
- **Tarefa PM / papel LLM:** Converts unstructured clinical discharge letters into temporally ordered, SNOMED-CT-aligned XES process traces for PM; expert validation and iterative refinement of the extraction configuration. · Task-specific prompting of OpenAI GPT-5 to annotate/extract clinical events and emit XES traces; a neurologist validates traces and refines the event dictionary and prompt.
- **Avaliação:** Ontological normalization reduced event types from more than 4,000 to about 40; clinician trace approval used as quality check; no formal PM-quality or accuracy metric reported.
- **RQ1:** 'modular human-in-the-loop pipeline that converts unstructured discharge letters into process-mining-ready event traces' (C07_01.txt l.26-31)
- **RQ3:** 'reduction from more than 4,000 to about 40 event types' (C07_01.txt l.78-79)
- **RQ4:** 'LLM may adjust or infer timestamps which could not be completely accurate' (C07_01.txt l.76-77)
- **Localizador:** C07_01.txt l.26-32, l.35-47, l.49-71, l.73-84; Fig.1 p.1038

### C07_02 — LLM-Orchestrated Conformance Checking in Stroke Care Without Computer-Interpretable Guidelines

- **Decisão:** Full text describes an implemented orchestrated-LLM conformance-checking pipeline tested on real stroke data with TCI results; clearly LLM applied to PM.
- **Notas/correções:** Full-text review 2026-11-22: arXiv:2606.09489v1 (8 Jun 2026); authors explicitly state the architecture is not (yet) agentic (l.144-146); RAG/SNOMED-CT and LLM-as-a-Judge are future work only. TAXONOMY RESOLVED: multi-LLM orchestration/compound AI pipelines (chain of specialized LLMs plus a symbolic module) is not captured by Multi-agent or Tool-augmented [adopted: Symbolic/Compound Orchestration]. TAXONOMY RESOLVED: terminology grounding through a learned activity synonym reference list. [adopted: Ontology/Schema-grounded]
- **Tarefa PM / papel LLM:** Medical conformance checking of patient traces against normative rules extracted from a textual clinical guideline; also XES trace extraction from discharge letters. · Five orchestrated LLMs: trace extraction (Gemini 2.5 Flash), rule extraction (NotebookLM), rule filtering (Gemini 2.5 Flash), rule-to-Python coding (Gemini 2.5 Flash), rule refinement (Gemini 3 Pro-Preview); physician refines rules/prompts.
- **Avaliação:** Trace Conformance Indicator (TCI) per rule; more than 86% of traces conformant over 50 rules; 20% random subsample of extracted traces validated by medical experts; illustrative rules with TCI 62% and 6%.
- **RQ1:** 'orchestration of Large Language Models to support medical conformance checking directly from unstructured clinical and guideline texts' (C07_02.txt l.14-24)
- **RQ3:** 'more than 86% were conformant to the clinical guideline' (C07_02.txt l.471-472)
- **RQ4:** 'Patient data cannot be made available, due to privacy reasons' (C07_02.txt l.411-412)
- **Localizador:** C07_02.txt l.9-31, l.81-102, l.162-270, l.373-412, l.471-509; Fig.1 p.4; Fig.2 p.5; Fig.3 p.7; Fig.4 p.8

### C07_03 — Multimodal predictive process monitoring and its application to explainable clinical pathways

- **Decisão:** Full text shows fine-tuned foundation language/vision models applied to predictive process monitoring on EHR event logs; within LLM+PM scope despite the classification focus.
- **Notas/correções:** Full-text review 2026-11-22: venue Information Systems 139 (2026) 102698; no metadata error found in cluster/manifest. TAXONOMY RESOLVED: multimodal event-log artifacts (X-ray images, planned audio/video) are not covered by the Artifact values. [adopted: Multimodal Artifacts] TAXONOMY GAP: explainability via Integrated Gradients as a distinct grounding/auditability strategy beyond Auditable.
- **Tarefa PM / papel LLM:** Multimodal predictive process monitoring: COVID-19 mortality outcome prediction from EHR traces combining chest X-rays with semantic stories of clinical events, plus XAI explanations of predictions. · Fine-tuned foundation LLMs (ClinicalBert, GPT-2, Bert-medium, RoBerta) encode the textual semantic-story modality; the FLAVA vision-language foundation model jointly encodes image and text for outcome prediction.
- **Avaliação:** FDeath, FHome, AUC, AUCPR, Overall Accuracy, macro-F; number of parameters; training and inference time; MEDUSA FDeath 64.52, AUC 83.37, OA 78.29, macro-F 74.44; ablation and global/local IG explanation analyses.
- **RQ1:** 'first MM-PPM framework that predicts clinical process evolution by jointly leveraging event data, textual narratives, and medical images' (C07_03.txt l.90-92)
- **RQ3:** 'MEDUSA outperforms the unimodal baselines in all accuracy metrics' (C07_03.txt l.701-703)
- **RQ4:** 'does not analyze the uncertainty of risk estimates, which is critical for translating academic research into clinical practice' (C07_03.txt l.1002-1003)
- **Localizador:** C07_03.txt l.13-47, l.100-148, l.181-217, l.410-459, l.533-611, l.733-755, l.1002-1011; Fig.1 p.3; Tables 5-7 p.9-11

### C07_04 — Checking Medical Process Conformance by Exploiting LLMs

- **Decisão:** Full text reports an implemented LLM-assisted conformance-checking tool with real stroke-log experiments and a miner comparison; direct LLM+PM contribution.
- **Notas/correções:** Full-text review 2026-11-22: extended journal version (Appl. Sci. 15(18), 10184) of the short LNAI paper C07_05; CE 7 overlap to be judged by maintainers. TAXONOMY RESOLVED: text-extracted IF-THEN normative rules as an artifact between Metadata and Process Models. [adopted: Rule/SOP-grounded; Normative Rules/Declarative Constraints] TAXONOMY GAP: Path Conformance Indicator as a discovery-quality metric beyond the four standard PM metrics.
- **Tarefa PM / papel LLM:** Conformance checking of patient traces against guideline-derived rules via the Trace Conformance Indicator (TCI); process-discovery algorithm evaluation via the Path Conformance Indicator (PCI). · ChatGPT-4o extracts IF-THEN rules from the textual guideline; ChatGPT o3-mini-high translates the validated rules into executable Python; a medical expert checks rule validity.
- **Avaliação:** TCI for Rules 1-5 per hospital (Rule 1: 100/81.25/83.33/79.69%; Rule 2 low throughout); PCI versus TCI for three miners; two-proportion hypothesis test (95% confidence vs Alpha Miner, 80% vs SIM); Replay Fitness, Generalization, Simplicity, Precision.
- **RQ1:** 'first one which resorts to LLMs for extracting rules for conformance checking, by analyzing a normative model which is not computer-interpretable' (C07_04.txt l.189-192)
- **RQ3:** 'Heuristic Miner is significantly more accurate than Alpha Miner with a confidence of 95%' (C07_04.txt l.720-722)
- **RQ4:** 'need to test the robustness of rule extraction across different LLMs' (C07_04.txt l.767)
- **Localizador:** C07_04.txt l.80-108, l.219-230, l.337-362, l.526-572, l.585-648, l.710-722, l.764-822; Fig.1 p.5; Tables 1-7 p.9-13

### C07_05 — Exploiting LLMs for Supporting Conformance Checking on Medical Processes

- **Decisão:** Full text presents an LLM-based rule extraction and conformance-checking method evaluated on real stroke logs; clearly LLM applied to PM, though preliminary.
- **Notas/correções:** Full-text review 2026-11-22: short 4-page LNAI 15735 pp.224-229 conference version largely overlapping C07_04 (Appl. Sci. 2025, 15, 10184); 9 hospitals/2 rules here versus 4 hospitals/5 rules in the journal version; CE 7 overlap to be judged by maintainers. TAXONOMY RESOLVED: text-extracted IF-THEN normative rules as an artifact between Metadata and Process Models. [adopted: Rule/SOP-grounded; Normative Rules/Declarative Constraints]
- **Tarefa PM / papel LLM:** Conformance checking of patient traces against normative rules extracted from a textual stroke guideline using an LLM, quantified by the Trace Conformance Indicator. · ChatGPT-4o with Canvas extracts rules in natural-language IF-THEN form and converts them into Python code; a medical expert performs the semantic check of the rules.
- **Avaliação:** Table 1 TCI per hospital for Rule 1 and Rule 2; averages 84.9% (Rule 1) and 86.4% (Rule 2); high conformance interpreted in light of Stroke Center status.
- **RQ1:** 'the first one which resorts to LLMs for conformance checking, thus allowing users to exploit a normative model which is not computer interpretable' (C07_05.txt l.207-209)
- **RQ3:** 'conformance is high in all hospitals (with a very few exceptions)' (C07_05.txt l.176-177)
- **RQ4:** 'the medical expert, who also verified the absence of hallucinations and the relevance from the point of view of medical knowledge' (C07_05.txt l.169-171)
- **Localizador:** C07_05.txt l.17-30, l.44-57, l.91-136, l.139-198, l.203-214; Fig.1 p.3; Table 1 p.4

### C07_06 — Surgery AI: Multimodal Process Mining and Mixed Reality for Real-time Surgical Conformance Checking and Guidance

- **Decisão:** Full text describes an LLM-prompting-based multimodal PM approach for surgical conformance checking; included despite the conceptual status and absent evaluation.
- **Notas/correções:** Full-text review 2026-11-22: CEUR-WS vol.4030 pp.48-55 (ZEUS 2025); conceptual/proposal paper, evaluation only planned in Sec.4 and no empirical results. TAXONOMY RESOLVED: multimodal sensor artifacts (gaze, instrument and vitals streams) and MR spatial overlays are not covered by the Artifact values [adopted: Multimodal Artifacts]. TAXONOMY RESOLVED: hybrid symbolic-LLM conformance architecture with RAG-backed process models is not captured by existing Architecture labels. [adopted: Symbolic/Compound Orchestration]
- **Tarefa PM / papel LLM:** Real-time surgical conformance checking comparing multimodal as-is sensor data to a BPMN reference model; deviation alerts, guidance and querying of monitored surgical aspects. · Conversational engine driven by chain-of-thought prompting: parses sensor events in the BPMN context, generates feedback prompts, solicits clarifications and proposes revised BPMN snippets.
- **Avaliação:** Proposed only: Annotation Accuracy, Temporal Consistency, Process Conformance (deviation frequency, critical event misclassification) and cross-modality robustness; no results reported.
- **RQ1:** 'end-to-end methodology for real-time surgical conformance checking that uses multimodal process mining, mixed reality (MR), and large language model (LLM) prompting' (C07_06.txt l.8-10)
- **RQ3:** 'We propose a multi-faceted evaluation framework, leveraging established surgical video datasets' (C07_06.txt l.313-315)
- **RQ4:** 'Inaccuracies in sensor data (e.g., video feeds, gaze tracking)' (C07_06.txt l.353-354)
- **Localizador:** C07_06.txt l.8-20, l.29-49, l.110-139, l.163-179, l.209-239, l.313-333, l.353-360; Fig.1 p.50; Table 1 p.52

## Excluídos por indisponibilidade de full text

| ID | Ordem | Título | Motivo |
|---|---:|---|---|
| C07_07 | 2 | LLM-Assisted Conformance Checking for Medical Processes | Full text unavailable |
| C07_08 | 4 | Multimodal Interpretable Feedback for Phlebotomy Training: A Conformance-Oriented Prototype with Time-Aligned Video and LLM-Based Reports | Full text unavailable |

## Evidências para as RQs

### RQ1 — casos de uso documentados

- **C07_01:** 'modular human-in-the-loop pipeline that converts unstructured discharge letters into process-mining-ready event traces' (C07_01.txt l.26-31)
- **C07_02:** 'orchestration of Large Language Models to support medical conformance checking directly from unstructured clinical and guideline texts' (C07_02.txt l.14-24)
- **C07_03:** 'first MM-PPM framework that predicts clinical process evolution by jointly leveraging event data, textual narratives, and medical images' (C07_03.txt l.90-92)
- **C07_04:** 'first one which resorts to LLMs for extracting rules for conformance checking, by analyzing a normative model which is not computer-interpretable' (C07_04.txt l.189-192)
- **C07_05:** 'the first one which resorts to LLMs for conformance checking, thus allowing users to exploit a normative model which is not computer interpretable' (C07_05.txt l.207-209)
- **C07_06:** 'end-to-end methodology for real-time surgical conformance checking that uses multimodal process mining, mixed reality (MR), and large language model (LLM) prompting' (C07_06.txt l.8-10)

### RQ2 — taxonomia observada em C07

| Dimensão | Valores observados |
|---|---|
| Task | Anomaly Detection, Conformance, Discovery, Log Extraction/Enrichment, Prediction |
| Role | Annotator, Code Generator, Interface, Interpreter |
| Grounding | Artifact-grounded, Auditable, Code-verified, Human-verified, Ontology/Schema-grounded, Rule/SOP-grounded |
| Deployment | Cloud/API, High-stakes, Open-source, Prototype |
| Evaluation | Benchmark, Case Study, Examples, Expert Review, PM Metrics |
| Architecture | Abstraction-based, Fine-tuning, Human-in-the-loop, NL→Code, Prompt-only, RAG, Symbolic/Compound Orchestration, Tool-augmented |
| Artifact | Event Logs, Metadata, Multimodal Artifacts, Normative Rules/Declarative Constraints, Process Models, Visualizations |

**Gaps de vocabulário sinalizados:**

- TAXONOMY RESOLVED: multi-LLM orchestration/compound AI pipelines (chain of specialized LLMs plus a symbolic module) is not captured by Multi-agent or Tool-augmented [adopted: Symbolic/Compound Orchestration]. TAXONOMY RESOLVED: terminology grounding through a learned activity synonym reference list. [adopted: Ontology/Schema-grounded]
- TAXONOMY RESOLVED: multimodal event-log artifacts (X-ray images, planned audio/video) are not covered by the Artifact values. [adopted: Multimodal Artifacts] TAXONOMY GAP: explainability via Integrated Gradients as a distinct grounding/auditability strategy beyond Auditable.
- TAXONOMY RESOLVED: multimodal sensor artifacts (gaze, instrument and vitals streams) and MR spatial overlays are not covered by the Artifact values [adopted: Multimodal Artifacts]. TAXONOMY RESOLVED: hybrid symbolic-LLM conformance architecture with RAG-backed process models is not captured by existing Architecture labels. [adopted: Symbolic/Compound Orchestration]
- TAXONOMY RESOLVED: ontology/terminology grounding (SNOMED-CT plus lexical-variant dictionary) is not covered by the Grounding values. [adopted: Ontology/Schema-grounded] TAXONOMY GAP: SNOMED-CT-aligned clinical event dictionary as an artifact beyond Metadata.
- TAXONOMY RESOLVED: text-extracted IF-THEN normative rules as an artifact between Metadata and Process Models. [adopted: Rule/SOP-grounded; Normative Rules/Declarative Constraints]
- TAXONOMY RESOLVED: text-extracted IF-THEN normative rules as an artifact between Metadata and Process Models. [adopted: Rule/SOP-grounded; Normative Rules/Declarative Constraints] TAXONOMY GAP: Path Conformance Indicator as a discovery-quality metric beyond the four standard PM metrics.

### RQ3 — avaliação, métricas e benchmarks

- **C07_01:** 'reduction from more than 4,000 to about 40 event types' (C07_01.txt l.78-79)
- **C07_02:** 'more than 86% were conformant to the clinical guideline' (C07_02.txt l.471-472)
- **C07_03:** 'MEDUSA outperforms the unimodal baselines in all accuracy metrics' (C07_03.txt l.701-703)
- **C07_04:** 'Heuristic Miner is significantly more accurate than Alpha Miner with a confidence of 95%' (C07_04.txt l.720-722)
- **C07_05:** 'conformance is high in all hospitals (with a very few exceptions)' (C07_05.txt l.176-177)
- **C07_06:** 'We propose a multi-faceted evaluation framework, leveraging established surgical video datasets' (C07_06.txt l.313-315)

### RQ4 — desafios em aberto

- **C07_01:** 'LLM may adjust or infer timestamps which could not be completely accurate' (C07_01.txt l.76-77)
- **C07_02:** 'Patient data cannot be made available, due to privacy reasons' (C07_02.txt l.411-412)
- **C07_03:** 'does not analyze the uncertainty of risk estimates, which is critical for translating academic research into clinical practice' (C07_03.txt l.1002-1003)
- **C07_04:** 'need to test the robustness of rule extraction across different LLMs' (C07_04.txt l.767)
- **C07_05:** 'the medical expert, who also verified the absence of hallucinations and the relevance from the point of view of medical knowledge' (C07_05.txt l.169-171)
- **C07_06:** 'Inaccuracies in sensor data (e.g., video feeds, gaze tracking)' (C07_06.txt l.353-354)

## Manifesto de figuras (C07)

- Diretório: `figures/C07_<ID>/` com PNGs extraídos por `pdfimages -png`.
- Status padrão: `caption-only`; nenhuma figura foi interpretada por visão.

| ID | Figuras/Tabelas | Status |
|---|---|:--:|
| C07_01 | Fig.1 p.1038 workflow-pipeline | caption-only |
| C07_02 | Fig.1 p.4 orchestrated pipeline; Fig.2 p.5 prompt template; Fig.3 p.7 generated Python rule; Fig.4 p.8 conformance results | caption-only |
| C07_03 | Fig.1 p.3 MEDUSA pipeline; Fig.4 p.11 modality importance; Fig.5 p.12 X-ray IG heatmaps; Fig.6 p.13 text IG heatmaps; Fig.7 p.13 local Home; Fig.8 p.13 local Death | caption-only |
| C07_04 | Fig.1 p.5 architecture; Fig.2 p.7 generated Python code; Fig.3 p.7 compliant trace; Table 2 p.9 TCI; Tables 4-6 p.12 PCI; Table 7 p.13 discovery metrics | caption-only |
| C07_05 | Fig.1 p.3 main steps; Table 1 p.4 conformant traces per hospital | caption-only |
| C07_06 | Fig.1 p.50 shallow/deep feedback and pipeline; Table 1 p.52 aspects to monitor | caption-only |
