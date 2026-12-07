# Triagem de full text — C02

**Rótulo:** 24 papers: predictive, monitoring, predictive monitoring, prediction, activity, semantic

**Status:** Concluído em 2026-11-22

**Base:** 131 registros da etapa 16; C02 possui 24 artigos neste recorte. 20 com PDF disponível foram lidos por completo (19 INCLUDE e 1 EXCLUDE por escopo: `C02_01`); 4 sem PDF foram excluídos (3 por decisão prévia e `C02_04` após falha de recuperação).

## Critérios

- Full text disponível: leitura integral do `.txt` gerado por `pdftotext -layout`; decisão registrada em `Decision_Rationale`.
- Sem PDF: `EXCLUDE` com `Exclusion_Reason = Full text unavailable`; IDs sequenciais alocados após os artigos com PDF.
- Codificação RQ2: valores restritos ao vocabulário de `new.txt`; artigos fora do escopo são `EXCLUDE` com justificativa.
- Evidência visual: legendas e manifesto; PNGs extraídos com `pdfimages`, sem interpretação por visão.

## Ordem de leitura e decisões

| ID | Ordem | Decisão | Título |
|---|---:|:--:|---|
| C02_01 | 2 | EXCLUDE | An In-Context Foundation Model for Predictive Process Monitoring on Event Logs |
| C02_02 | 3 | INCLUDE | Efficient Online Continual Foundation Model Fine-Tuning for Predictive Process Monitoring |
| C02_03 | 4 | INCLUDE | Enhancing next activity prediction in process mining with Retrieval-Augmented Generation |
| C02_04 | 5 | EXCLUDE | Enhancing Predictive Process Monitoring on Small-Scale Event Logs Using LLMs |
| C02_05 | 6 | INCLUDE | GRAG4PM: Graph Retrieval Augmented Generation Framework Adapted for Process Mining |
| C02_06 | 7 | INCLUDE | IoT Miner – Intelligent Extraction of Event Logs from Sensor Data for Process Mining |
| C02_07 | 8 | INCLUDE | MEGAEL: automated multimodal event generation for IoT-driven process mining using generative AI |
| C02_08 | 9 | INCLUDE | Multimodal Zero-Shot Activity Recognition for Process Mining of Robotic Systems |
| C02_09 | 10 | INCLUDE | Predicting Benefits from Event Logs using Generative AI |
| C02_10 | 11 | INCLUDE | PRISMA: Physically-Aware Reasoning and Intelligent Semantic Mining Architecture for IoT Process Discovery Using Deep Learning and Large Language Models |
| C02_11 | 12 | INCLUDE | An Adaptive Multi-Agent Framework for Semantic-Aware Process Mining |
| C02_12 | 13 | INCLUDE | Domain Adaptation of LLMs for Process Data |
| C02_13 | 15 | INCLUDE | Enhancing Predictive Process Monitoring Using Semantic Information |
| C02_14 | 16 | INCLUDE | ExOAR: Expert-Guided Object and Activity Recognition from Textual Data |
| C02_15 | 17 | INCLUDE | LLM-Based Event Abstraction and Integration for IoT-Sourced Logs |
| C02_16 | 18 | INCLUDE | LLMs that Understand Processes: Instruction-tuning for Semantics-Aware Process Mining |
| C02_17 | 19 | INCLUDE | Next timestamp prediction in business process monitoring using large language models |
| C02_18 | 20 | INCLUDE | Straight Outta Logs: Can Large Language Models Overcome Preprocessing in Next Event Prediction? |
| C02_19 | 21 | INCLUDE | Evaluating the Ability of LLMs to Solve Semantics-Aware Process Mining Tasks |
| C02_20 | 22 | INCLUDE | LLMs and Process Mining: Challenges in RPA |
| C02_21 | 24 | INCLUDE | Work Tagger: A Labelling Companion |
| C02_22 | 1 | EXCLUDE | A Systematic Review of Generative AI Applications in Process Mining: Techniques, Challenges, and Future Directions |
| C02_23 | 14 | EXCLUDE | Enhancement of Low-Level Event Abstraction with Large Language Models (LLMs) |
| C02_24 | 23 | EXCLUDE | SWDG: Service Workflow Deep Generation Using Large Language Model and Graph Neural Network |

## Decisões por artigo

### C02_01 — An In-Context Foundation Model for Predictive Process Monitoring on Event Logs

- **Decisão:** Excluded after full-text verification because the proposed model is an event-log-native transformer foundation model, not an LLM-based PM method.
- **Notas/correções:** Full-text review 2026-11-22: Excluded as non-LLM foundation model for PPM. Manifest had empty Authors/Source_Path/Text_Path; metadata recovered from full text. Text indicates TechRxiv preprint posted 20 Dec 2025 (C02_01.txt l.1-3,42-43,55-68), while manifest lists IEEE Access 2026.
- **Localizador:** C02_01.txt l.18-38,58-92,131-157,1693-1713

### C02_02 — Efficient Online Continual Foundation Model Fine-Tuning for Predictive Process Monitoring

- **Decisão:** INCLUDE: LLM/foundation model applied to predictive process monitoring.
- **Notas/correções:** Full-text review 2026-11-22: COMPASS is the actual method name; the stray line 'CONAP-LLM: Continual Online Ne' at l.84 is OCR noise. TAXONOMY RESOLVED: Predictor/Forecaster role (FM used as online next-activity predictor; Interpreter is the nearest controlled role). [adopted: Predictor/Forecaster]
- **Tarefa PM / papel LLM:** Predictive process monitoring: next-activity prediction under recurrent concept drift · Foundation model adapted with PEFT/LoRA as an online continual next-activity predictor
- **Avaliação:** Average accuracy; per-window accuracy at given index; end-to-end runtime; memory consumption; paired two-sided t-test
- **RQ1:** 'the first framework for online continual fine-tuning' (C02_02.txt l.129-131); 'we focus on next activity prediction as a representative task' (C02_02.txt l.121-122)
- **RQ3:** 'gains of up to 19%' (C02_02.txt l.755-757); 'five repetitions with different seeds' (C02_02.txt l.459-460)
- **RQ4:** 'semantic transfer of language pretraining into integer-tokenized activities remains untested' (C02_02.txt l.760-761); 'evaluation is limited to next activity prediction only' (C02_02.txt l.761-762)
- **Localizador:** C02_02.txt l.121-130; l.427-450; l.459-462; l.518-520; l.747-762; Table 2 p.11; Fig.3 p.12; Fig.4 p.13

### C02_03 — Enhancing next activity prediction in process mining with Retrieval-Augmented Generation

- **Decisão:** Included because the paper directly applies RAG-augmented LLMs to next-activity prediction in process mining and evaluates them against PPM baselines.
- **Notas/correções:** Full-text review 2026-11-22: metadata largely consistent; article is Information Systems 137 (2026) 102642 and was available online 3 Nov 2025. TAXONOMY RESOLVED: retriever/predictor role and data-attribute-aware retrieval grounding are not cleanly represented by the controlled roles and grounding values. [adopted: Predictor/Forecaster; Ontology/Schema-grounded]
- **Tarefa PM / papel LLM:** Next activity prediction in predictive process monitoring using past traces and event attributes · Interpreter
- **Avaliação:** Accuracy; macro precision; macro recall; macro F1-score; total and per-inference time; earliness by prefix interval; Friedman and Nemenyi tests; fine-tuning ablation
- **RQ1:** 'first approach to next activity prediction that leverages RAG to enhance the predictions generated by the LLM' (C02_03.txt l.87-89); 'framework leverages in-context learning (ICL) and retrieval-augmented generation (RAG)' (C02_03.txt l.80-86)
- **RQ3:** 'incorporating contextual information significantly enhances performance' (C02_03.txt l.601-610); 'Friedman test ... returned a value of 25.56 with a p-value of 1.18 x 10-5' (C02_03.txt l.1045-1052)
- **RQ4:** 'effectiveness diminishes in logs with frequent interleaving activities' (C02_03.txt l.1180-1182); 'does not explicitly address concept drift' (C02_03.txt l.1180-1185)
- **Localizador:** C02_03.txt l.13-15,80-89,284-298,325-331,363-367,375-389,421-430,446-456,551-639,671-745,791-829,1012-1110,1116-1201,1221-1245

