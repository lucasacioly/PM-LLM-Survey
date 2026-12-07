# Triagem de full text — C03

**Rótulo:** 22 papers: analysis, evaluation, automation, pm4py, strategies, performance

**Status:** Concluído em 2026-11-22

**Base:** 131 registros da etapa 16; C03 possui 22 artigos neste recorte. 14 com PDF disponível foram lidos por completo; 8 sem PDF foram excluídos por decisão prévia.

## Critérios

- Full text disponível: leitura integral do `.txt` gerado por `pdftotext -layout`; decisão registrada em `Decision_Rationale`.
- Sem PDF: `EXCLUDE` com `Exclusion_Reason = Full text unavailable`; IDs sequenciais alocados após os artigos com PDF.
- Codificação RQ2: valores restritos ao vocabulário de `new.txt`; artigos fora do escopo são `EXCLUDE` com justificativa.
- Evidência visual: legendas e manifesto; PNGs extraídos com `pdfimages`, sem interpretação por visão.

## Ordem de leitura e decisões

| ID | Ordem | Decisão | Título |
|---|---:|:--:|---|
| C03_01 | 1 | INCLUDE | An Automating Tendering Performance Interpretation via Process Mining and an LLM-Based Agent |
| C03_02 | 3 | INCLUDE | Convergence of Large Language Models, Internet of Things, and Process Mining: A Systematic Literature Review |
| C03_03 | 5 | INCLUDE | HealthProcessAI: a technical framework and proof-of-concept for LLM-enhanced healthcare process mining |
| C03_04 | 6 | INCLUDE | AI-Enhanced Business Process Automation: A Case Study in the Insurance Domain Using Object-Centric Process Mining |
| C03_05 | 7 | INCLUDE | Bridging the Gap Between Traditional Process Mining and Object-Centric Process Mining † |
| C03_06 | 10 | INCLUDE | Providing Domain Knowledge for Process Mining with ReWOO-Based Agents |
| C03_07 | 13 | INCLUDE | Unlocking Sustainability Compliance: Characterizing the EU Taxonomy for Business Process Management |
| C03_08 | 14 | INCLUDE | Utilizing Large Language Models in Business Process Management: Applications and Challenges |
| C03_09 | 15 | INCLUDE | Building Process Mining Dashboards Manually or AI-assisted with Celonis Views |
| C03_10 | 16 | INCLUDE | Evaluating Large Language Models in Process Mining: Capabilities, Benchmarks, and Evaluation Strategies |
| C03_11 | 18 | INCLUDE | Journey-to-Process Analytics: Fusing Experience with Operations Data |
| C03_12 | 19 | INCLUDE | Measuring, Analyzing and Managing Process Complexity (Extended Abstract) |
| C03_13 | 20 | INCLUDE | PM4Py.LLM: a Comprehensive Module for Implementing PM on LLMs |
| C03_14 | 22 | INCLUDE | WISE: Unraveling Business Process Metrics with Domain Knowledge |
| C03_15 | 2 | EXCLUDE | Bridging Object-Centric Process Mining and LLM-Based Multi-Agent Systems: A Systematic Literature Review |
| C03_16 | 4 | EXCLUDE | Extracting Multi-Destination Tourism Flows Using LLM-Driven Process Mining: A Case Study of Structural Shifts in Thai Domestic Travel via Social Media Group Before-, During-, and After COVID-19 |
| C03_17 | 8 | EXCLUDE | Evaluation of Integrating LLMs with Telemetry Data from Optical Networks |
| C03_18 | 9 | EXCLUDE | Integration of LLM and RAG to Enhance Process Mining for Open Library Book Loans |
| C03_19 | 11 | EXCLUDE | Reimagining Business Processes with Large Language Models |
| C03_20 | 12 | EXCLUDE | Toward Reusable Engineering Knowledge: Generalizing Processes in Digital Triplet Environments with LLMs |
| C03_21 | 17 | EXCLUDE | IPMD: Intentional Process Model Discovery from Event Logs |
| C03_22 | 21 | EXCLUDE | Process Mining Techniques Utilizing ChatGPT: A Comparative Analysis with Disco Software on Call Center Log Data |

## Decisões por artigo

### C03_01 — An Automating Tendering Performance Interpretation via Process Mining and an LLM-Based Agent

- **Decisão:** INCLUDE: clear end-to-end integration of PM outputs and an LLM-based agent for descriptive performance interpretation and recommendations.
- **Notas/correções:** Full-text review 2026-11-22: cluster venue 'and' corrected to full-text '&'; authors expanded from initials to full names. TAXONOMY RESOLVED: multimodal/visual grounding of a process-model image is not distinct from Artifact-grounded. [adopted: Multimodal Artifacts]
- **Tarefa PM / papel LLM:** Descriptive tender performance interpretation; bottleneck and dominant delay-path identification; activity duration summarization; improvement recommendation · Agent (n8n workflow); Interpreter; Report Writer
- **Avaliação:** 100% agreement for 16 activity labels and average durations vs manually computed PM statistics; expert review of four interpretation items (duration summary, bottleneck/flow, suggestions) for logic, realism and relevance; no statistical inter-rater metric
- **RQ1:** 'end-to-end framework that integrates event-log-based process mining with an LLM-based AI agent to automate the interpretation of descriptive tender performance' (C03_01.txt l.35-38)
- **RQ3:** 'The reading of activity names and average activity durations from the process model image is 100% accurate' (C03_01.txt l.516-518; Table VIII p.33038)
- **RQ4:** 'it remains susceptible to prompt sensitivity and overconfidence; therefore, human oversight is necessary' (C03_01.txt l.574-576)
- **Localizador:** C03_01.txt l.35-41; l.309-311; l.391-396; l.516-518; l.566-579; Table VIII p.33038

### C03_02 — Convergence of Large Language Models, Internet of Things, and Process Mining: A Systematic Literature Review