### C02_04 — Enhancing Predictive Process Monitoring on Small-Scale Event Logs Using LLMs

- **Decisão:** EXCLUDE — `Full text unavailable` after recovery attempts; the mapped PDF belonged to another record.
- **Notas/correções:** Full-text review 2026-11-22: DOI `10.1007/978-3-032-02929-4_16` is closed in OpenAlex (no OA URL), the Springer Crossref link is similarity-checking only, and the Padua handle returned HTTP 403. The previously mapped PDF was the C02_13 paper by Yuan et al.; the old `C02_04.txt` was byte-identical (SHA-256 `90c296770c13fd4fb33536a26261fa10692c20ca7a8a1e3a397378b8dc6a2ef7`) to `C02_13.txt`. Text and figures were moved to `research/results/fulltext-triage/quarantine/`. Master metadata retained; no RQ coding performed.

### C02_05 — GRAG4PM: Graph Retrieval Augmented Generation Framework Adapted for Process Mining

- **Decisão:** INCLUDE: LLM/RAG applied to process mining tasks and enterprise workflow reasoning.
- **Notas/correções:** Full-text review 2026-11-22: cluster uses author initials; full text gives Xiaohan Su; Bin Liang; Zhidong Li; Yifei Dong; Justin Wang; Fang Chen. Applied Sciences 2026, 16, 5152, DOI 10.3390/app16105152. TAXONOMY GAP: Retriever/Ranker role (LLM scores and ranks graph+vector candidates). TAXONOMY GAP: Graph-constrained RAG architecture.
- **Tarefa PM / papel LLM:** Workflow-state validation, violation checking/conformance, and next-activity prediction over an enterprise workflow graph · Graph-RAG retriever/ranker and answer generator grounded in workflow graph nodes and attributes
- **Avaliação:** Macro-F1; human correction rate; average response latency; 5000 paired bootstrap resamples; 95% confidence-interval width; p-values
- **RQ1:** 'GRAG4PM—a novel Graph RAG framework for process mining' (C02_05.txt l.134-135); 'workflow-state validation, violation checking, and next-activity prediction' (C02_05.txt l.1138-1139)
- **RQ3:** 'average Macro-F1 score of 0.7259' (C02_05.txt l.29-30); 'p < 0.001' (C02_05.txt l.1131-1132); 'human correction rate' (C02_05.txt l.1151-1153)
- **RQ4:** 'preliminary internal validation rather than large-scale production evidence' (C02_05.txt l.1157-1158); 'removed, masked, or replaced with anonymized placeholders' (C02_05.txt l.1172-1175)
- **Localizador:** C02_05.txt l.134-150; l.281-310; l.694-808; l.1126-1132; l.1134-1160; l.1171-1183; Tables 1,3-5 p.16-18; Figs.1-6 p.6-16

### C02_06 — IoT Miner – Intelligent Extraction of Event Logs from Sensor Data for Process Mining

- **Decisão:** Included because the LLM is used to generate semantic activity labels for clustered sensor data and construct event logs suitable for process mining.
- **Notas/correções:** Full-text review 2026-11-22: full text is arXiv:2509.05769v1 dated 6 Sep 2025, while the manifest lists the 2026 LNBIP published version; the PDF text has no formal venue statement. TAXONOMY GAP: similarity-weighted accuracy and clustering-assisted semantic label generation are not cleanly captured by current evaluation and architecture values.
- **Tarefa PM / papel LLM:** Event abstraction and event-log generation from raw industrial sensor data for downstream process mining · Annotator
- **Avaliação:** Silhouette Score; Davies-Bouldin Index; Calinski-Harabasz Index; Similarity-Weighted Accuracy using embedding similarity; distinct label counts; standard error and variability over 10 runs per temperature
- **RQ1:** 'LLM automatically generates meaningful labels for the discovered clusters' (C02_06.txt l.85-87); 'automatically converts low-level event data into high-level event logs' (C02_06.txt l.71-76)
- **RQ3:** 'more detailed prompts lead to more accurate and consistent labels' (C02_06.txt l.554-560); 'each experiment-temperature configuration was tested in 10 independent runs' (C02_06.txt l.451-454)
- **RQ4:** 'formulation of effective prompts remains a critical factor for label quality' (C02_06.txt l.509-515); 'evaluation focused on a single, yet real-world mining use case' (C02_06.txt l.524-533)
- **Localizador:** C02_06.txt l.1-9,27-45,71-91,134-161,163-190,200-234,248-301,303-361,363-413,414-454,458-500,502-545,547-572

### C02_07 — MEGAEL: automated multimodal event generation for IoT-driven process mining using generative AI

- **Decisão:** Included because LLM/VLM/RAG components generate semantically rich event logs from IoT data for process mining.
- **Notas/correções:** Full-text review 2026-11-22: title/authors corrected from full text to `MEGAEL: automated multimodal event generation for IoT-driven process mining using generative AI` — Iman El Kodssi; Hanae Sbai; Nassima Ait Manssour (DOI `10.1007/s44443-026-00700-y`); the previous paraphrased title and authors were incorrect. Included as LLM-assisted IoT log extraction/enrichment for PM. TAXONOMY RESOLVED: multimodal IoT event-log generation and spatio-temporal validation are not cleanly represented by current PM task/architecture/artifact labels; RAG+LoRA+tool-like multimodal components exceed simple architecture labels. [adopted: Multimodal Artifacts]
- **Tarefa PM / papel LLM:** Log Extraction/Enrichment; IoT event log generation for downstream process mining (discovery/conformance support) · LLM performs semantic extraction from sensor/system text and RAG-grounded contextual enrichment in event log generation pipeline
- **Avaliação:** Precision; Recall; F1-score; attribute richness; temporal violation rate; spatial violation rate; fitness; precision (process model); downstream process mining utility
- **RQ1:** 'MEGAEL (Multimodal Event Generation for Activities Extraction using LLMs), a novel framework that leverages recent advances in Large Language Models (LLMs), vision-language models, Retrieval-Augmented Generation (RAG), and hybrid neural architectures to automatically generate semantically rich event logs from heterogeneous IoT data sources.' (C02_07.txt l.95-99)
- **RQ3:** 'MEGAEL achieves 0.91 F1-score, substantially outperforming all baselines.' (C02_07.txt l.1325-1326); 'MEGAEL-generated logs yield the highest fitness (0.94) and precision (0.89)...' (C02_07.txt l.1351-1352)
- **RQ4:** 'The 250-millisecond latency, while acceptable for most process mining applications, may prove inadequate for time-critical scenarios...' (C02_07.txt l.1667-1669); 'MEGAEL inherits fundamental limitations from underlying AI technologies. LLMs can hallucinate plausible-sounding but incorrect event descriptions...' (C02_07.txt l.1674-1676)
- **Localizador:** C02_07.txt l.95-106,194-220,959-990,1150-1163,1225-1239,1322-1367,1667-1686

### C02_08 — Multimodal Zero-Shot Activity Recognition for Process Mining of Robotic Systems

- **Decisão:** INCLUDE: foundation models applied to activity recognition and event-log generation for process mining.
- **Notas/correções:** Full-text review 2026-11-22: cluster uses author initials; full text gives Flavio Corradini; Sara Pettinari; Barbara Re; Lorenzo Rossi; Massimiliano Sampaolo. LNBIP 565, pp.263-275. TAXONOMY GAP: Cross-modal corroboration/fusion grounding (audio drop used to reinforce/correct video-derived event log).
- **Tarefa PM / papel LLM:** Multimodal activity recognition for event-log generation and process discovery in robotic systems · Zero-shot activity annotator over sampled video frames and audio cues, orchestrated via LangChain/GPT-4o
- **Avaliação:** Qualitative comparison of recognized activity sequences and DFGs; inspection of prompt sensitivity and noise sources; no formal quantitative score
- **RQ1:** 'leverages the zero-shot capabilities of foundation models' (C02_08.txt l.24-26); 'process discovery in robotic systems' (C02_08.txt l.258-260)
- **RQ3:** 'evaluation is primarily qualitative rather than quantitative' (C02_08.txt l.267-268); 'almost perfect' (C02_08.txt l.346-347)
- **RQ4:** 'some noise is present among the hold, shake, and lower activities' (C02_08.txt l.340-341); 'improve the reliability of the event log by reinforcing activity recognition across different data sources' (C02_08.txt l.434-436)
- **Localizador:** C02_08.txt l.24-35; l.250-268; l.273-330; l.334-347; l.426-447; Figs.1-4 p.5-10

### C02_09 — Predicting Benefits from Event Logs using Generative AI

- **Decisão:** Included because the paper uses a local LLM to analyze event logs, generate PM configuration perspectives, and produce benefit-oriented reports.
- **Notas/correções:** Full-text review 2026-11-22: manifest metadata matches the full text. TAXONOMY GAP: predictive benefit analysis, analytical-perspective generation, and KPI-informed benefit forecasting are not cleanly represented by Task/Artifact/Evaluation values.
- **Tarefa PM / papel LLM:** Predictive benefit analysis and recommendation of analytical perspectives before process mining; automated event-log context identification and reporting · Interface;Report Writer
- **Avaliação:** Qualitative accuracy and utility of insights; business context identification time 70.78 seconds; report generation about 24 minutes; total processing time 25 minutes 11 seconds; process-map validation including 21.6-day rework loop and 5,593 rework occurrences
- **RQ1:** 'no research has yet presented a systematic and automated approach that integrates the capabilities of LLMs to generate and predict the benefits of various analytical perspectives directly from event logs' (C02_09.txt l.109-117)
- **RQ3:** 'business context identification took 70.78 seconds' (C02_09.txt l.288-293); 'total processing time ... approximately 25 minutes and 11 seconds' (C02_09.txt l.370-375)
- **RQ4:** 'quality and accuracy of the analytical reports are directly dependent on the capabilities of the chosen Local LLM' (C02_09.txt l.359-362); 'limited to a single case study in the medical domain' (C02_09.txt l.363-366)
- **Localizador:** C02_09.txt l.1-14,27-44,101-134,145-149,151-184,201-238,239-272,284-315,345-381,387-410

### C02_10 — PRISMA: Physically-Aware Reasoning and Intelligent Semantic Mining Architecture for IoT Process Discovery Using Deep Learning and Large Language Models

- **Decisão:** Included because LLMs are used in an end-to-end IoT process mining pipeline for transformation, semantic enrichment, and explainable process discovery.
- **Notas/correções:** Full-text review 2026-11-22: Abstract contains placeholders 'X% completeness, Y% semantic accuracy, and Z violations' (C02_10.txt l.31), but actual reported results are 97.9% completeness, 94.2% semantic accuracy, and 0 violations (C02_10.txt l.905,900,919,1380-1382); coded using verified result values. TAXONOMY RESOLVED: IoT process discovery with physics-informed validation and ontology-grounded enrichment spans log extraction, discovery, and conformance-like validation beyond current labels. [adopted: Ontology/Schema-grounded]
- **Tarefa PM / papel LLM:** Log Extraction/Enrichment; IoT-aware process discovery with semantic enrichment and physical validation · LLM performs adaptive schema parsing, semantic reasoning/enrichment, event inference support, and explanation generation
- **Avaliação:** Completeness; semantic accuracy; constraint violations; F1-score; fitness; precision; throughput/latency; robustness under perturbations
- **RQ1:** 'PRISMA integrates three complementary components: 1) a neural transformation pipeline that converts heterogeneous sensor streams into structured event logs... 2) a semantic enrichment engine... using domain ontologies and neural language models; and 3) a physics-aware discovery stage...' (C02_10.txt l.24-29)
- **RQ3:** 'PRISMA achieves consistently higher event-log completeness than the baselines, with an average of 97.9%...' (C02_10.txt l.904-905); 'The complete pipeline (RoBERTa-IoT + GNN alignment + BiLSTM-CRF + LLM RAG) reaches 94.2% average annotation accuracy.' (C02_10.txt l.900); 'PRISMA eliminates these violations (0 violations across all datasets)...' (C02_10.txt l.919-921)
- **RQ4:** 'Despite strong results, several limitations should be acknowledged.' (C02_10.txt l.1173); 'These results show that PRISMA provides a promising unified approach for end-to-end IoT-aware process mining, with future work needed to address deployment challenges such as streaming scalability and concept drift.' (C02_10.txt l.32-34)
- **Localizador:** C02_10.txt l.18-34,139-158,266-340,430-500,900-936,1370-1399

### C02_11 — An Adaptive Multi-Agent Framework for Semantic-Aware Process Mining

- **Decisão:** INCLUDE: RAG/multi-agent LLMs applied to semantics-aware PM tasks (S_NAP, T_SAD, A_SAD) with benchmark evidence; identity verified from recovered OA PDF.
- **Notas/correções:** Full-text review 2026-11-22: the previously mapped PDF/text was Bibalan et al. (arXiv:2512.19841v1) and was moved to `research/results/fulltext-triage/quarantine/`. Recovered the open-access UTS copy of Su et al., Computers 2025, 14, 481, DOI `10.3390/computers14110481` (PDF SHA-256 `1f37ff4b41e69c8889765cc7761e763e0a84da91ca55863a942114eecff5c560`); validated title/authors/DOI with `pdftotext` and re-extracted text/figures with `pdftotext -layout` and `pdfimages -png`. The PDF contains no embedded raster images, so Figure_Refs are caption-only. TAXONOMY GAP: feedback-to-index priors and task-level trust regions are not cleanly represented by Tax_Role/Tax_Grounding. (Reavaliado 2026-11-22 com o PDF correto de Su et al.; nenhum dos 14 valores adotados se aplica; permanece pendente.)
- **Tarefa PM / papel LLM:** Semantic next-activity prediction (S_NAP); trace-level and activity-level semantic anomaly detection (T_SAD/A_SAD) · RAG-grounded multi-agent system with feedback-to-index calibration, confidence gating and failure-driven query rewriting
- **Avaliação:** Macro-F1; gains over ICL: S_NAP +44.0% (0.40 -> 0.57), T_SAD +15.6% (0.51 -> 0.59), A_SAD +7.1% (0.53 -> 0.56); GPT-4o S_NAP 0.81; Tables 2-4
- **RQ1:** 'adaptive multi-agent framework that operates over a single knowledge base shared across three tasks—semantic next-activity prediction (S_NAP), trace-level semantic anomaly detection (T_SAD), and activity-level semantic anomaly detection (A_SAD)' (C02_11.txt l.17-21)
- **RQ3:** 'Overall ... 0.40 0.57 +44.0%' (Table 2, l.650); 'Overall ... 0.51 0.59 +15.6%' (Table 3, l.660); 'Overall ... 0.53 0.56 +7.1%' (Table 4, l.670)
- **RQ4:** 'Effective deployment requires more advanced LLMs with larger parameter counts to achieve optimal performance, which may challenge implementation in resource-limited environments' (l.826-828); 'the framework’s reliance on accurate context generation by the RAG module introduces a dependency on context quality; imprecise retrieval can hinder decision accuracy across agents' (l.829-831)
- **Localizador:** C02_11.txt l.1-45; l.122-147; l.200-311; l.352-451; l.516; l.553-561; l.601-670; l.697-726; l.808-851; Tables 1-4; Figs.1-3

### C02_12 — Domain Adaptation of LLMs for Process Data