- **Decisão:** Full text confirms a systematic review explicitly analyzing LLMs for process mining (RQ1) plus LLM-IoT-PM convergence; relevant to RQ1 (evolution/use cases), RQ2 (taxonomy/architectures), RQ3 (evaluation gaps) and RQ4 (open challenges), despite being a secondary study.
- **Notas/correções:** Full-text review 2026-11-22: corrected authors to Iman El Kodssi; Hanae Sbai; Nassima Ait Mansour (cluster CSV wrongly split given names into separate authors). Venue IEEE Access confirmed (DOI 10.1109/ACCESS.2026.3696767, vol. 14). Internal inconsistencies in the paper: gap stated as 1.7% in most sections but 2.6% at l.408 and l.587; RQ3 share 55.4% in abstract/intro vs 54.9% in results; some references appear unrelated (e.g., ref [14] on genetic languages). TAXONOMY RESOLVED: IoT sensor-stream tri-convergence and sensor-to-event transformation not covered by Tax_Artifact/Tax_Architecture [adopted: Multimodal Artifacts]; TAXONOMY RESOLVED: technology-readiness (TRL) assessment and bibliometric SLR as study/evaluation type not in Tax_Evaluation [adopted: Secondary Study/Position Paper]; TAXONOMY RESOLVED: latency-accuracy-cost trilemma absent from Tax_Deployment/Tax_Evaluation [adopted: Cost/Latency-constrained].
- **Tarefa PM / papel LLM:** Event log understanding; process discovery; conformance checking; process enhancement/performance analysis; predictive monitoring; anomaly detection; semantic enrichment; sensor-to-event log generation · Interpreter of IoT-derived event logs; Annotator for activity labeling/data transformation; intelligent analysis over process data; Report Writer for natural-language explanations; Agent/end-to-end system integration
- **Avaliação:** Bibliometric counts and temporal/geographic distributions; cross-database validation; inter-rater reliability (Cohen's kappa 0.82 screening, 0.79 architecture selection); NASA-style TRL distribution; sensor-to-event transformation accuracy 65-92% vs 98-99% mission-critical requirement; latency 200-2000 ms; component metrics 73% vs holistic outcomes 27%
- **RQ1:** 'RQ1 research concentrates on event log understanding (40%) and process discovery (30%)' (C03_02.txt l.404-407)
- **RQ3:** 'The convergence field lacks consensus datasets, evaluation metrics, and comparison protocols' (C03_02.txt l.1268-1271)
- **RQ4:** 'convergence appears constrained less by component technology availability and more by what we characterize as super-linear integration barriers' (C03_02.txt l.1217-1222)
- **Localizador:** C03_02.txt l.17-36 abstract; l.404-407 RQ1 themes; l.1046-1060 transformation reliability; l.1125-1136 TRL assessment; l.1217-1223 super-linear barriers; l.1268-1271 methodological gaps; Table 7 p.18 architecture trade-offs; Table 8 p.19 TRL; Table 12 p.23 priorities

### C03_03 — HealthProcessAI: a technical framework and proof-of-concept for LLM-enhanced healthcare process mining

- **Decisão:** INCLUDE: direct LLM-enhanced healthcare process mining framework with implemented PM-tool integration, report interpretation and technical validation.
- **Notas/correções:** Full-text review 2026-11-22: author names expanded from cluster initials; abstract reports 32 reports (8 per case) while Results reports 20 (5 per case, four models), retaining the Results count. TAXONOMY RESOLVED: multi-model consensus/ensemble orchestration is only partially covered by Multi-agent. [adopted: Symbolic/Compound Orchestration]
- **Tarefa PM / papel LLM:** Healthcare/epidemiology process-map interpretation; report generation; process discovery comparison; hypothesis generation; advanced analytics proposed but not evaluated · Interpreter; Report Writer; Hypothesis Generator; automated LLM evaluator
- **Avaliação:** PM discovery F1 = harmonic mean of fitness and precision: DFG 0.89, Heuristics 0.85, Inductive 0.82, ILP 0.79, Alpha 0.76; report rubric with six weighted criteria; seven independent LLM evaluators; Fleiss kappa=0.63; Cronbach alpha=0.92; token/cost per report
- **RQ1:** 'GenAI framework designed to simplify process mining applications in healthcare and epidemiology' (C03_03.txt l.46-52)
- **RQ3:** 'Fleiss’s κ = 0.63 between seven independent LLM evaluators' (C03_03.txt l.577-578; Table 4 p.9)
- **RQ4:** 'LLM-generated outputs were not validated by clinical domain experts' (C03_03.txt l.833-834)
- **Localizador:** C03_03.txt l.46-76; l.180-249; l.395-421; l.530-588; l.830-908; Tables 1-6 p.5-10

### C03_04 — AI-Enhanced Business Process Automation: A Case Study in the Insurance Domain Using Object-Centric Process Mining

- **Decisão:** Full text shows a production LLM deployment whose impact is evaluated with object-centric process mining using recall and DFG/OCEL evidence; directly relevant to RQ1 (documented use case), RQ2 (artifacts, role, architecture), RQ3 (recall benchmarks) and RQ4 (bottleneck shift, privacy, visualization).
- **Notas/correções:** Full-text review 2026-11-22: full text is arXiv:2504.17295v1 (24 Apr 2025); published version LNBIP 558 pp.3-18 (DOI 10.1007/978-3-031-95397-2_1); author names/affiliations confirmed (Linköping University; If P&C Insurance; Stockholm University); cluster CSV abbreviates authors. TAXONOMY GAP: LLM-based 'claim part identification' producing object types inside OCEL and the OCEL 2.0 temporal-validity limitation are not represented in Tax_Artifact; TAXONOMY GAP: 'bottleneck shifting' as an AI-adoption side effect is not captured by Tax_Task/Tax_Evaluation.
- **Tarefa PM / papel LLM:** Object-centric process discovery (OC-DFG, OCPN); log extraction and verification (OCEL 2.0); performance/scalability analysis; bottleneck identification; comparison of human vs AI contribution to claim identification; improvement recommendations · Annotator/classifier of claim parts from unstructured claim descriptions and notes (generates leads for investigators); structured-output generator (XML -> JSON mode -> Structured Outputs)
- **Avaliação:** Recall as primary metric vs 70% human baseline; accuracy, precision, F1 for five model versions in Finnish and English (Table 1: v5 eng recall 0.81, F1 0.81); scalability increase of 1420%; 1.82% vs 27.62% of claims with claim parts; 5 vs 3 cases missed by humans vs AI; OCEL relation-verification heatmap; stakeholder validation
- **RQ1:** 'data collected over 5 months during which both AI and claim handlers worked in parallel to identify claim parts' (C03_04.txt l.219-223)
- **RQ3:** 'model (version 5) to achieve an 81% recall for the English version, surpassing human performance' (C03_04.txt l.307-317)
- **RQ4:** 'the successful adoption of AI in scaling the identification process creates a bottleneck in another process' (C03_04.txt l.677-687)
- **Localizador:** C03_04.txt l.154-167 model development; l.242-278 Table 1 metrics; l.386-405 OCEL extraction/verification; l.514-530 visualization limitations; l.531-570 DFG results; l.677-687 bottleneck shift; l.763-797 lessons learned; Table 1 p.6; Fig.4 p.10; Fig.9 p.13

### C03_05 — Bridging the Gap Between Traditional Process Mining and Object-Centric Process Mining †

- **Decisão:** INCLUDE: although peripheral and review-based, the full text explicitly surveys GenAI/LLM integration in OC-PM and maps it to RQ1/RQ4.
- **Notas/correções:** Full-text review 2026-11-22: authors expanded from cluster initials; proceedings paper presented at ICATH 2025; title dagger is a footnote marker, not part of the substantive title. TAXONOMY RESOLVED: secondary-study/landscape evaluation and peripheral LLM treatment are not represented in Tax_Evaluation/Tax_Role. [adopted: Secondary Study/Position Paper]
- **Tarefa PM / papel LLM:** Conceptual comparison of case-centric and object-centric PM; review of GenAI/LLM uses for process understanding, prediction, anomaly detection and querying · Interpreter (as reported in reviewed literature); no implemented role in this paper
- **Avaliação:** Qualitative synthesis across Fig.1-Fig.3 and Tables 1-5; publication trends; source shares; no accuracy/benchmark metrics
- **RQ1:** 'approaches that integrate Generative AI techniques, including Large Language Models (LLMs), to enhance process understanding and prediction' (C03_05.txt l.32-34)
- **RQ4:** 'Future research is expected to focus on using LLMs to tackle challenges such as log extraction, semantic enrichment, and generating explainable insights' (C03_05.txt l.448-450)
- **Localizador:** C03_05.txt l.31-38; l.175-228; l.370-390; l.441-450; l.467; Tables 1-5 p.3-8

### C03_06 — Providing Domain Knowledge for Process Mining with ReWOO-Based Agents

- **Decisão:** PoC applies an LLM agent inside PM tools for discovery, problem identification and improvement recommendations, with a quantitative report-specificity evaluation; relevant to RQ1, RQ2 (agent role/tool architecture), RQ3 (ablation and specificity metric) and RQ4 (hallucination, generic knowledge, missing user tests).
- **Notas/correções:** Full-text review 2026-11-22: venue/year confirmed as LNBIP 533 (2025), pp.663-676, DOI 10.1007/978-3-031-82225-4_49; proceedings are ICPM 2024 Workshops. Cluster CSV abbreviates authors; full names recovered from full text. TAXONOMY GAP: 'ecosystem domain knowledge' (external/internal organizational knowledge generated by an LLM) is not represented in Tax_Role or Tax_Artifact; TAXONOMY GAP: 'process-component specificity' of generated reports is not captured by Tax_Evaluation.
- **Tarefa PM / papel LLM:** Process discovery (DFG, Petri net, BPMN, heuristic net, decision tree); problem identification (inefficiencies, audit risks); descriptive questions over event logs/process models; improvement recommendations; automated report generation · Agent: ReWOO planner/worker/solver orchestrating tools; Hypothesis Generator for explanations of process issues; Report Writer producing ecosystem domain-knowledge reports; Interface for high-level user intent and clarifying dialogue
- **Avaliação:** Ablation comparing PM4PY LLM query, GPT Researcher and the PoC via qualitative output analysis; Table 2 average share of process-component-specific content: 92.58% (environmental risk/P2P/DFG), 90.07% (audit risk/O2C/DFG), 82.10% (IT cyber/incident handling/temporal profile), 74.37% (inefficiencies/AP/variants), 68.64% (operational risk/travel/variants), 66.96% (regulatory risk/loan/temporal profile); all above 65%
- **RQ1:** 'our PoC provided more in-depth external ecosystem domain knowledge about specific process components compared to the other systems in the experiment' (C03_06.txt l.515-521)
- **RQ3:** 'over 65% of the content represented information (external ecosystem domain knowledge) specific to the process component(s)' (C03_06.txt l.474-478)
- **RQ4:** 'we haven't run a full end-user test with domain experts' (C03_06.txt l.481-486)
- **Localizador:** C03_06.txt l.105-111 ReWOO framework; l.190-230 conceptual framework; l.246-342 PoC tools; l.359-427 ablation; l.436-478 Table 2 qualitative analysis; l.481-507 limitations; Table 1 p.9; Table 2 p.10; Fig.3 p.6; Fig.4 p.7; Fig.5 p.7; Fig.6 p.8

### C03_07 — Unlocking Sustainability Compliance: Characterizing the EU Taxonomy for Business Process Management

- **Decisão:** INCLUDE: LLM pipeline directly extracts and characterizes constraints for BPM conformance checking and evaluates their operationalizability.
- **Notas/correções:** Full-text review 2026-11-22: full text is arXiv:2408.11386v2 (12 Sep 2024) of the 2025 LNCS/CAISE paper; authors expanded from cluster initials. TAXONOMY RESOLVED: regulatory constraint characterization/operationalization for prescriptive models is not distinct from Conformance; regulatory texts are not an explicit Tax_Artifact. [adopted: Rule/SOP-grounded; Normative Rules/Declarative Constraints]
- **Tarefa PM / papel LLM:** Characterization of EU Taxonomy constraints for conformance checking; extraction of process-relevant constraints; feasibility assessment for prescriptive-model creation · Annotator/characterizer; Interpreter (constraint-type classification)
- **Avaliação:** Plausibility of 357 manually reviewed characterizations: 308 entirely, 24 largely, 8 somewhat, 17 implausible; mean 2.74/3; 340/357 at least somewhat plausible; about 80% (1,313/1,636) considered usable for conformance checking
- **RQ1:** 'few-shot learning pipeline to characterize the constraints of the taxonomy with the help of an LLM' (C03_07.txt l.33-35)
- **RQ3:** '340 of 357 characterizations are at least assessed as somewhat plausible' (C03_07.txt l.663-665; Table 1 p.14)
- **RQ4:** 'technical limitations of LLMs, such as “confabulations”, “hallucinations” and inherent biases' (C03_07.txt l.736-737)
- **Localizador:** C03_07.txt l.23-40; l.525-547; l.552-570; l.640-676; l.692-749; Table 1 p.14

### C03_08 — Utilizing Large Language Models in Business Process Management: Applications and Challenges

- **Decisão:** Full text confirms a systematic review of LLM applications across the BPM lifecycle with a dedicated process-mining section (8/42 studies) and a practical Streamlit tool; relevant to RQ1 (evolution), RQ2 (lifecycle/roles), RQ3 (benchmarks/metrics) and RQ4 (privacy, hallucination, interpretability, fairness).
- **Notas/correções:** Full-text review 2026-11-22: full author names recovered from full text (Mahmoud Boghdady Abdel Wahab; Sherif A. Mazen; Iman M. A. Helal); cluster CSV abbreviates them. Title in manifest/cluster reads 'Business ProcessManagement' (missing space); full text line-broken title reads 'Business Process Management'. Year 2025 and venue confirmed (J. Comput. Sci. 21(8):1921-1932). TAXONOMY GAP: BPM-lifecycle-wide survey plus interactive demo does not fit the task-centric Tax_Task; TAXONOMY RESOLVED: SLR + demonstration-tool format has no matching Tax_Evaluation value. [adopted: Secondary Study/Position Paper]
- **Tarefa PM / papel LLM:** Review of process modeling/discovery, process analysis and optimization, execution and monitoring (anomaly detection), process mining (event-log analysis, compliance checking, querying) and datasets/benchmarks across the BPM lifecycle; Streamlit demo spans identification, discovery, analysis, redesign and monitoring · Surveyed roles: Code Generator for BPMN/Petri-net models, Hypothesis Generator, Interface for natural-language process control, Query Generator, Report Writer for explanations, Agent (agentic BPM); the authors' demo uses zero-shot prompting across five BPM stages
- **Avaliação:** Descriptive distribution of the 42 papers (modeling 6/14%, analysis/optimization 6/14%, execution/monitoring 5/11%, mining/datasets 8/19%, generic capabilities 17/42%); results cited from surveyed works: 72% usability improvement in a 17-company pilot, near-perfect one/few-shot rework-anomaly detection, PM-LLM-Benchmark evaluation-bias findings
- **RQ1:** 'They also enhance event-log analysis, process discovery, and compliance checking in process mining' (C03_08.txt l.193-198)
- **RQ3:** 'offers the first domain-specific evaluation of LLMs on mining tasks' (C03_08.txt l.424-429)
- **RQ4:** 'there are some challenges to integrating LLMs into BPM. Such as data privacy and security' (C03_08.txt l.74-77)
- **Localizador:** C03_08.txt l.11-36 abstract/keywords; l.165-235 methodology and Table 1; l.403-436 process mining section and results; l.437-450 Streamlit demo; l.460-531 challenges; l.545-631 future directions; Table 1 p.3; Fig.4 p.7

### C03_09 — Building Process Mining Dashboards Manually or AI-assisted with Celonis Views

- **Decisão:** INCLUDE: demonstrated LLM assistant configures process-mining dashboard components from natural language and is tied to PM insight delivery.
- **Notas/correções:** Full-text review 2026-11-22: venue refined with ICPM 2024 Tool Demonstration Track and CEUR vol. 3783; authors expanded from cluster initials. TAXONOMY GAP: dashboard/visualization component configuration and data-source item selection are not covered by Interface/Reporting.
- **Tarefa PM / papel LLM:** Process mining dashboard construction; natural-language configuration of dashboard components; KPI/attribute selection; entry-barrier reduction · Interface; component configurator
- **Avaliação:** Adoption/availability reporting: 1,300+ monthly active users of the enhanced View builder since May 2024; LLM configurator in limited availability; ongoing user-research study; no accuracy metric reported
- **RQ1:** 'Celonis Views also offers a LLM assistant for setting up commonly used components' (C03_09.txt l.140-142)
- **RQ3:** 'In an ongoing user research study we examine under which conditions the LLM-assisted component configuration is most helpful' (C03_09.txt l.178-179)
- **RQ4:** 'currently in limited availability, undergoing testing with end-users to identify gaps and necessary enhancements' (C03_09.txt l.164-166)
- **Localizador:** C03_09.txt l.10-19; l.139-156; l.159-166; l.177-184; Fig.1 p.3; Fig.2 p.4

### C03_10 — Evaluating Large Language Models in Process Mining: Capabilities, Benchmarks, and Evaluation Strategies

- **Decisão:** Directly addresses LLM capabilities, benchmarks and output-evaluation strategies for PM tasks with three implementation paradigms; central to RQ2 (taxonomy/architecture), RQ3 (metrics/benchmarks) and RQ4 (hallucination, factuality, context limits).
- **Notas/correções:** Full-text review 2026-11-22: full author names recovered from full text (Alessandro Berti; Humam Kourani; Hannes Häfke; Chiao-Yun Li; Daniel Schuster); cluster CSV abbreviates them. Venue LNBIP 511 pp.13-21 (DOI 10.1007/978-3-031-61007-3_2) confirmed; full text is arXiv:2403.06749v3. Short position/review paper, no deployment reported. TAXONOMY RESOLVED: capability-based LLM selection (context window, visual prompting, text-to-SQL, factuality) and output self-evaluation (confidence/ensembling/self-reflection) are only partly covered by Tax_Evaluation [adopted: Uncertainty/Confidence]; TAXONOMY GAP: 'hypothesis generation with SQL verification' is not captured by any single Tax_Role/Tax_Grounding combination.
- **Tarefa PM / papel LLM:** Process description; process modeling (BPMN and declarative constraints); anomaly detection; root cause analysis; fairness/bias detection; explanation and interpretation of PM visualizations; process improvement; querying via text-to-SQL; automated hypothesis generation · Interpreter of textual abstractions of PM artifacts; Query Generator (text-to-SQL); Code Generator (executable scripts using PM libraries); Hypothesis Generator with SQL-based verification and refinement
- **Avaliação:** Automatic evaluation (formal correctness and conciseness of generated SQL, declarative-constraint correctness); human evaluation (recall of expected insights, precision of insights, feedback-cycle effectiveness); self-evaluation (chain-of-thought, confidence scores, ensembling/majority voting, self-reflection); benchmark classes: traditional, domain knowledge, visual, text-to-SQL, fairness, hypothesis generation
- **RQ1:** 'LLMs facilitate the automation of generating textual descriptions from process data, handling inputs such as event logs or formal process models' (C03_10.txt l.85-92)
- **RQ3:** 'general-purpose benchmarks are already developed and are easily accessible, they are not entirely suited for the task of PM-on-LLMs' (C03_10.txt l.296-302)
- **RQ4:** 'cross-check its outputs against real facts or data, crucial for PM tasks like anomaly detection and root cause analysis' (C03_10.txt l.186-195)
- **Localizador:** C03_10.txt l.85-137 PM tasks and paradigms; l.155-195 required capabilities; l.198-302 benchmarks and Table 1; l.304-333 output evaluation; l.336-348 conclusion; Table 1 p.6; Fig.1 p.2

### C03_11 — Journey-to-Process Analytics: Fusing Experience with Operations Data

- **Decisão:** INCLUDE: GPT-4 is applied to journey-text classification and mapping onto process models/DFGs, directly fusing experience and operations data.
- **Notas/correções:** Full-text review 2026-11-22: cluster author 'Hakomaki ii G.' corrected to 'Gregory Hakomaki II' and 'Leopold H.' expanded to 'Henrik Leopold'; venue refined with ICPM 2024 Tool Demonstration Track and CEUR vol. 3783. TAXONOMY GAP: experience/journey analytics and feedback-to-process mapping are not explicit Tax_Task values; Dice score for multi-label agreement is not in Tax_Evaluation.
- **Tarefa PM / papel LLM:** Experience/journey-data sentiment analysis; process-topic classification; journey-to-process mapping onto BPMN activities/DFG nodes; reporting integrated insights · Annotator (multi-label classification of journey text); Interpreter; Report/insight generation via dashboards
- **Avaliação:** Mean Dice score 0.71 for process topic analysis (one-shot) and 0.50 for journey-to-process mapping (zero-shot); qualitative case studies with companies
- **RQ1:** 'natural language-driven tool that analyzes journey data and maps them to process data and models' (C03_11.txt l.68-70)
- **RQ3:** 'average dice scores of 0.71 and 0.5 for the process topic analysis and journey-to-process mapping, respectively' (C03_11.txt l.189-190)
- **RQ4:** 'the journey-to-process mapping can be significantly enhanced by human-in-the-loop feedback about the validity of the mappings' (C03_11.txt l.194-196)
- **Localizador:** C03_11.txt l.11-21; l.64-70; l.155-165; l.168-196; l.205-213; Table 1 p.3

### C03_12 — Measuring, Analyzing and Managing Process Complexity (Extended Abstract)

- **Decisão:** Peripheral but explicit LLM-in-BPM contribution within a process-mining dissertation; retained under the 'peripheral equivalent' rule, with an explicit low-evidence caveat in Notes.
- **Notas/correções:** Full-text review 2026-11-22: venue CEUR Workshop Proceedings vol.3758 pp.1-5 (2024) confirmed; this is a 5-page extended abstract of a dissertation. The LLM component is only one of seven contributions (ref [15] = Vidgof et al. 2023, LLM for BPM survey) with no LLM experiment reported. Retained INCLUDE as peripheral LLM+BPM theme but flagged as low-evidence. TAXONOMY GAP: process-complexity measurement (entropy metrics) is a PM task not represented in Tax_Task; TAXONOMY RESOLVED: dissertation/extended-abstract format has no matching Tax_Evaluation value. [adopted: Secondary Study/Position Paper]
- **Tarefa PM / papel LLM:** Process complexity measurement from event logs (graph/sequence/variant entropy); event log filtering and log-delta analysis; time-performance analysis; process automation including exploratory LLM use in BPM for conversational/natural-language automation of BPM tasks · Interface for conversational and natural-language automation of tasks along the BPM lifecycle; LLM contribution is mentioned at conceptual level only, with no experiment reported in this abstract
- **Avaliação:** Entropy-based complexity metrics (size, variation, distance; sequence and variant entropy); correlation of log complexity with discovered process-model quality; explanatory regression models for time performance; experiments on synthetic and real-world data plus formal analysis; no LLM-specific metric
- **RQ1:** 'the exploration of Large Language Models (LLMs) in Business Process Management' (C03_12.txt l.146-151)
- **RQ3:** 'combines experimental evaluations on both synthetic and real-world data with formal analysis' (C03_12.txt l.127-131)
- **RQ4:** 'further investigation of the applications of Large Language Models in BPM could lead to innovative strategies for managing process complexity' (C03_12.txt l.180-181)
- **Localizador:** C03_12.txt l.8-19 abstract; l.57-63 three perspectives; l.116-151 approach/RQ3; l.154-181 conclusion and future work; no figures or tables in the extended abstract

### C03_13 — PM4Py.LLM: a Comprehensive Module for Implementing PM on LLMs

- **Decisão:** INCLUDE: paper presents a concrete open-source PM4Py module implementing multiple LLM/PM integration paradigms.
- **Notas/correções:** Full-text review 2026-11-22: cluster Authors was empty and filled from full text as Alessandro Berti; venue refined to arXiv:2404.06035v1 (9 Apr 2024); cluster abstract contains extraction artifact '△ Less'; extracted figure images are 88-byte placeholders. TAXONOMY RESOLVED: library/API-level PM-on-LLM module and multimodal visual abstraction are only partially covered by Tool-augmented/Artifact-grounded. [adopted: Multimodal Artifacts]
- **Tarefa PM / papel LLM:** Querying; discovery; conformance checking; anomaly detection; log/artifact abstraction; code generation; hypothesis formulation with SQL verification · Query Generator; Code Generator; Hypothesis Generator; Interpreter of textual/visual PM abstractions
- **Avaliação:** No quantitative evaluation; illustrative examples/commands and example scripts for textual/visual abstractions, SQL queries, code generation and hypothesis refinement
- **RQ1:** 'how pm4py, allowing for the implementation of different paradigms, integrates with large language models' (C03_13.txt l.44-46)
- **RQ4:** 'might suffer from privacy (data needs to be provided to the LLM) and hallucinations by the LLM/LVLM' (C03_13.txt l.67-69)
- **Localizador:** C03_13.txt l.19-24; l.44-91; l.100-180; l.205-266; l.269; Tables 1-2 p.3-4

### C03_14 — WISE: Unraveling Business Process Metrics with Domain Knowledge

- **Decisão:** LLM (ChatGPT-4o) is used within a PM analysis method for norm support and automated report generation, evaluated on BPIC 2019 and an industrial case; relevant to RQ1 (use case), RQ2 (artifacts/roles), RQ3 (comparison with challenge papers) and RQ4 (human-in-the-loop, generic recommendations, validation).
- **Notas/correções:** Full-text review 2026-11-22: arXiv:2410.04387v1 (6 Oct 2024) preprint; authors Urszula Jessen and Dirk Fahland (cluster CSV already lists full first name for Jessen). LLM is a supporting/analyst component, not the core WISE scoring method. TAXONOMY RESOLVED: 'Process Norm' (weighted declarative constraints defining desired behavior for deviation scoring) is not represented in Tax_Artifact [adopted: Rule/SOP-grounded; Normative Rules/Declarative Constraints]; TAXONOMY GAP: 'contextual/collective outlier detection with domain-knowledge norms' maps only partially onto Tax_Task=Anomaly Detection+Conformance.
- **Tarefa PM / papel LLM:** Anomaly/outlier detection (contextual and collective); conformance to weighted Process Norms; deviation and performance scoring; root-cause analysis of inefficiencies; improvement recommendations; automated report generation · Analyst-support role: supports Process Norm creation and weight assignment, analyzes individual figures, generates full reports with management summaries and improvement plans; Report Writer; Hypothesis Generator; Interpreter of scoring results; Annotator of constraints when domain experts are unavailable
- **Avaliação:** Normalized instance scores (Si, Sinorm) from weighted penalty functions across five norm layers; score distributions aggregated per feature (heatmaps, boxplots); shared-word comparison between challenge papers and automated report (Fig.6); qualitative feedback from process owners; industrial case-study findings and recommendations
- **RQ1:** 'Our automated workflow allows for utilizing Large Language Models in the role of the analyst' (C03_14.txt l.345-352)
- **RQ3:** 'We assessed how the automated report differed from the manually analyzed results in the BPIC 2019 challenge papers' (C03_14.txt l.304-309)
- **RQ4:** 'the human in the loop is still necessary to deliver reports that are exactly aligned with stakeholders expectations' (C03_14.txt l.328-334)
- **Localizador:** C03_14.txt l.10-35 abstract; l.52-78 WISE steps; l.95-107 step 2 (LLM for constraints); l.128-168 Process Norm definition; l.222-227 automatic norm generation; l.268-333 BPIC 2019 evaluation; l.335-411 industrial case; l.453-465 conclusion; Fig.3 p.4; Fig.5 p.5; Fig.6 p.5; Table I p.4

## Excluídos por indisponibilidade de full text

| ID | Ordem | Título | Motivo |
|---|---:|---|---|
| C03_15 | 2 | Bridging Object-Centric Process Mining and LLM-Based Multi-Agent Systems: A Systematic Literature Review | Full text unavailable |
| C03_16 | 4 | Extracting Multi-Destination Tourism Flows Using LLM-Driven Process Mining: A Case Study of Structural Shifts in Thai Domestic Travel via Social Media Group Before-, During-, and After COVID-19 | Full text unavailable |
| C03_17 | 8 | Evaluation of Integrating LLMs with Telemetry Data from Optical Networks | Full text unavailable |
| C03_18 | 9 | Integration of LLM and RAG to Enhance Process Mining for Open Library Book Loans | Full text unavailable |
| C03_19 | 11 | Reimagining Business Processes with Large Language Models | Full text unavailable |
| C03_20 | 12 | Toward Reusable Engineering Knowledge: Generalizing Processes in Digital Triplet Environments with LLMs | Full text unavailable |
| C03_21 | 17 | IPMD: Intentional Process Model Discovery from Event Logs | Full text unavailable |
| C03_22 | 21 | Process Mining Techniques Utilizing ChatGPT: A Comparative Analysis with Disco Software on Call Center Log Data | Full text unavailable |

## Evidências para as RQs

### RQ1 — casos de uso documentados

- **C03_01:** 'end-to-end framework that integrates event-log-based process mining with an LLM-based AI agent to automate the interpretation of descriptive tender performance' (C03_01.txt l.35-38)
- **C03_02:** 'RQ1 research concentrates on event log understanding (40%) and process discovery (30%)' (C03_02.txt l.404-407)
- **C03_03:** 'GenAI framework designed to simplify process mining applications in healthcare and epidemiology' (C03_03.txt l.46-52)
- **C03_04:** 'data collected over 5 months during which both AI and claim handlers worked in parallel to identify claim parts' (C03_04.txt l.219-223)
- **C03_05:** 'approaches that integrate Generative AI techniques, including Large Language Models (LLMs), to enhance process understanding and prediction' (C03_05.txt l.32-34)
- **C03_06:** 'our PoC provided more in-depth external ecosystem domain knowledge about specific process components compared to the other systems in the experiment' (C03_06.txt l.515-521)
- **C03_07:** 'few-shot learning pipeline to characterize the constraints of the taxonomy with the help of an LLM' (C03_07.txt l.33-35)
- **C03_08:** 'They also enhance event-log analysis, process discovery, and compliance checking in process mining' (C03_08.txt l.193-198)
- **C03_09:** 'Celonis Views also offers a LLM assistant for setting up commonly used components' (C03_09.txt l.140-142)
- **C03_10:** 'LLMs facilitate the automation of generating textual descriptions from process data, handling inputs such as event logs or formal process models' (C03_10.txt l.85-92)
- **C03_11:** 'natural language-driven tool that analyzes journey data and maps them to process data and models' (C03_11.txt l.68-70)
- **C03_12:** 'the exploration of Large Language Models (LLMs) in Business Process Management' (C03_12.txt l.146-151)
- **C03_13:** 'how pm4py, allowing for the implementation of different paradigms, integrates with large language models' (C03_13.txt l.44-46)
- **C03_14:** 'Our automated workflow allows for utilizing Large Language Models in the role of the analyst' (C03_14.txt l.345-352)

### RQ2 — taxonomia observada em C03

| Dimensão | Valores observados |
|---|---|
| Task | Anomaly Detection, Conformance, Discovery, Log Extraction/Enrichment, Performance, Prediction, Querying, Recommendation, Reporting |
| Role | Agent, Annotator, Code Generator, Hypothesis Generator, Interface, Interpreter, Query Generator, Report Writer |
| Grounding | Artifact-grounded, Auditable, Code-verified, Human-verified, Query-verified, Rule/SOP-grounded, Self-correcting, Ungrounded |
| Deployment | Auditable/Compliant, Cloud/API, Cost/Latency-constrained, Enterprise, High-stakes, Local/Private, Open-source, Prototype |
| Evaluation | Benchmark, Case Study, Examples, Expert Review, LLM-as-judge, PM Metrics, Secondary Study/Position Paper, Text Quality, Uncertainty/Confidence, User Study |
| Architecture | Abstraction-based, Fine-tuning, Human-in-the-loop, Multi-agent, NL→Code, NL→SQL, Prompt-only, RAG, Symbolic/Compound Orchestration, Tool-augmented |
| Artifact | DFGs, Event Logs, Metadata, Multimodal Artifacts, Normative Rules/Declarative Constraints, OCEL, Process Models, Reports, Variants, Visualizations |

**Gaps de vocabulário sinalizados:**

- TAXONOMY RESOLVED: 'Process Norm' (weighted declarative constraints defining desired behavior for deviation scoring) is not represented in Tax_Artifact [adopted: Rule/SOP-grounded; Normative Rules/Declarative Constraints]
- 'bottleneck shifting' as an AI-adoption side effect is not captured by Tax_Task/Tax_Evaluation.
- 'contextual/collective outlier detection with domain-knowledge norms' maps only partially onto Tax_Task=Anomaly Detection+Conformance.
- 'ecosystem domain knowledge' (external/internal organizational knowledge generated by an LLM) is not represented in Tax_Role or Tax_Artifact
- 'hypothesis generation with SQL verification' is not captured by any single Tax_Role/Tax_Grounding combination.
- 'process-component specificity' of generated reports is not captured by Tax_Evaluation.
- BPM-lifecycle-wide survey plus interactive demo does not fit the task-centric Tax_Task
- TAXONOMY RESOLVED: IoT sensor-stream tri-convergence and sensor-to-event transformation not covered by Tax_Artifact/Tax_Architecture [adopted: Multimodal Artifacts]
- LLM-based 'claim part identification' producing object types inside OCEL and the OCEL 2.0 temporal-validity limitation are not represented in Tax_Artifact
- TAXONOMY RESOLVED: SLR + demonstration-tool format has no matching Tax_Evaluation value. [adopted: Secondary Study/Position Paper]
- TAXONOMY RESOLVED: capability-based LLM selection (context window, visual prompting, text-to-SQL, factuality) and output self-evaluation (confidence/ensembling/self-reflection) are only partly covered by Tax_Evaluation [adopted: Uncertainty/Confidence]
- dashboard/visualization component configuration and data-source item selection are not covered by Interface/Reporting.
- TAXONOMY RESOLVED: dissertation/extended-abstract format has no matching Tax_Evaluation value. [adopted: Secondary Study/Position Paper]
- experience/journey analytics and feedback-to-process mapping are not explicit Tax_Task values
- TAXONOMY RESOLVED: latency-accuracy-cost trilemma absent from Tax_Deployment/Tax_Evaluation. [adopted: Cost/Latency-constrained]
- TAXONOMY RESOLVED: library/API-level PM-on-LLM module and multimodal visual abstraction are only partially covered by Tool-augmented/Artifact-grounded. [adopted: Multimodal Artifacts]
- TAXONOMY RESOLVED: multi-model consensus/ensemble orchestration is only partially covered by Multi-agent. [adopted: Symbolic/Compound Orchestration]
- TAXONOMY RESOLVED: multimodal/visual grounding of a process-model image is not distinct from Artifact-grounded. [adopted: Multimodal Artifacts]
- process-complexity measurement (entropy metrics) is a PM task not represented in Tax_Task
- TAXONOMY RESOLVED: regulatory constraint characterization/operationalization for prescriptive models is not distinct from Conformance [adopted: Rule/SOP-grounded; Normative Rules/Declarative Constraints]
- TAXONOMY RESOLVED: secondary-study/landscape evaluation and peripheral LLM treatment are not represented in Tax_Evaluation/Tax_Role. [adopted: Secondary Study/Position Paper]
- TAXONOMY RESOLVED: technology-readiness (TRL) assessment and bibliometric SLR as study/evaluation type not in Tax_Evaluation [adopted: Secondary Study/Position Paper]

### RQ3 — avaliação, métricas e benchmarks

- **C03_01:** 'The reading of activity names and average activity durations from the process model image is 100% accurate' (C03_01.txt l.516-518; Table VIII p.33038)
- **C03_02:** 'The convergence field lacks consensus datasets, evaluation metrics, and comparison protocols' (C03_02.txt l.1268-1271)
- **C03_03:** 'Fleiss’s κ = 0.63 between seven independent LLM evaluators' (C03_03.txt l.577-578; Table 4 p.9)
- **C03_04:** 'model (version 5) to achieve an 81% recall for the English version, surpassing human performance' (C03_04.txt l.307-317)
- **C03_06:** 'over 65% of the content represented information (external ecosystem domain knowledge) specific to the process component(s)' (C03_06.txt l.474-478)
- **C03_07:** '340 of 357 characterizations are at least assessed as somewhat plausible' (C03_07.txt l.663-665; Table 1 p.14)
- **C03_08:** 'offers the first domain-specific evaluation of LLMs on mining tasks' (C03_08.txt l.424-429)
- **C03_09:** 'In an ongoing user research study we examine under which conditions the LLM-assisted component configuration is most helpful' (C03_09.txt l.178-179)
- **C03_10:** 'general-purpose benchmarks are already developed and are easily accessible, they are not entirely suited for the task of PM-on-LLMs' (C03_10.txt l.296-302)
- **C03_11:** 'average dice scores of 0.71 and 0.5 for the process topic analysis and journey-to-process mapping, respectively' (C03_11.txt l.189-190)
- **C03_12:** 'combines experimental evaluations on both synthetic and real-world data with formal analysis' (C03_12.txt l.127-131)
- **C03_14:** 'We assessed how the automated report differed from the manually analyzed results in the BPIC 2019 challenge papers' (C03_14.txt l.304-309)

### RQ4 — desafios em aberto

- **C03_01:** 'it remains susceptible to prompt sensitivity and overconfidence; therefore, human oversight is necessary' (C03_01.txt l.574-576)
- **C03_02:** 'convergence appears constrained less by component technology availability and more by what we characterize as super-linear integration barriers' (C03_02.txt l.1217-1222)
- **C03_03:** 'LLM-generated outputs were not validated by clinical domain experts' (C03_03.txt l.833-834)
- **C03_04:** 'the successful adoption of AI in scaling the identification process creates a bottleneck in another process' (C03_04.txt l.677-687)
- **C03_05:** 'Future research is expected to focus on using LLMs to tackle challenges such as log extraction, semantic enrichment, and generating explainable insights' (C03_05.txt l.448-450)
- **C03_06:** 'we haven't run a full end-user test with domain experts' (C03_06.txt l.481-486)
- **C03_07:** 'technical limitations of LLMs, such as “confabulations”, “hallucinations” and inherent biases' (C03_07.txt l.736-737)
- **C03_08:** 'there are some challenges to integrating LLMs into BPM. Such as data privacy and security' (C03_08.txt l.74-77)
- **C03_09:** 'currently in limited availability, undergoing testing with end-users to identify gaps and necessary enhancements' (C03_09.txt l.164-166)
- **C03_10:** 'cross-check its outputs against real facts or data, crucial for PM tasks like anomaly detection and root cause analysis' (C03_10.txt l.186-195)
- **C03_11:** 'the journey-to-process mapping can be significantly enhanced by human-in-the-loop feedback about the validity of the mappings' (C03_11.txt l.194-196)
- **C03_12:** 'further investigation of the applications of Large Language Models in BPM could lead to innovative strategies for managing process complexity' (C03_12.txt l.180-181)
- **C03_13:** 'might suffer from privacy (data needs to be provided to the LLM) and hallucinations by the LLM/LVLM' (C03_13.txt l.67-69)
- **C03_14:** 'the human in the loop is still necessary to deliver reports that are exactly aligned with stakeholders expectations' (C03_14.txt l.328-334)

## Manifesto de figuras (C03)

- Diretório: `figures/C03_<ID>/` com PNGs extraídos por `pdfimages -png`.
- Status padrão: `caption-only`; nenhuma figura foi interpretada por visão.

| ID | Figuras/Tabelas | Status |
|---|---|:--:|
| C03_01 | Fig.1 p.33033 framework; Fig.2 p.33035 tendering activities; Fig.3 p.33036 DFG; Fig.4 p.33036 n8n agent design; Table V p.33035 durations; Table VI p.33037 prompt; Table VII p.33037 generated report; Table VIII p.33038 validation | caption-only |
| C03_02 | Fig.1 p.3 PRISMA flow; Fig.5 p.11 RQ4 temporal growth; Fig.6 p.13 convergence gap; Fig.7 p.15 3D taxonomy; Fig.8 p.16 layered architecture; Table 7 p.18 architecture comparison; Table 8 p.19 TRL; Table 12 p.23 research priorities | caption-only |
| C03_03 | Fig.1 p.3 six-module architecture; Fig.2 p.6 infection state logic; Fig.3 p.7 organ-dysfunction logic; Fig.4 p.10 model scores; Fig.5 p.11 sepsis process map; Fig.6-9 p.12-14 process maps; Table 3 p.7-8 discovery F1; Table 4 p.9 LLM scores; Table 5 p.9 cost; Table 6 p.10 orchestration comparison | caption-only |
| C03_04 | Fig.1 p.3 BPR/CRISP-DM/OCPM2 methodology; Fig.2 p.8 UML conceptual model; Fig.3 p.9 OCEL verification heatmap; Fig.4 p.10 overall DFG; Fig.5 p.11 human DFG; Fig.6 p.11-12 AI DFG; Fig.7 p.12 OC-DFG missed by AI; Fig.8 p.13 OC-DFG missed by humans; Fig.9 p.13 investigation counts; Table 1 p.6 model metrics | caption-only |
| C03_05 | Fig.1 p.4 publication growth; Fig.2 p.5 source distribution; Fig.3 p.7 case-centric-to-OC-PM transition; Table 1 p.3 selection criteria; Table 2 p.4 sources; Table 3 p.5 case-centric limitations; Table 4 p.6 OC-PM solutions; Table 5 p.8 LLM relevance | caption-only |
| C03_06 | Fig.1 p.4 domain-knowledge types; Fig.2 p.4 conceptual framework; Fig.3 p.6 PoC architecture; Fig.4 p.7 architecture flow; Fig.5 p.7 ReWOO graph; Fig.6 p.8 sample generated report; Table 1 p.9 ablation analysis; Table 2 p.10 specificity scores | caption-only |
| C03_07 | Fig.1 p.2 conformance-monitoring overview; Fig.2 p.5 EU Taxonomy concepts; Fig.3 p.8 characterization pipeline; Listing 1.1 p.10 prompt template; Fig.4 p.12 constraints by sector; Fig.5 p.14 constraints by objective; Table 1 p.14 plausibility | caption-only |
| C03_08 | Fig.1 p.2 LLMs across business domains; Fig.2 p.2 selection methodology; Fig.3 p.3 research keywords; Fig.4 p.7 Streamlit BPM-lifecycle app; Table 1 p.3 source distribution | caption-only |
| C03_09 | Fig.1 p.3 improved View building experience; Fig.2 p.4 LLM assistant configuring a table component | caption-only |
| C03_10 | Fig.1 p.2 outline of contributions; Table 1 p.6 mapping of PM tasks, paradigms and benchmark classes | caption-only |
| C03_11 | Fig.1 p.2 text-analysis dashboard with process topics/sentiment; Table 1 p.3 six expert-defined topics; Fig.2 p.4 DFG/event-log dashboard with sentiment and feedback clusters | caption-only |
| C03_13 | Table 1 p.3 textual abstractions of PM artifacts; Table 2 p.4 visualization methods; example scripts p.5-6 hypothesis generation | none |
| C03_14 | Fig.1 p.1 WISE methodology; Fig.2 p.3 structural/contextual outliers; Fig.3 p.4 score distribution BPIC 2019; Fig.4 p.4 filtered heatmap; Fig.5 p.5 ChatGPT-4 analysis excerpt; Fig.6 p.5 shared words BPIC papers vs report; Fig.7 p.6 project phases; Fig.8 p.6 scores by location; Fig.9 p.6 scores by material group; Table I p.4 layer scores | caption-only |