- **Decisão:** Included because the paper systematically fine-tunes LLMs on process data for predictive process monitoring and compares them with RNN and narrative-style baselines.
- **Notas/correções:** Full-text review 2026-11-22: metadata matches arXiv:2509.03161v1 dated 3 Sep 2025. TAXONOMY RESOLVED: process-specific tokenization/replaced embeddings and the predictor/forecaster role are not cleanly captured by the controlled vocabulary. [adopted: Predictor/Forecaster]
- **Tarefa PM / papel LLM:** Predictive process monitoring: next-activity and remaining-time prediction in single-task and multi-task settings · Interpreter
- **Avaliação:** Next-activity accuracy; remaining-time mean squared error; training/validation runtime; total and trainable parameter counts; loss curves and convergence epochs
- **RQ1:** 'direct adaptation of pretrained LLMs to process data without natural language reformulation' (C02_12.txt l.18-21); 'adapt the LLMs to directly consume structured process data by replacing the language-based tokenization' (C02_12.txt l.59-64)
- **RQ3:** 'fine-tuned LLMs can outperform traditional PPM models and narrative-style approaches in both single- and multi-task NA and RT prediction' (C02_12.txt l.684-692); 'LLMs ... converge within a few training epochs' (C02_12.txt l.70-73)
- **RQ4:** 'Key tasks like process discovery and anomaly detection remain challenging due to their mismatch with standard training formats' (C02_12.txt l.674-678); 'using LoRA with default settings, which could be tuned to reduce memory usage' (C02_12.txt l.676-679)
- **Localizador:** C02_12.txt l.1-32,35-78,85-113,151-196,199-263,266-346,349-423,431-517,520-657,660-692

### C02_13 — Enhancing Predictive Process Monitoring Using Semantic Information

- **Decisão:** Included because the paper uses LLMs to extract semantic business-object/status information to improve PPM outcome and next-activity prediction.
- **Notas/correções:** Full-text review 2026-11-22: `C02_13.txt` is the retained canonical text for 'Enhancing Predictive Process Monitoring Using Semantic Information' (ICPM 2024 Workshops/LNBIP 533, 2025). The old `C02_04.txt` was byte-identical (SHA-256 `90c296770c13fd4fb33536a26261fa10692c20ca7a8a1e3a397378b8dc6a2ef7`) and was moved to `research/results/fulltext-triage/quarantine/` after `C02_04` was excluded for missing PDF. Manifest metadata for C02_13 matches this text; coded as INCLUDE. TAXONOMY GAP: semantic status annotation/enrichment of event prefixes not cleanly captured by Tax_Artifact/Tax_Grounding.
- **Tarefa PM / papel LLM:** Outcome-oriented prediction; next activity prediction in predictive process monitoring with semantic status annotation · LLM extracts business objects and statuses from activity labels for semantic feature enrichment
- **Avaliação:** AUC; Accuracy; Macro-Averaged F1; earliness by prefix length
- **RQ1:** 'This paper investigates integration of semantic information in PPM. Specifically, we propose a mechanism for PPM that utilizes semantic information by extracting and annotating the statuses of key business objects from event logs, through the use of LLMs.' (C02_13.txt l.64-68)
- **RQ3:** 'Our evaluation demonstrates that adopting our mechanism enhances prediction performance across both tasks.' (C02_13.txt l.70-72); 'Across almost all datasets, settings that incorporate semantics extracted either through hard coding or LLMs consistently outperform those that do not utilize semantics.' (C02_13.txt l.350-353)
- **RQ4:** 'Due to the probabilistic nature of LLMs, limitations such as the randomness in optimal extractions are inherent.' (C02_13.txt l.449-451); 'Currently, our mechanism focuses sorely on statuses associated with individual business objects and does not account for semantic interactions between business objects...' (C02_13.txt l.463-468)
- **Localizador:** C02_13.txt l.15-35,64-74,152-206,268-276,314-367,403-477

### C02_14 — ExOAR: Expert-Guided Object and Activity Recognition from Textual Data

- **Decisão:** INCLUDE: LLM-assisted object/activity recognition producing OCEL for process mining.
- **Notas/correções:** Full-text review 2026-11-22: arXiv:2512.03790v1; accepted manuscript for the 2nd International Workshop on Generative AI for Process Mining (GenAI4PM 2025) at ICPM 2025. Venue kept as arXiv per cluster metadata.
- **Tarefa PM / papel LLM:** Object and activity recognition from textual AWT data to construct/enrich an OCEL event log · Interactive candidate generator for object types and activity labels, reviewed and edited by domain experts
- **Avaliação:** Kept-as-is rates from expert validation (object and activity levels); walkthrough cost (USD 0.08 in OpenAI credits); qualitative feedback from four end users
- **RQ1:** 'interactive method that integrates the use of an LLM with expert validation' (C02_14.txt l.124-125); 'enrich events, enabling object-centric process mining' (C02_14.txt l.127-128)
- **RQ3:** 'Kept as-is 11 (100%)' (C02_14.txt l.804); 'minimal corrections were needed' (C02_14.txt l.877)
- **RQ4:** 'challenging to identify relevant object types a priori' (C02_14.txt l.905-906); 'False negatives can limit the usefulness of the output' (C02_14.txt l.913-915)
- **Localizador:** C02_14.txt l.124-139; l.494-560; l.804-818; l.858-877; l.903-919; Fig.1 p.5; Fig.2 p.7; Tables 1-3 p.10

### C02_15 — LLM-Based Event Abstraction and Integration for IoT-Sourced Logs

- **Decisão:** Included because the paper uses GPT-4 prompts to abstract sensor readings into high-level events and integrate heterogeneous IoT logs for process mining.
- **Notas/correções:** Full-text review 2026-11-22: full text is arXiv:2409.03478v1 dated 5 Sep 2024; manifest lists the 2025 LNBIP published version, corroborated by citations in the corpus. TAXONOMY RESOLVED: multi-source IoT log integration, lifecycle/self-loop handling, and sensor-state abstraction are not fully represented by current Artifact and Evaluation values. [adopted: Multimodal Artifacts]
- **Tarefa PM / papel LLM:** Event abstraction from raw IoT sensor readings and integration of multiple IoT sources into a PM-friendly event log · Annotator;Agent
- **Avaliação:** Abstraction accuracy by source: ambient 0.81, smartphone 0.97, wristband 0.92; generated events 15,420; correctly detected events 12,741; matching start/end activities 11,365; Edit Distance Alignment 0.83 all events and 0.94 without self-loops; perfectly aligned dates 0%/33%
- **RQ1:** 'utilise LLMs to automate raw data pre-processing and event log generation' (C02_15.txt l.99-104); 'create event records from raw sensor readings and merge the logs from multiple IoT sources' (C02_15.txt l.28-31)
- **RQ3:** 'Accuracy ... Ambient sensors 0.81 ... Smartphone 0.97 ... wristband 0.92' (C02_15.txt l.418-423); 'Edit Distance Alignment ... 0.83 ... 0.94' (C02_15.txt l.440-444)
- **RQ4:** 'output of our proposed solution may not always be highly reliable' (C02_15.txt l.415-417); 'we recommend incorporating human oversight in applications that require a high level of reliability' (C02_15.txt l.415-417)
- **Localizador:** C02_15.txt l.1-40,44-121,180-245,248-341,344-386,388-417,418-444,447-509

### C02_16 — LLMs that Understand Processes: Instruction-tuning for Semantics-Aware Process Mining

- **Decisão:** Included because the paper instruction-tunes LLMs for multiple semantics-aware process mining tasks and evaluates them rigorously.
- **Notas/correções:** Full-text review 2026-11-22: Included as core LLM-for-PM instruction-tuning study. TAXONOMY GAP: process discovery outputs as DFG/process tree and non-standard task-group evaluation are only partially captured by current taxonomy labels.
- **Tarefa PM / papel LLM:** Semantic anomaly detection (T-SAD, A-SAD); semantic next activity prediction (S-NAP); semantic process discovery (S-DFD, S-PTD) · Instruction-tuned LLM performs multiple semantics-aware process mining tasks
- **Avaliação:** Macro F1; footprint-based fitness
- **RQ1:** 'we present the first systematic investigation of instruction-tuned LLMs for semantics-aware process mining... evaluating their performance across five established tasks...' (C02_16.txt l.28-33)
- **RQ3:** 'Mistral IT consistently outperforms Llama IT on these tasks...' and 'instruction-tuning consistently yields substantial gains in fitness scores for both Llama and Mistral' on S-DFD/S-PTD (C02_16.txt l.348-360,391-400); 'Comparing IT results... with FT results... shows FT models achieve consistently higher scores.' (C02_16.txt l.456-462)
- **RQ4:** 'while the instruction-tuned models consistently outperform the base models for the prediction... and discovery... tasks, the effect on anomaly detection tasks... differs between models.' (C02_16.txt l.355-360); 'The difficulty of these tasks, requiring an inference based solely on activity semantics without context information, likely contributes to these challenges.' (C02_16.txt l.421-425)
- **Localizador:** C02_16.txt l.11-37,100-147,189-220,271-341,343-470,481-533

### C02_17 — Next timestamp prediction in business process monitoring using large language models

- **Decisão:** INCLUDE: LLM-based next-timestamp prediction for business process monitoring.
- **Notas/correções:** Full-text review 2026-11-22: model-size inconsistency - abstract/conclusion state Qwen2.5-0.5B, Section 4.2 states 'Qwen2.5-5B-Instruct' (l.306), while results text returns to Qwen2.5-0.5B (l.341). TAXONOMY RESOLVED: Predictor/Forecaster role [adopted: Predictor/Forecaster]; TAXONOMY GAP: modality reprogramming (frozen LLM decoder with learnable cross-attention projection for non-text process data).
- **Tarefa PM / papel LLM:** Next timestamp prediction in business process monitoring · Frozen LLM decoder with trainable input/output reprogramming layers aligning process data with textual prompt space
- **Avaliação:** Mean Absolute Error (MAE) in days per dataset and average MAE
- **RQ1:** 'integrate process description prompts and process traces as inputs to the model' (C02_17.txt l.38-40); 'next timestamp prediction' (C02_17.txt l.330-331)
- **RQ3:** 'Avg. 0.99' (C02_17.txt l.338); 'MAE' (C02_17.txt l.330-332)
- **RQ4:** 'faces limitations when applied to more complex and dynamically evolving business processes' (C02_17.txt l.358-359); 'interpretability of the model remains a significant concern' (C02_17.txt l.359-361)
- **Localizador:** C02_17.txt l.38-49; l.118-145; l.275-312; l.329-349; l.351-364; Table 1 p.5; Table 3 p.7; Figs.1-2 p.3-4

### C02_18 — Straight Outta Logs: Can Large Language Models Overcome Preprocessing in Next Event Prediction?

- **Decisão:** Included because the paper fine-tunes an LLM to generate next-event predictions in native XES format for predictive process monitoring.
- **Notas/correções:** Full-text review 2026-11-22: metadata matches the full text. TAXONOMY GAP: XES-format generative prediction and structural validity metrics such as XES syntax errors and hallucinated concept names are not captured by the controlled Artifact/Evaluation values.
- **Tarefa PM / papel LLM:** Next event prediction in predictive process monitoring directly from XES-formatted event logs · Interpreter
- **Avaliação:** Accuracy; weighted and macro F1-score; syntax errors; missing concept names; hallucinated concept names; training/evaluation time; generation time of 3 to 11 seconds per event
- **RQ1:** 'train and evaluate a fine-tuned large language model (LLM) to directly generate NEPs from XES-formatted event logs without any preprocessing' (C02_18.txt l.20-22); 'pipeline comprises the fine-tuned Llama 3 model with 8 billion parameters' (C02_18.txt l.199-205)
- **RQ3:** 'equal to or above the median in all event log evaluations' (C02_18.txt l.325-329); 'valid XES outputs in almost 100 % of the cases' (C02_18.txt l.63-65)
- **RQ4:** 'Our approach has a lower accuracy than the SOTA' (C02_18.txt l.451-453); 'our model can generate hallucinated concept names' (C02_18.txt l.451-452)
- **Localizador:** C02_18.txt l.1-32,35-81,84-139,144-196,199-213,219-235,252-300,305-329,331-397,402-472

### C02_19 — Evaluating the Ability of LLMs to Solve Semantics-Aware Process Mining Tasks

- **Decisão:** Included because it directly evaluates LLMs on semantics-aware process mining tasks and compares in-context learning and fine-tuning.
- **Notas/correções:** Full-text review 2026-11-22: Included as foundational evaluation of LLMs on semantics-aware PM tasks. TAXONOMY GAP: semantic next activity prediction and anomaly detection over process-model-derived behavior not fully aligned with standard event-log-only PM task assumptions.
- **Tarefa PM / papel LLM:** Trace-level semantic anomaly detection (T-SAD); activity-level semantic anomaly detection (A-SAD); semantic next activity prediction (S-NAP) · LLM evaluated as in-context learner and fine-tuned classifier for semantics-aware process mining tasks
- **Avaliação:** Macro F1-score
- **RQ1:** 'We define three tasks... that allow for assessing the capabilities of (large) language models for semantics-aware process mining: (1) determining whether an activity sequence represents a valid execution of a process, (2) deciding whether the execution order of two activities is valid, and (3) selecting the next process activity to be performed given an incomplete activity sequence.' (C02_19.txt l.67-73)
- **RQ3:** 'Our results indicate that the proposed tasks are too challenging for LLMs to solve them out of the box and using in-context learning. However, if an LLM is fine-tuned on a specific task it can achieve accurate results and consistently outperforms discriminative encoder-based language models.' (C02_19.txt l.78-86); 'Fine-tuned LLMs... achieve F1-scores of 0.79 (T-SAD), 0.88 (A-SAD), and 0.68-0.69 (S-NAP).' (C02_19.txt l.404-439)
- **RQ4:** 'The S-NAP task is by far the most challenging of the three...' (C02_19.txt l.456-462); 'Fine-tuning the LLMs yields... better performance... but training Llama on the tasks takes up to 25 times longer than training RoBERTa per epoch...' (C02_19.txt l.431-456)
- **Localizador:** C02_19.txt l.18-86,160-232,328-360,386-476,527-563

### C02_20 — LLMs and Process Mining: Challenges in RPA

- **Decisão:** INCLUDE: LLMs applied to event-log creation and connector recommendation in RPA/process mining.
- **Notas/correções:** Full-text review 2026-11-22: full title includes subtitle 'Task Grouping, Labelling and Connector Recommendation'; venue is Proceedings of the 5th International Conference on Process Mining (ICPM 2023), LNBIP vol.503, pp.379-391, published 2024 (DTU Orbit cover has pp.79-391 typo). TAXONOMY GAP: Recommender role (connector recommendation) beyond controlled roles; Annotator used for grouping/labeling.
- **Tarefa PM / papel LLM:** Event-log preparation (task grouping and activity labeling) and RPA connector recommendation · Task clusterer, activity-label generator and connector recommender via prompt templates
- **Avaliação:** NMI for grouping; BLEU, cosine similarity and normalized Levenshtein for labels; Retrieve Rate@k for connectors; 6 repeated runs to handle non-determinism
- **RQ1:** 'group and label tasks based on their semantic similarity and context' (C02_20.txt l.79-82); 'connector recommendation' (C02_20.txt l.82-83)
- **RQ3:** 'average NMI score of 0.75' (C02_20.txt l.414-416); 'cosine similarity' (C02_20.txt l.453-454)
- **RQ4:** 'fundamentally incapable of expressing any confidence level' (C02_20.txt l.556-558); 'suggested not to remove the users from the process' (C02_20.txt l.530-532)
- **Localizador:** C02_20.txt l.65-89; l.141-179; l.301-324; l.326-354; l.380-416; l.446-474; l.487-521; l.523-566; Tables 1-4 p.8-10; Figs.1-3 p.2-11

### C02_21 — Work Tagger: A Labelling Companion

- **Decisão:** Included because the tool uses zero-shot GPT-4o classification with human adjustment to label fine-grained AWT data for process-mining-oriented event abstraction.
- **Notas/correções:** Full-text review 2026-11-22: metadata matches the ICPM 2024 Tool Demonstration Track paper. TAXONOMY GAP: labelling-assistant tool demonstrations and user-efficiency outcomes are not well represented by the controlled Evaluation values, and automatic label accuracy is not reported.
- **Tarefa PM / papel LLM:** Event abstraction support through manual and GPT-assisted labelling of fine-grained Active Window Tracking data for process mining · Annotator;Interface
- **Avaliação:** Time spent tagging; number of rows tagged; seconds per row; learning-curve comparison across researchers and days; qualitative tool-maturity reflection
- **RQ1:** 'start from an automatic classification based on GPT and modify the labels' (C02_21.txt l.70-75); 'zero-shot classification using the GPT-4o model' (C02_21.txt l.110-114)
- **RQ3:** 'time it takes to tag a row ... strongly decreases the more time the user spends in the tool' (C02_21.txt l.190-195); researcher 4 went 'from taking 7.2 seconds per row to 0.3 and 0.4 seconds per row' (C02_21.txt l.193-196)
- **RQ4:** 'we do not store records of individuals computer usage' (C02_21.txt l.99-101); ' Concerning the labeling of cases, only manual labeling is possible' (C02_21.txt l.115-118)
- **Localizador:** C02_21.txt l.1-34,39-75,78-118,121-186,189-205,208-222

## Excluídos por indisponibilidade de full text

| ID | Ordem | Título | Motivo |
|---|---:|---|---|
| C02_22 | 1 | A Systematic Review of Generative AI Applications in Process Mining: Techniques, Challenges, and Future Directions | Full text unavailable |
| C02_23 | 14 | Enhancement of Low-Level Event Abstraction with Large Language Models (LLMs) | Full text unavailable |
| C02_24 | 23 | SWDG: Service Workflow Deep Generation Using Large Language Model and Graph Neural Network | Full text unavailable |

## Evidências para as RQs

### RQ1 — casos de uso documentados

- **C02_02:** 'the first framework for online continual fine-tuning' (C02_02.txt l.129-131); 'we focus on next activity prediction as a representative task' (C02_02.txt l.121-122)
- **C02_03:** 'first approach to next activity prediction that leverages RAG to enhance the predictions generated by the LLM' (C02_03.txt l.87-89); 'framework leverages in-context learning (ICL) and retrieval-augmented generation (RAG)' (C02_03.txt l.80-86)
- **C02_04:** EXCLUDE — `Full text unavailable`; no RQ evidence coded.
- **C02_05:** 'GRAG4PM—a novel Graph RAG framework for process mining' (C02_05.txt l.134-135); 'workflow-state validation, violation checking, and next-activity prediction' (C02_05.txt l.1138-1139)
- **C02_06:** 'LLM automatically generates meaningful labels for the discovered clusters' (C02_06.txt l.85-87); 'automatically converts low-level event data into high-level event logs' (C02_06.txt l.71-76)
- **C02_07:** 'MEGAEL (Multimodal Event Generation for Activities Extraction using LLMs), a novel framework that leverages recent advances in Large Language Models (LLMs), vision-language models, Retrieval-Augmented Generation (RAG), and hybrid neural architectures to automatically generate semantically rich event logs from heterogeneous IoT data sources.' (C02_07.txt l.95-99)
- **C02_08:** 'leverages the zero-shot capabilities of foundation models' (C02_08.txt l.24-26); 'process discovery in robotic systems' (C02_08.txt l.258-260)
- **C02_09:** 'no research has yet presented a systematic and automated approach that integrates the capabilities of LLMs to generate and predict the benefits of various analytical perspectives directly from event logs' (C02_09.txt l.109-117)
- **C02_10:** 'PRISMA integrates three complementary components: 1) a neural transformation pipeline that converts heterogeneous sensor streams into structured event logs... 2) a semantic enrichment engine... using domain ontologies and neural language models; and 3) a physics-aware discovery stage...' (C02_10.txt l.24-29)
- **C02_11:** 'adaptive multi-agent framework that operates over a single knowledge base shared across three tasks—semantic next-activity prediction (S_NAP), trace-level semantic anomaly detection (T_SAD), and activity-level semantic anomaly detection (A_SAD)' (C02_11.txt l.17-21)
- **C02_12:** 'direct adaptation of pretrained LLMs to process data without natural language reformulation' (C02_12.txt l.18-21); 'adapt the LLMs to directly consume structured process data by replacing the language-based tokenization' (C02_12.txt l.59-64)
- **C02_13:** 'This paper investigates integration of semantic information in PPM. Specifically, we propose a mechanism for PPM that utilizes semantic information by extracting and annotating the statuses of key business objects from event logs, through the use of LLMs.' (C02_13.txt l.64-68)
- **C02_14:** 'interactive method that integrates the use of an LLM with expert validation' (C02_14.txt l.124-125); 'enrich events, enabling object-centric process mining' (C02_14.txt l.127-128)
- **C02_15:** 'utilise LLMs to automate raw data pre-processing and event log generation' (C02_15.txt l.99-104); 'create event records from raw sensor readings and merge the logs from multiple IoT sources' (C02_15.txt l.28-31)
- **C02_16:** 'we present the first systematic investigation of instruction-tuned LLMs for semantics-aware process mining... evaluating their performance across five established tasks...' (C02_16.txt l.28-33)
- **C02_17:** 'integrate process description prompts and process traces as inputs to the model' (C02_17.txt l.38-40); 'next timestamp prediction' (C02_17.txt l.330-331)
- **C02_18:** 'train and evaluate a fine-tuned large language model (LLM) to directly generate NEPs from XES-formatted event logs without any preprocessing' (C02_18.txt l.20-22); 'pipeline comprises the fine-tuned Llama 3 model with 8 billion parameters' (C02_18.txt l.199-205)
- **C02_19:** 'We define three tasks... that allow for assessing the capabilities of (large) language models for semantics-aware process mining: (1) determining whether an activity sequence represents a valid execution of a process, (2) deciding whether the execution order of two activities is valid, and (3) selecting the next process activity to be performed given an incomplete activity sequence.' (C02_19.txt l.67-73)
- **C02_20:** 'group and label tasks based on their semantic similarity and context' (C02_20.txt l.79-82); 'connector recommendation' (C02_20.txt l.82-83)
- **C02_21:** 'start from an automatic classification based on GPT and modify the labels' (C02_21.txt l.70-75); 'zero-shot classification using the GPT-4o model' (C02_21.txt l.110-114)

### RQ2 — taxonomia observada em C02

| Dimensão | Valores observados |
|---|---|
| Task | Anomaly Detection, Conformance, Discovery, Log Extraction/Enrichment, Prediction, Recommendation, Reporting |
| Role | Agent, Annotator, Hypothesis Generator, Interface, Interpreter, Predictor/Forecaster, Report Writer |
| Grounding | Artifact-grounded, Auditable, Code-verified, Human-verified, Ontology/Schema-grounded, Query-verified |
| Deployment | Cloud/API, Enterprise, Local/Private, Open-source, Prototype |
| Evaluation | Benchmark, Case Study, Examples, PM Metrics, Text Quality, User Study |
| Architecture | Abstraction-based, Fine-tuning, Human-in-the-loop, Multi-agent, NL→Code, Prompt-only, RAG, Tool-augmented |
| Artifact | DFGs, Event Logs, Metadata, Multimodal Artifacts, OCEL, Process Models, Reports, Visualizations |

**Gaps de vocabulário sinalizados:**

- Cross-modal corroboration/fusion grounding (audio drop used to reinforce/correct video-derived event log).
- TAXONOMY RESOLVED: IoT process discovery with physics-informed validation and ontology-grounded enrichment spans log extraction, discovery, and conformance-like validation beyond current labels. [adopted: Ontology/Schema-grounded]
- TAXONOMY RESOLVED: Predictor/Forecaster role [adopted: Predictor/Forecaster]
- TAXONOMY RESOLVED: Predictor/Forecaster role (FM used as online next-activity predictor [adopted: Predictor/Forecaster]
- Recommender role (connector recommendation) beyond controlled roles
- Retriever/Ranker role (LLM scores and ranks graph+vector candidates). TAXONOMY GAP: Graph-constrained RAG architecture.
- XES-format generative prediction and structural validity metrics such as XES syntax errors and hallucinated concept names are not captured by the controlled Artifact/Evaluation values.
- labelling-assistant tool demonstrations and user-efficiency outcomes are not well represented by the controlled Evaluation values, and automatic label accuracy is not reported.
- modality reprogramming (frozen LLM decoder with learnable cross-attention projection for non-text process data).
- TAXONOMY RESOLVED: multi-source IoT log integration, lifecycle/self-loop handling, and sensor-state abstraction are not fully represented by current Artifact and Evaluation values. [adopted: Multimodal Artifacts]
- TAXONOMY RESOLVED: multimodal IoT event-log generation and spatio-temporal validation are not cleanly represented by current PM task/architecture/artifact labels [adopted: Multimodal Artifacts]
- predictive benefit analysis, analytical-perspective generation, and KPI-informed benefit forecasting are not cleanly represented by Task/Artifact/Evaluation values.
- process discovery outputs as DFG/process tree and non-standard task-group evaluation are only partially captured by current taxonomy labels.
- TAXONOMY RESOLVED: process-specific tokenization/replaced embeddings and the predictor/forecaster role are not cleanly captured by the controlled vocabulary. [adopted: Predictor/Forecaster]
- TAXONOMY RESOLVED: retriever/predictor role and data-attribute-aware retrieval grounding are not cleanly represented by the controlled roles and grounding values. [adopted: Predictor/Forecaster; Ontology/Schema-grounded]
- semantic next activity prediction and anomaly detection over process-model-derived behavior not fully aligned with standard event-log-only PM task assumptions.
- semantic status annotation/enrichment of event prefixes not cleanly captured by Tax_Artifact/Tax_Grounding.
- similarity-weighted accuracy and clustering-assisted semantic label generation are not cleanly captured by current evaluation and architecture values.

### RQ3 — avaliação, métricas e benchmarks

- **C02_02:** 'gains of up to 19%' (C02_02.txt l.755-757); 'five repetitions with different seeds' (C02_02.txt l.459-460)
- **C02_03:** 'incorporating contextual information significantly enhances performance' (C02_03.txt l.601-610); 'Friedman test ... returned a value of 25.56 with a p-value of 1.18 x 10-5' (C02_03.txt l.1045-1052)
- **C02_04:** EXCLUDE — `Full text unavailable`; no RQ evidence coded.
- **C02_05:** 'average Macro-F1 score of 0.7259' (C02_05.txt l.29-30); 'p < 0.001' (C02_05.txt l.1131-1132); 'human correction rate' (C02_05.txt l.1151-1153)
- **C02_06:** 'more detailed prompts lead to more accurate and consistent labels' (C02_06.txt l.554-560); 'each experiment-temperature configuration was tested in 10 independent runs' (C02_06.txt l.451-454)
- **C02_07:** 'MEGAEL achieves 0.91 F1-score, substantially outperforming all baselines.' (C02_07.txt l.1325-1326); 'MEGAEL-generated logs yield the highest fitness (0.94) and precision (0.89)...' (C02_07.txt l.1351-1352)
- **C02_08:** 'evaluation is primarily qualitative rather than quantitative' (C02_08.txt l.267-268); 'almost perfect' (C02_08.txt l.346-347)
- **C02_09:** 'business context identification took 70.78 seconds' (C02_09.txt l.288-293); 'total processing time ... approximately 25 minutes and 11 seconds' (C02_09.txt l.370-375)
- **C02_10:** 'PRISMA achieves consistently higher event-log completeness than the baselines, with an average of 97.9%...' (C02_10.txt l.904-905); 'The complete pipeline (RoBERTa-IoT + GNN alignment + BiLSTM-CRF + LLM RAG) reaches 94.2% average annotation accuracy.' (C02_10.txt l.900); 'PRISMA eliminates these violations (0 violations across all datasets)...' (C02_10.txt l.919-921)
- **C02_11:** 'Overall ... 0.40 0.57 +44.0%' (Table 2, l.650); 'Overall ... 0.51 0.59 +15.6%' (Table 3, l.660); 'Overall ... 0.53 0.56 +7.1%' (Table 4, l.670)
- **C02_12:** 'fine-tuned LLMs can outperform traditional PPM models and narrative-style approaches in both single- and multi-task NA and RT prediction' (C02_12.txt l.684-692); 'LLMs ... converge within a few training epochs' (C02_12.txt l.70-73)
- **C02_13:** 'Our evaluation demonstrates that adopting our mechanism enhances prediction performance across both tasks.' (C02_13.txt l.70-72); 'Across almost all datasets, settings that incorporate semantics extracted either through hard coding or LLMs consistently outperform those that do not utilize semantics.' (C02_13.txt l.350-353)
- **C02_14:** 'Kept as-is 11 (100%)' (C02_14.txt l.804); 'minimal corrections were needed' (C02_14.txt l.877)
- **C02_15:** 'Accuracy ... Ambient sensors 0.81 ... Smartphone 0.97 ... wristband 0.92' (C02_15.txt l.418-423); 'Edit Distance Alignment ... 0.83 ... 0.94' (C02_15.txt l.440-444)
- **C02_16:** 'Mistral IT consistently outperforms Llama IT on these tasks...' and 'instruction-tuning consistently yields substantial gains in fitness scores for both Llama and Mistral' on S-DFD/S-PTD (C02_16.txt l.348-360,391-400); 'Comparing IT results... with FT results... shows FT models achieve consistently higher scores.' (C02_16.txt l.456-462)
- **C02_17:** 'Avg. 0.99' (C02_17.txt l.338); 'MAE' (C02_17.txt l.330-332)
- **C02_18:** 'equal to or above the median in all event log evaluations' (C02_18.txt l.325-329); 'valid XES outputs in almost 100 % of the cases' (C02_18.txt l.63-65)
- **C02_19:** 'Our results indicate that the proposed tasks are too challenging for LLMs to solve them out of the box and using in-context learning. However, if an LLM is fine-tuned on a specific task it can achieve accurate results and consistently outperforms discriminative encoder-based language models.' (C02_19.txt l.78-86); 'Fine-tuned LLMs... achieve F1-scores of 0.79 (T-SAD), 0.88 (A-SAD), and 0.68-0.69 (S-NAP).' (C02_19.txt l.404-439)
- **C02_20:** 'average NMI score of 0.75' (C02_20.txt l.414-416); 'cosine similarity' (C02_20.txt l.453-454)
- **C02_21:** 'time it takes to tag a row ... strongly decreases the more time the user spends in the tool' (C02_21.txt l.190-195); researcher 4 went 'from taking 7.2 seconds per row to 0.3 and 0.4 seconds per row' (C02_21.txt l.193-196)

### RQ4 — desafios em aberto

- **C02_02:** 'semantic transfer of language pretraining into integer-tokenized activities remains untested' (C02_02.txt l.760-761); 'evaluation is limited to next activity prediction only' (C02_02.txt l.761-762)
- **C02_03:** 'effectiveness diminishes in logs with frequent interleaving activities' (C02_03.txt l.1180-1182); 'does not explicitly address concept drift' (C02_03.txt l.1180-1185)
- **C02_04:** EXCLUDE — `Full text unavailable`; no RQ evidence coded.
- **C02_05:** 'preliminary internal validation rather than large-scale production evidence' (C02_05.txt l.1157-1158); 'removed, masked, or replaced with anonymized placeholders' (C02_05.txt l.1172-1175)
- **C02_06:** 'formulation of effective prompts remains a critical factor for label quality' (C02_06.txt l.509-515); 'evaluation focused on a single, yet real-world mining use case' (C02_06.txt l.524-533)
- **C02_07:** 'The 250-millisecond latency, while acceptable for most process mining applications, may prove inadequate for time-critical scenarios...' (C02_07.txt l.1667-1669); 'MEGAEL inherits fundamental limitations from underlying AI technologies. LLMs can hallucinate plausible-sounding but incorrect event descriptions...' (C02_07.txt l.1674-1676)
- **C02_08:** 'some noise is present among the hold, shake, and lower activities' (C02_08.txt l.340-341); 'improve the reliability of the event log by reinforcing activity recognition across different data sources' (C02_08.txt l.434-436)
- **C02_09:** 'quality and accuracy of the analytical reports are directly dependent on the capabilities of the chosen Local LLM' (C02_09.txt l.359-362); 'limited to a single case study in the medical domain' (C02_09.txt l.363-366)
- **C02_10:** 'Despite strong results, several limitations should be acknowledged.' (C02_10.txt l.1173); 'These results show that PRISMA provides a promising unified approach for end-to-end IoT-aware process mining, with future work needed to address deployment challenges such as streaming scalability and concept drift.' (C02_10.txt l.32-34)
- **C02_11:** 'Effective deployment requires more advanced LLMs with larger parameter counts to achieve optimal performance, which may challenge implementation in resource-limited environments' (l.826-828); 'the framework’s reliance on accurate context generation by the RAG module introduces a dependency on context quality; imprecise retrieval can hinder decision accuracy across agents' (l.829-831)
- **C02_12:** 'Key tasks like process discovery and anomaly detection remain challenging due to their mismatch with standard training formats' (C02_12.txt l.674-678); 'using LoRA with default settings, which could be tuned to reduce memory usage' (C02_12.txt l.676-679)
- **C02_13:** 'Due to the probabilistic nature of LLMs, limitations such as the randomness in optimal extractions are inherent.' (C02_13.txt l.449-451); 'Currently, our mechanism focuses sorely on statuses associated with individual business objects and does not account for semantic interactions between business objects...' (C02_13.txt l.463-468)
- **C02_14:** 'challenging to identify relevant object types a priori' (C02_14.txt l.905-906); 'False negatives can limit the usefulness of the output' (C02_14.txt l.913-915)
- **C02_15:** 'output of our proposed solution may not always be highly reliable' (C02_15.txt l.415-417); 'we recommend incorporating human oversight in applications that require a high level of reliability' (C02_15.txt l.415-417)
- **C02_16:** 'while the instruction-tuned models consistently outperform the base models for the prediction... and discovery... tasks, the effect on anomaly detection tasks... differs between models.' (C02_16.txt l.355-360); 'The difficulty of these tasks, requiring an inference based solely on activity semantics without context information, likely contributes to these challenges.' (C02_16.txt l.421-425)
- **C02_17:** 'faces limitations when applied to more complex and dynamically evolving business processes' (C02_17.txt l.358-359); 'interpretability of the model remains a significant concern' (C02_17.txt l.359-361)
- **C02_18:** 'Our approach has a lower accuracy than the SOTA' (C02_18.txt l.451-453); 'our model can generate hallucinated concept names' (C02_18.txt l.451-452)
- **C02_19:** 'The S-NAP task is by far the most challenging of the three...' (C02_19.txt l.456-462); 'Fine-tuning the LLMs yields... better performance... but training Llama on the tasks takes up to 25 times longer than training RoBERTa per epoch...' (C02_19.txt l.431-456)
- **C02_20:** 'fundamentally incapable of expressing any confidence level' (C02_20.txt l.556-558); 'suggested not to remove the users from the process' (C02_20.txt l.530-532)
- **C02_21:** 'we do not store records of individuals computer usage' (C02_21.txt l.99-101); ' Concerning the labeling of cases, only manual labeling is possible' (C02_21.txt l.115-118)

## Manifesto de figuras (C02)

- Diretório: `figures/C02_<ID>/` com PNGs extraídos por `pdfimages -png`.
- Status padrão: `caption-only`; nenhuma figura foi interpretada por visão.

| ID | Figuras/Tabelas | Status |
|---|---|:--:|
| C02_01 | Fig.1 p.2 pipeline; Fig.2 p.6 shared MoE; Fig.3 p.6 event-to-vector; Fig.4 p.7 prefix-to-vector; Fig.5 p.8 prototype head; Fig.6 p.8 kernel regression | caption-only |
| C02_02 | Fig.1 p.2 framework overview; Fig.3 p.12 accuracy under drift; Fig.4 p.13 runtime/memory; Table 2 p.11 average accuracy | caption-only |
| C02_03 | Fig.1 p.4 overall architecture; Fig.2 p.5 prefix embedding; Fig.3 p.6 prompt structure; Fig.4 p.7 DFG of SL3; Fig.5 p.15 accuracy robustness; Fig.6 p.15 earliness; Tables 1-15 p.9-17 | caption-only |
| C02_04 | EXCLUDE — `Full text unavailable`; text/figures moved to quarantine | caption-only |
| C02_05 | Fig.1 p.6 framework; Fig.2 p.7 workflow graph; Fig.5 p.13 ablation; Fig.6 p.16 pilot setup; Table 1 p.16; Tables 3-5 p.18 | caption-only |
| C02_06 | Fig.1 p.4 IoT Miner pipeline; Fig.2 p.5 clustering results; Fig.3 p.6 LLM labeling options; Fig.4 p.7 event-log construction; Fig.5 p.10 SWA heatmap; Fig.6 p.11 SWA by temperature; Fig.7 p.12 SWA distributions; Fig.8 p.13 unique labels; Table 1 p.8 sample sensor data | caption-only |
| C02_07 | Fig.1 p.1 five-phase architecture; Fig.2 p.12 Phase 2 LLM extraction/RAG; Fig.3 p.16 Transformer-GNN fusion; Fig.4 p.22 performance radar; Fig.5 p.17 dashboard; Fig.6 p.23 scalability | caption-only |
| C02_08 | Fig.1 p.5 pipeline; Fig.2 p.9 activity sequence/DFG; Fig.3 p.10 frame examples; Fig.4 p.10 audio evidence | caption-only |
| C02_09 | Fig.1 p.2 process-mining framework; Fig.2 p.4 system architecture; Fig.3 p.5 Streamlit startup; Fig.4 p.5 context-understanding code; Fig.5 p.5 processing-time UI; Fig.6 p.6 context prediction; Fig.7 p.8 parameter selections; Fig.8 p.8 analysis report; Fig.9 p.9 process maps | caption-only |
| C02_10 | Fig.1 p.32667 transformation gap; Fig.2 p.32667 conceptual foundation; Fig.3 p.32671 three-component architecture; Fig.4 p.32680 radar chart; Fig.5 p.32681 violation categories; Fig.6 p.32682 scalability | caption-only |
| C02_11 | Fig.1 framework of multi-agent in process mining; Fig.2 T_SAD prompt/RAG-provided context; Fig.3 streaming evaluation with two controlled semantic drifts; Tables 1-8 data distribution/performance/ablation | caption-only |
| C02_12 | Table 1 p.7 event-log properties; Table 2 p.7-8 top NA accuracy and RT MSE; Fig.1 p.10 loss curves; Fig.2 p.11 PEFT comparison | caption-only |
| C02_13 | Fig.1 p.296 mechanism overview; Fig.2 p.297 Llama prompt; Fig.3 p.299 status-annotated log snapshot; Fig.4 p.302 OOP earliness | caption-only |
| C02_14 | Fig.1 p.5 method overview; Fig.2 p.7 Streamlit app; Tables 1-3 p.10 expert validation | caption-only |
| C02_15 | Fig.1 p.4 house floor plan and sensors; Fig.2 p.5 sensor logs and ground-truth event log; Table 1 p.8 abstraction accuracy; Table 2 p.9 generated event-log snapshot; Table 3 p.9 behavioral comparison | caption-only |
| C02_16 | Fig.1 p.2 instruction-tuning vs fine-tuning; Fig.2 p.4 instruction-task instance example | caption-only |
| C02_17 | Fig.1 p.3 LLM4NT architecture; Fig.2 p.4 categorical attribute encoding; Table 1 p.5 event logs; Table 3 p.7 MAE results | caption-only |
| C02_18 | Table 1 p.4 related studies; Fig.1 p.5 NEP inference pipeline; Table 2 p.5 benchmark logs; Table 3 p.7 training/evaluation time; Table 4 p.8 accuracy comparison; Table 5 p.8 error analysis | caption-only |
| C02_19 | Fig.1 p.4 discriminative encoder fine-tuning; Fig.2 p.4 constrained generative fine-tuning; Fig.3 p.4 one-shot ICL prompt | caption-only |
| C02_20 | Fig.1 p.2 process automation pipeline; Fig.2 p.7 LLM workflow; Fig.3 p.11 discovered Petri net; Table 1 p.8 NMI; Table 3 p.9 label similarity; Table 4 p.10 retrieve rate | caption-only |
| C02_21 | Fig.1 p.3 Work Tagger UI in Time view; Fig.2 p.5 time spent per researcher; Table 1 p.5 time, rows tagged, and seconds per row | caption-only |
