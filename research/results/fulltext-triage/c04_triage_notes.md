# Triagem de full text — C04

**Rótulo:** 18 papers: learning, modeling, reasoning, logic, explanations, complex

**Status:** Concluído em 2026-11-22

**Base:** 131 registros da etapa 16; C04 possui 18 artigos neste recorte. 13 com PDF disponível foram lidos por completo; 5 sem PDF foram excluídos por decisão prévia.

## Critérios

- Full text disponível: leitura integral do `.txt` gerado por `pdftotext -layout`; decisão registrada em `Decision_Rationale`.
- Sem PDF: `EXCLUDE` com `Exclusion_Reason = Full text unavailable`; IDs sequenciais alocados após os artigos com PDF.
- Codificação RQ2: valores restritos ao vocabulário de `new.txt`; artigos fora do escopo são `EXCLUDE` com justificativa.
- Evidência visual: legendas e manifesto; PNGs extraídos com `pdfimages`, sem interpretação por visão.

## Ordem de leitura e decisões

| ID | Ordem | Decisão | Título |
|---|---:|:--:|---|
| C04_01 | 1 | INCLUDE | A conversational tool for AI-driven feedback for UML modeling |
| C04_02 | 2 | INCLUDE | Automatic Generation of ABM Narratives Using Simulation Traces and LLM |
| C04_03 | 3 | INCLUDE | Building a Process-Modeling Tool using Agentic AI: An Experience Report on PM4Py-UCM |
| C04_04 | 4 | INCLUDE | Evaluating LLM-Based Process Explanations under Progressive Behavioral-Input Reduction |
| C04_05 | 6 | INCLUDE | Extracting declarative constraints for process modeling from natural language descriptions with large language models |
| C04_06 | 7 | INCLUDE | FIDES: A Neuro-Symbolic Conversational Tool for Faithful Production Process Intelligence |
| C04_07 | 8 | INCLUDE | M2-PALE: A Framework for Explaining Multi-Agent MCTS--Minimax Hybrids via Process Mining and LLMs |
| C04_08 | 11 | INCLUDE | Knowledge-Driven Hallucination in Large Language Models: An Empirical Study on Process Modeling |
| C04_09 | 14 | INCLUDE | Petri Net of Thoughts: A Structure-Enhanced Prompting Approach for Process-Aware Artificial Intelligence |
| C04_10 | 15 | INCLUDE | Mining Epistemic Actions of Programming Problem Solving with Chat-GPT |
| C04_11 | 16 | INCLUDE | Re-Thinking Process Mining in the AI-Based Agents Era |
| C04_12 | 17 | INCLUDE | Towards Large Language Model Architectures for Knowledge Acquisition and Strategy Synthesis |
| C04_13 | 18 | INCLUDE | Why are my Pizzas late? |
| C04_14 | 5 | EXCLUDE | Evaluation of an Architecture for an LLM-Based Analytics System for Exploratory Process Mining |
| C04_15 | 9 | EXCLUDE | Transparent AI Feedback via Process-Aware Modeling: An Educational Middleware Approach |
| C04_16 | 10 | EXCLUDE | AI- Powered Workflow Visualization from PDF Documents through LLM- Driven Automation |
| C04_17 | 12 | EXCLUDE | Leveraging LLMs to Discover Causal Dependencies: A Case Study on a University Program |
| C04_18 | 13 | EXCLUDE | LLM-Driven Knowledge Extraction in Temporal and Description Logics |

## Decisões por artigo

### C04_01 — A conversational tool for AI-driven feedback for UML modeling

- **Decisão:** INCLUDE: full text shows an RAG/fine-tuned LLM feedback module whose prompts are grounded in declarative process discovery and conformance checking of XES event logs from modeling sessions.
- **Notas/correções:** Full-text review 2026-11-22: authors given por extenso no full text (Pasquale Ardimento; Mario Luca Bernardi; Marta Cimitile; Michele Scalera); cluster traz apenas abreviaturas. Extends prior UML Miner versions [1,6]. TAXONOMY GAP: UML/modeling-artifact representations (NL diagram synopsis + XML) and pedagogical feedback quality metrics (readability, toxicity, contradiction, bias) not covered by Tax_Artifact/Tax_Evaluation.
- **Tarefa PM / papel LLM:** Discovery; Conformance; Reporting · Interface; Interpreter; Report Writer
- **Avaliação:** Toxicity probability (Vidgen et al.); internal contradiction via NLI sentence-pair probabilities (Nie et al.); bias probability (DBias, Raza et al.); token and character length; Flesch-Kincaid Grade Level readability; five-point Likert questionnaire (usability, feedback clarity, modeling impact, feature usefulness); Wilcoxon signed-rank tests vs neutral midpoint (all p<0.001); compared DeepSeek V3 distilled, QWen-2.5 and LLaMA-3 405B quantized
- **RQ1:** 'the detected violations, together with the diagram's natural language and XML representations, are integrated into a retrieval-augmented generation-enabled large language model' C04_01.txt l.23-26
- **RQ3:** 'We inspect the full empirical distributions of the six evaluation metrics' C04_01.txt l.1269-1273; 'all three LLMs received statistically significant positive ratings across all dimensions (p<0.001)' l.1422-1425
- **RQ4:** 'These "init-type" false positives, if not filtered, could distort aggregated metrics' C04_01.txt l.1467-1470; 'The study's external validity is also limited' l.1477-1479
- **Localizador:** C04_01.txt l.15-31; l.79-86; l.343-373; l.483-512; l.946-1024; l.1095-1144; l.1262-1318; l.1436-1496; Fig.1 p.4 architecture; Fig.7 p.13 box-plots; Table 8 p.14; Table 9 p.15

### C04_02 — Automatic Generation of ABM Narratives Using Simulation Traces and LLM

- **Decisão:** INCLUDE: full text documents a case where PM (DFG discovery and BPMN visualization over simulation event logs) feeds an LLM that produces execution-based narratives; a peripheral but explicit LLM+PM use case with verification, outside classical business process settings.
- **Notas/correções:** Full-text review 2026-11-22: autores por extenso no full text (Zenith Arnejo; Benoit Gaudou; Mehdi Saqalli; Nathaniel Bantayan); cluster traz abreviaturas. Titulo do PDF em sentence case; cluster registra volume 16227 LNAI enquanto o venue e LNCS. TAXONOMY GAP: 'narrative explanation / ABM communication and verification' as a task (closest Reporting/Conformance); 'simulation logs as event logs' provenance (closest Event Logs).
- **Tarefa PM / papel LLM:** Discovery; Reporting · Interpreter; Report Writer
- **Avaliação:** Jaccard similarity between source summary text and LLM-generated narrative (53.60%, interpreted as intentional inferential distance); manual fidelity check of narrative claims against simulation observations (Fig.6) and of the process map against implementation code
- **RQ1:** 'generating execution-based narratives for ABMs using simulation logs and large language models' C04_02.txt l.69-70
- **RQ3:** 'For the Jaccard coefficient, we determined a 53.60% similarity' C04_02.txt l.387-388
- **RQ4:** 'the LLM struggled to retain the information provided and generated from previous prompts' C04_02.txt l.277-278
- **Localizador:** C04_02.txt l.47-82; l.119-142; l.181-236; l.239-263; l.266-308; l.311-359; l.367-412; l.414-449; Table 1 p.7; Fig.1 p.3; Fig.5 p.9; Fig.6 p.10

### C04_03 — Building a Process-Modeling Tool using Agentic AI: An Experience Report on PM4Py-UCM

- **Decisão:** INCLUDE: full text combines LLMs and PM centrally - an LLM coding agent builds a PM tool and LLMs plus process mining are used to mine/analyze the resulting agent-development event logs.
- **Notas/correções:** Full-text review 2026-11-22: cluster CSV sem autores; full text: Daniel Amyot (University of Ottawa); arXiv:2607.28825v1, 30 Jul 2026. TAXONOMY GAP: 'AI coding agent that builds PM tooling' and 'reflexive mining of agent development logs' fit neither Tax_Role nor Tax_Task cleanly (mapped to Agent/Code Generator/Annotator and Discovery).
- **Tarefa PM / papel LLM:** Discovery; Reporting · Agent; Code Generator; Annotator
- **Avaliação:** Fixes 33.8% vs features 14.8% (2.3:1); corrects_agent 18.0% (57/317 turns); cross_cutting 9.8%; ~28:1 tool-action/turn; 90.6% line coverage over ~880 pytest cases; radon cyclomatic complexity 5.6 (69% blocks A), maintainability index 70 (95% files A); Bandit 0 high/0 medium/12 benign low findings; pip-audit 0 CVEs/59 packages; import-linter 2/2 contracts; keyword-labeling baseline compared to LLM gold labels
- **RQ1:** 'PM4Py-UCM, an open-source tool that mines Use Case Map (UCM) models from event logs' C04_03.txt l.22-24
- **RQ3:** 'fixes outnumber features 2.3:1, with ≈18% of turns for correcting agent errors' C04_03.txt l.35-36; '90.6% line coverage (7,236 of 7,983 lines over ≈880 pytest cases)' l.447-448
- **RQ4:** 'trust in PM4Py-UCM came not from the agent but from the scaffolding around it' C04_03.txt l.622-624; 'LLMs produce plausible structure but struggle with exact conformance to a standardized metamodel' l.525-527
- **Localizador:** C04_03.txt l.11-44; l.59-98; l.142-174; l.234-317; l.320-380; l.416-499; l.502-567; l.570-593; l.621-647; Fig.5 p.7 pipeline; Table 2 p.9; Table 4 p.12

### C04_04 — Evaluating LLM-Based Process Explanations under Progressive Behavioral-Input Reduction

- **Decisão:** INCLUDE: full text reports an empirical LLM+PM pipeline in which process models are discovered from event-log prefixes, explained by one LLM and scored by a second LLM; directly informs RQ3 on evaluation strategies and the cost-quality trade-off.
- **Notas/correções:** Full-text review 2026-11-22: PDF analisado e o preprint arXiv:2510.09732v1 (10 Oct 2025) do artigo LNBIP 2026 (DOI 10.1007/978-3-032-16234-2_10, pp.149-160); mantidos Year=2026/Venue=LNBIP do manifesto. Titulo no PDF usa 'under' minusculo. TAXONOMY GAP: 'process explanation / bottleneck explanation' task (closest Reporting/Performance); 'LLM-as-judge/Evaluator' role (closest Interpreter/Annotator).
- **Tarefa PM / papel LLM:** Reporting; Performance; Recommendation · Interpreter; Report Writer
- **Avaliação:** LLM2 scores 1-10 for completeness, bottleneck identification and improvement suggestions, averaged as overall score; five independent generations per k; score curves vs k (small k <5.0; k=100-1,000 ~6.5-7.0; k=10,000 ~7.0; k=100,000 ~7.92; full log ~7.95), variability/error bars; code, prompts and outputs released
- **RQ1:** 'increasingly used to generate textual explanations of process models discovered from event logs' C04_04.txt l.14-15
- **RQ3:** 'LLM2 assigns three scores in [1, 10]' C04_04.txt l.216
- **RQ4:** 'Using an LLM to grade another LLM introduces subjectivity, prompt sensitivity, and potential bias propagation' C04_04.txt l.386-387
- **Localizador:** C04_04.txt l.14-32; l.61-81; l.88-124; l.127-223; l.229-271; l.284-341; l.360-380; l.383-449; l.452-477; Table 1 p.5; Table 2 p.6; Table 3 p.9; Fig.1 p.4; Fig.2 p.8

### C04_05 — Extracting declarative constraints for process modeling from natural language descriptions with large language models

- **Decisão:** INCLUDE: systematic empirical study of fine-tuned LLMs translating natural language into Declare process-model constraints, with benchmarks and declarative conformance use cases.
- **Notas/correções:** Full-text review 2026-11-22: autores por extenso no full text (Gyunam Park; Julian Kofferath; Minsu Cho); cluster traz abreviaturas. DOI 10.1016/j.dss.2026.114627; vol. 203. TAXONOMY RESOLVED: translating NL sentences into machine-checkable Declare/LTL constraints is only partially covered by Annotator/Code Generator; natural-language process descriptions as input artifact not covered by Tax_Artifact. [adopted: Declarative Specification Translation; Formalizer/Planner; NL→Declarative Specification; Normative Rules/Declarative Constraints]
- **Tarefa PM / papel LLM:** Discovery; Conformance · Annotator; Code Generator
- **Avaliação:** Direction-sensitive TemplateAcc, conditional ActAcc and ConstraintScore; 10-fold cross-validation over seven LLMs; Gemma 7B (ft): 0.978 TemplateAcc / 0.782 ActAcc / 0.764 ConstraintScore; external V1: 0.988 vs 0.538 rule-based baseline; V2: 0.956 vs 0.822; fine-tuning vs prompting: 0.994 vs 0.565 (CoT) and 0.459 (few-shot); H100 runtime and throughput reported
- **RQ1:** 'a fine-tuned LLM translates each sentence in the natural language description into a Declare constraint' C04_05.txt l.55-59
- **RQ3:** 'fine-tuned models achieve 97.8% template accuracy compared to 53.8% for existing rule-based approaches' C04_05.txt l.37-38; 'Our fine-tuning approach substantially outperforms prompting techniques (99.4% vs. 56.5% template accuracy)' l.39-40
- **RQ4:** 'LLM-based studies risk inadvertent data leakage (train/test overlap) and protocol biases' C04_05.txt l.600-603; 'Generalization to highly domain-specific phrasing remains challenging where data are scarce' l.597-599; 'testing the approach on real-world datasets from various industries can provide a more comprehensive evaluation' l.651-653
- **Localizador:** C04_05.txt l.27-43; l.55-70; l.111-137; l.189-261; l.313-343; l.383-430; l.459-530; l.591-653; l.664-683; Fig.4 p.3 pipeline; Fig.6 p.6 distribution; Table 1 p.3; Table 2 p.6; Table 3 p.7; Table 4 p.7

### C04_06 — FIDES: A Neuro-Symbolic Conversational Tool for Faithful Production Process Intelligence

- **Decisão:** INCLUDE: full text shows a conversational tool whose PI engines include a PM module (PM4Py discovery, conformance checking, variant analysis, filtering) over XES event logs, with the LLM restricted to intent formalization; supported by a lab-scale case study and a routing/encoding benchmark.
- **Notas/correções:** Full-text review 2026-11-22: autores por extenso no full text (Angelo Casciani; Fabrizio Italia; Livia Lestingi; Matteo Marinacci; Andrea Marrella; Andrea Matta); cluster traz abreviaturas; metadados de ano/venue consistentes (LNBIP vol.587, pp.194-203). TAXONOMY RESOLVED: 'LLM-as-formalizer' role (NL->PDDL goal encoding; closest Query Generator/Code Generator); solver/planner-grounded reliability (closest Code-verified/Auditable); planner-orchestrated neuro-symbolic architecture (closest Tool-augmented/NL-to-Code). [adopted: Formalizer/Planner; NL→Declarative Specification; Symbolic/Compound Orchestration]
- **Tarefa PM / papel LLM:** Querying; Discovery; Conformance; Performance · Interface; Query Generator
- **Avaliação:** Few-shot routing accuracy (R) and encoding accuracy for simulation (SI), verification (V), process mining (PM), structural information (ST) and hybrid (H) tasks over five runs; >=98% routing with gpt-5.1/gemini-2.5-flash; per-model accuracies in Table 1 (e.g., llama-3.2-1b R=0.21 vs gpt-5.1 R=0.98); usability feedback from academics and graduate students
- **RQ1:** 'conversational neuro-symbolic tool designed to enable access to these analysis engines via natural language' C04_06.txt l.17-18
- **RQ3:** 'orchestration layer achieves near-perfect routing accuracy (≥98%)' C04_06.txt l.251
- **RQ4:** 'the human receives an answer but cannot easily verify the intermediate encodings' C04_06.txt l.298-299
- **Localizador:** C04_06.txt l.58-90; l.101-120; l.123-195; l.198-239; l.242-286; l.289-314; l.317-337; Table 1 p.7; Fig.1 p.4; Fig.3 p.6

### C04_07 — M2-PALE: A Framework for Explaining Multi-Agent MCTS--Minimax Hybrids via Process Mining and LLMs

- **Decisão:** INCLUDE: the framework applies process discovery and conformance checking to agent execution logs and feeds the mined Petri nets to GPT-5 for causal/distal explanations - LLM applied to PM artifacts.
- **Notas/correções:** Full-text review 2026-11-22: metadata consistent (arXiv:2604.14687v1, 16 Apr 2026); full text is an indeciso record in the reading sheet but full-text review confirms LLM applied to PM artifacts, so INCLUDE by default. TAXONOMY GAP: 'process mining of AI-agent execution traces for explainable RL (causal/distal explanations)' is not captured by Tax_Task/Tax_Artifact; mapped to Discovery/Reporting and Event Logs/Process Models.
- **Tarefa PM / papel LLM:** Discovery; Conformance; Reporting; Prediction · Interpreter; Report Writer; Hypothesis Generator
- **Avaliação:** Process-model quality via ProM conformance: trace fitness, move-log fitness, move-model fitness, raw fitness cost, calculation time, number of states, approximate memory, trace length; Inductive Miner at 3000 iterations yields fitness 1.0 for both agents; Alpha Miner models often non-fitting (e.g., trace fitness 0.10-0.21); explanation utility not yet quantitatively evaluated
- **RQ1:** 'employs process mining techniques, specifically the Alpha Miner, iDHM, and Inductive Miner algorithms, to extract underlying behavioral workflows from agent execution traces. These process models are then synthesized by LLMs to generate human-readable causal and distal explanations' C04_07.txt l.37-41
- **RQ3:** 'A process model is classified as a fitting model if all three values are perfect (equal to 1)' C04_07.txt l.477-480; 'quantifying win rates over 100 episodes, we aim to measure the effectiveness of our explanations in enhancing human strategic performance' l.683-687
- **RQ4:** 'This study primarily evaluates process models using replay fitness. However, a comprehensive assessment should ideally encompass three additional dimensions: (1) precision... (2) simplicity... (3) generalization' C04_07.txt l.638-644; 'the question of scalability remains' l.676-679
- **Localizador:** C04_07.txt l.24-44; l.92-110; l.265-304; l.306-353; l.388-431; l.460-482; l.546-553; l.636-690; l.919-966; Fig.3 p.7 methodology; Table 2 p.12 global statistics; Fig.4 p.13 fitness plots; Table 3 p.14; Fig.6-7 p.25-26 Petri nets and GPT-5 report p.22

### C04_08 — Knowledge-Driven Hallucination in Large Language Models: An Empirical Study on Process Modeling

- **Decisão:** INCLUDE: full text presents a controlled LLM+PM experiment in which formal process models are generated from event-log abstractions and textual descriptions, and fidelity to evidence is measured; central to RQ4 on reliability and validation of LLM-generated PM artifacts.
- **Notas/correções:** Full-text review 2026-11-22: full text e o preprint arXiv:2509.15336v2 de 20 Apr 2026; nota de rodape informa que a Version of Record sera publicada no 2nd Int. Workshop on Generative AI for Process Mining (GenAI4PM 2025); mantidos Year=2025/arXiv do manifesto. TAXONOMY RESOLVED: 'process-model/formal-specification generator' role (closest Code Generator/Hypothesis Generator); 'knowledge-driven hallucination / evidence adherence' reliability dimension (closest Ungrounded/Artifact-grounded). [adopted: Formalizer/Planner; NL→Declarative Specification]
- **Tarefa PM / papel LLM:** Discovery · Code Generator; Hypothesis Generator
- **Avaliação:** Semantic similarity via PM4Py behavioral-footprint similarity against M+/M-/M*; diagonal adherence scores and gap-to-best (Table 5); hallucination counts: standard prompt 27 (text) and 20 (logs), strict prompt 13 and 10; 30 log-based vs 40 text-based hallucinations overall; gemini-2.5-pro drops from 0.80 (D+) to 0.33 (D-) and 0.11 (D*)
- **RQ1:** 'evaluating LLMs on the task of automated process modeling' C04_08.txt l.31
- **RQ3:** 'quantified using the behavioral-footprint similarity implemented in the PM4Py library' C04_08.txt l.352-353
- **RQ4:** 'The danger of knowledge-driven hallucination lies in its deceptive nature' C04_08.txt l.588
- **Localizador:** C04_08.txt l.24-46; l.64-103; l.110-170; l.173-241; l.319-368; l.371-467; l.498-538; l.541-564; l.566-605; Table 1 p.5; Table 2 p.6; Table 3 p.8; Table 5 p.9; Fig.1 p.6

### C04_09 — Petri Net of Thoughts: A Structure-Enhanced Prompting Approach for Process-Aware Artificial Intelligence

- **Decisão:** INCLUDE: process discovery is used on reasoning event logs and the discovered Petri net orchestrates LLM prompting - an explicit PM/LLM integration, despite being a conceptual paper.
- **Notas/correções:** Full-text review 2026-11-22: autores por extenso no full text (Aleksandar Gavric; Dominik Bork; Henderik Proper); cluster traz abreviaturas. Accepted at EMISA 2025, GI LNI P-362 pp.105-110. TAXONOMY RESOLVED: 'formal-model-guided (Petri-net-of-thoughts) prompting with the LLM reasoning process itself as an event log' is only partially covered by Prompt-only/Abstraction-based. [adopted: Symbolic/Compound Orchestration]
- **Tarefa PM / papel LLM:** Discovery · Agent; Interpreter
- **Avaliação:** No empirical metrics; conceptual comparison with Chain-of-Thought, Tree-of-Thoughts, Graph-of-Thoughts and related prompting paradigms; running example illustrates token-replay prompt orchestration
- **RQ1:** 'PNoT treats the reasoning process as an event log, uses process discovery to derive a Petri net, and then employs this net to guide the LLM during inference' C04_09.txt l.43-45
- **RQ4:** 'enabling traceable, logically consistent, and domain-aware decision-making' C04_09.txt l.39-41; 'extending PNoT for real-world applications where safety and compliance are critical' l.192-193
- **Localizador:** C04_09.txt l.12-19; l.32-69; l.92-97; l.99-161; l.162-183; l.185-195; Fig.1 p.2 conceptual overview; Algorithm 1 p.3 PNoT pseudocode; running example p.4

### C04_10 — Mining Epistemic Actions of Programming Problem Solving with Chat-GPT

- **Decisão:** INCLUDE: full text applies process mining (fuzzy miner in DISCO) to logs of learners' interactions with ChatGPT and analyzes LLM-generated artifacts; the LLM is the studied support tool rather than a component of a PM system, but the work combines LLM use and PM explicitly.
- **Notas/correções:** Full-text review 2026-11-22: autores por extenso no full text (Rwitajit Majumdar; Prajish Prasad; Aamod Sane); cluster traz abreviaturas. Venue completo: Proceedings of the 17th International Conference on Educational Data Mining (EDM 2024), Atlanta, pp.628-633. TAXONOMY GAP: 'LLM as studied artifact / learning-support tool outside the PM pipeline' (closest Code Generator); 'learning-analytics/epistemic-action analysis' task (closest Discovery/Performance).
- **Tarefa PM / papel LLM:** Discovery; Performance · Code Generator
- **Avaliação:** Prominent path frequencies from fuzzy-miner process maps (problem description updated by 50% of CA vs 36% of IA; 31.8% vs 20%; 45.5% of CA updated prompts after solution evaluation); time-on-element (2.2 min CA vs 37.7 s IA before sharing ChatGPT link); endpoint correctness (22/42 correct, ~48% incorrect); qualitative reflection quotes
- **RQ1:** 'epistemic action sequences while working with ChatGPT' C04_10.txt l.283
- **RQ3:** 'updated by 50% of CA-group learners who got their final solution correct in contrast to 36% of IA-group learners' C04_10.txt l.196-198
- **RQ4:** 'nearly 48% of the students didn’t find the correct solution even while aided by ChatGPT' C04_10.txt l.227-229
- **Localizador:** C04_10.txt l.7-33; l.52-62; l.77-120; l.157-184; l.188-229; l.231-275; l.279-336; Fig.1 p.2; Fig.3 p.4; Fig.4 p.4; Table 1 p.2

### C04_11 — Re-Thinking Process Mining in the AI-Based Agents Era

- **Decisão:** INCLUDE: position paper on LLM-based agentic workflows for process mining, with concrete CrewAI implementations over DFG/variant abstractions and event logs.
- **Notas/correções:** Full-text review 2026-11-22: metadados consistentes (arXiv:2408.07720v1, 14 Aug 2024). TAXONOMY RESOLVED: task types inside agentic workflows (prompt optimizers, routers, ensembles, evaluators, output improvers) and 'AI-Based Agents Workflow (AgWf)' are not in Tax_Role/Tax_Architecture; mapped to Agent/Multi-agent/Tool-augmented. [adopted: Symbolic/Compound Orchestration]
- **Tarefa PM / papel LLM:** Querying; Anomaly Detection; Reporting · Agent; Code Generator; Interface
- **Avaliação:** LLM-assigned confidence scores from 1.0 to 10.0 for root-cause insights; chain-of-thought outputs as self-evaluation steps; conceptual ranking of single-task vs decomposed bias-detection workflows; no quantitative empirical evaluation
- **RQ1:** 'two primary approaches have been proposed for implementing PM using LLMs: providing textual insights based on a textual abstraction of the process mining artifact, and generating code executable on the original artifact' C04_11.txt l.33-36
- **RQ3:** 'T2 assigns to each insight a confidence score [9] from 1.0 (minimum) to 10.0 (maximum)' C04_11.txt l.404-406; 'The assessment of LLM-based outputs is challenging, with the LLMs-as-a-Judge paradigm [6] being a popular solution' l.446-450
- **RQ4:** 'errors in the initial routing of the inquiry can result in a significantly lower quality output even if all the other tasks are performed optimally' C04_11.txt l.450-454; 'all the considered solutions need further work to reach high maturity' l.475-476
- **Localizador:** C04_11.txt l.29-46; l.67-96; l.109-125; l.140-195; l.198-245; l.248-302; l.304-344; l.346-427; l.430-495; Fig.2 p.5 AgWf with DFG+variants; Figs.3-5 p.6-7 bias-detection implementations; Fig.6 p.7 router; Fig.7 p.10 root-cause workflow

### C04_12 — Towards Large Language Model Architectures for Knowledge Acquisition and Strategy Synthesis

- **Decisão:** INCLUDE: full text proposes an LLM architecture whose PM component extracts LTL specifications from positive/negative event logs with model-checker verification; included as an early conceptual LLM+PM contribution despite the absence of empirical evaluation.
- **Notas/correções:** Full-text review 2026-11-22: autores por extenso no full text (Paolo Giorgini; Andrea Mazzullo; Marco Robol; Marco Roveri); cluster traz abreviaturas. Venue completo: CEUR Workshop Proceedings vol.3629, OVERLAY 2023 (5th Workshop on AI and Formal Verification, Logic, Automata, and Synthesis), Roma, 7 Nov 2023, pp.61-66. Sem datasets/metricas/benchmarks no full text (aposentado como posicao arquitetural). TAXONOMY RESOLVED: 'formal specification/formula generator' role (LTL/DL; closest Code Generator/Hypothesis Generator); solver/model-checker-verified grounding (closest Code-verified/Auditable); 'temporal-logic declarative specifications' as artifact (closest Process Models). [adopted: Formalizer/Planner; NL→Declarative Specification; Normative Rules/Declarative Constraints]
- **Tarefa PM / papel LLM:** Discovery · Code Generator; Hypothesis Generator
- **RQ1:** 'in a process mining setting, we propose to leverage LLMs to extract linear temporal logic specifications from event logs' C04_12.txt l.12-13
- **RQ3:** 'comparing their performances over suitable benchmarks with other systems from the literature' C04_12.txt l.234-235
- **RQ4:** 'The procedures sketched above are not guaranteed to terminate, as the LLM module might be incapable of finding successful candidates' C04_12.txt l.141-142
- **Localizador:** C04_12.txt l.7-18; l.23-75; l.78-146; l.169; l.174-225; l.228-234; Fig.1 p.3; Fig.2 p.5

### C04_13 — Why are my Pizzas late?

- **Decisão:** INCLUDE: proof-of-concept feeding process-discovery and causal-discovery narratives to ChatGPT to explain process outcomes; LLM applied to PM artifacts despite the short 4-page extended-abstract format.
- **Notas/correções:** Full-text review 2026-11-22: autores por extenso no full text (Dirk Fahland; Fabiana Fournier; Lior Limonad; Inna Skarbovsky; Ava J.E. Swevels); cluster traz abreviaturas. CEUR vol.3569 pp.25-28, PMAI'23 workshop. TAXONOMY RESOLVED: 'causal process discovery view / multi-layered knowledge graph narrative' not covered by Tax_Artifact/Tax_Architecture; mapped to Process Models/DFGs and Abstraction-based. [adopted: Symbolic/Compound Orchestration]
- **Tarefa PM / papel LLM:** Discovery; Querying; Reporting · Interface; Interpreter
- **Avaliação:** Qualitative comparison of ChatGPT answers under process-view vs causal-view narratives; decision-tree binary classifier F1 = 0.9887 (train) and 0.9896 (test); feature importance 0.9982 (number of toppings) vs 0.0017 (dough type)
- **RQ1:** 'augmenting process discovery (PD) with causal process discovery (CD) to generate causal-process-execution narratives. These narratives serve as input for large language models (LLMs) to derive sound and human-interpretable explanations' C04_13.txt l.11-14
- **RQ3:** 'Accuracy scores (F1) for the training and testing sets were 0.9887 and 0.9896, respectively' C04_13.txt l.104-105
- **RQ4:** 'we relied on a one-off, out-of-the-box execution of ChatGPT with no further model tuning' C04_13.txt l.113-115; 'Next steps will extend the experiments to include LLM model tuning, real data sets, and conducting a broad analysis of the different techniques employed' l.116-117
- **Localizador:** C04_13.txt l.9-14; l.31-38; l.66-100; l.101-117; Table 1 p.1 data distributions; Fig.1 p.1 graph schema; Fig.2 p.2 Heuristics Miner model; Fig.3 p.2 causal models; Fig.4 p.3 ChatGPT process vs causal narrative

## Excluídos por indisponibilidade de full text

| ID | Ordem | Título | Motivo |
|---|---:|---|---|
| C04_14 | 5 | Evaluation of an Architecture for an LLM-Based Analytics System for Exploratory Process Mining | Full text unavailable |
| C04_15 | 9 | Transparent AI Feedback via Process-Aware Modeling: An Educational Middleware Approach | Full text unavailable |
| C04_16 | 10 | AI- Powered Workflow Visualization from PDF Documents through LLM- Driven Automation | Full text unavailable |
| C04_17 | 12 | Leveraging LLMs to Discover Causal Dependencies: A Case Study on a University Program | Full text unavailable |
| C04_18 | 13 | LLM-Driven Knowledge Extraction in Temporal and Description Logics | Full text unavailable |

## Evidências para as RQs

### RQ1 — casos de uso documentados

- **C04_01:** 'the detected violations, together with the diagram's natural language and XML representations, are integrated into a retrieval-augmented generation-enabled large language model' C04_01.txt l.23-26
- **C04_02:** 'generating execution-based narratives for ABMs using simulation logs and large language models' C04_02.txt l.69-70
- **C04_03:** 'PM4Py-UCM, an open-source tool that mines Use Case Map (UCM) models from event logs' C04_03.txt l.22-24
- **C04_04:** 'increasingly used to generate textual explanations of process models discovered from event logs' C04_04.txt l.14-15
- **C04_05:** 'a fine-tuned LLM translates each sentence in the natural language description into a Declare constraint' C04_05.txt l.55-59
- **C04_06:** 'conversational neuro-symbolic tool designed to enable access to these analysis engines via natural language' C04_06.txt l.17-18
- **C04_07:** 'employs process mining techniques, specifically the Alpha Miner, iDHM, and Inductive Miner algorithms, to extract underlying behavioral workflows from agent execution traces. These process models are then synthesized by LLMs to generate human-readable causal and distal explanations' C04_07.txt l.37-41
- **C04_08:** 'evaluating LLMs on the task of automated process modeling' C04_08.txt l.31
- **C04_09:** 'PNoT treats the reasoning process as an event log, uses process discovery to derive a Petri net, and then employs this net to guide the LLM during inference' C04_09.txt l.43-45
- **C04_10:** 'epistemic action sequences while working with ChatGPT' C04_10.txt l.283
- **C04_11:** 'two primary approaches have been proposed for implementing PM using LLMs: providing textual insights based on a textual abstraction of the process mining artifact, and generating code executable on the original artifact' C04_11.txt l.33-36
- **C04_12:** 'in a process mining setting, we propose to leverage LLMs to extract linear temporal logic specifications from event logs' C04_12.txt l.12-13
- **C04_13:** 'augmenting process discovery (PD) with causal process discovery (CD) to generate causal-process-execution narratives. These narratives serve as input for large language models (LLMs) to derive sound and human-interpretable explanations' C04_13.txt l.11-14

### RQ2 — taxonomia observada em C04

| Dimensão | Valores observados |
|---|---|
| Task | Anomaly Detection, Conformance, Declarative Specification Translation, Discovery, Performance, Prediction, Querying, Recommendation, Reporting |
| Role | Agent, Annotator, Code Generator, Formalizer/Planner, Hypothesis Generator, Interface, Interpreter, Query Generator, Report Writer |
| Grounding | Artifact-grounded, Auditable, Code-verified, Human-verified, Self-correcting |
| Deployment | Cloud/API, High-stakes, Local/Private, Open-source, Prototype |
| Evaluation | Benchmark, Case Study, Examples, Expert Review, LLM-as-judge, PM Metrics, Text Quality, User Study |
| Architecture | Abstraction-based, Fine-tuning, Human-in-the-loop, Multi-agent, NL→Code, NL→Declarative Specification, Prompt-only, RAG, Symbolic/Compound Orchestration, Tool-augmented |
| Artifact | DFGs, Event Logs, Metadata, Normative Rules/Declarative Constraints, Process Models, Reports, Variants, Visualizations |

**Gaps de vocabulário sinalizados:**

- 'AI coding agent that builds PM tooling' and 'reflexive mining of agent development logs' fit neither Tax_Role nor Tax_Task cleanly (mapped to Agent/Code Generator/Annotator and Discovery).
- 'LLM as studied artifact / learning-support tool outside the PM pipeline' (closest Code Generator)
- TAXONOMY RESOLVED: 'LLM-as-formalizer' role (NL->PDDL goal encoding [adopted: Formalizer/Planner; NL→Declarative Specification; Symbolic/Compound Orchestration]
- TAXONOMY RESOLVED: 'causal process discovery view / multi-layered knowledge graph narrative' not covered by Tax_Artifact/Tax_Architecture [adopted: Symbolic/Compound Orchestration]
- TAXONOMY RESOLVED: 'formal specification/formula generator' role (LTL/DL [adopted: Formalizer/Planner; NL→Declarative Specification; Normative Rules/Declarative Constraints]
- TAXONOMY RESOLVED: 'formal-model-guided (Petri-net-of-thoughts) prompting with the LLM reasoning process itself as an event log' is only partially covered by Prompt-only/Abstraction-based. [adopted: Symbolic/Compound Orchestration]
- 'narrative explanation / ABM communication and verification' as a task (closest Reporting/Conformance)
- 'process explanation / bottleneck explanation' task (closest Reporting/Performance)
- 'process mining of AI-agent execution traces for explainable RL (causal/distal explanations)' is not captured by Tax_Task/Tax_Artifact
- TAXONOMY RESOLVED: 'process-model/formal-specification generator' role (closest Code Generator/Hypothesis Generator) [adopted: Formalizer/Planner; NL→Declarative Specification]
- UML/modeling-artifact representations (NL diagram synopsis + XML) and pedagogical feedback quality metrics (readability, toxicity, contradiction, bias) not covered by Tax_Artifact/Tax_Evaluation.
- TAXONOMY RESOLVED: task types inside agentic workflows (prompt optimizers, routers, ensembles, evaluators, output improvers) and 'AI-Based Agents Workflow (AgWf)' are not in Tax_Role/Tax_Architecture [adopted: Symbolic/Compound Orchestration]
- TAXONOMY RESOLVED: translating NL sentences into machine-checkable Declare/LTL constraints is only partially covered by Annotator/Code Generator [adopted: Declarative Specification Translation; Formalizer/Planner; NL→Declarative Specification; Normative Rules/Declarative Constraints]

### RQ3 — avaliação, métricas e benchmarks

- **C04_01:** 'We inspect the full empirical distributions of the six evaluation metrics' C04_01.txt l.1269-1273; 'all three LLMs received statistically significant positive ratings across all dimensions (p<0.001)' l.1422-1425
- **C04_02:** 'For the Jaccard coefficient, we determined a 53.60% similarity' C04_02.txt l.387-388
- **C04_03:** 'fixes outnumber features 2.3:1, with ≈18% of turns for correcting agent errors' C04_03.txt l.35-36; '90.6% line coverage (7,236 of 7,983 lines over ≈880 pytest cases)' l.447-448
- **C04_04:** 'LLM2 assigns three scores in [1, 10]' C04_04.txt l.216
- **C04_05:** 'fine-tuned models achieve 97.8% template accuracy compared to 53.8% for existing rule-based approaches' C04_05.txt l.37-38; 'Our fine-tuning approach substantially outperforms prompting techniques (99.4% vs. 56.5% template accuracy)' l.39-40
- **C04_06:** 'orchestration layer achieves near-perfect routing accuracy (≥98%)' C04_06.txt l.251
- **C04_07:** 'A process model is classified as a fitting model if all three values are perfect (equal to 1)' C04_07.txt l.477-480; 'quantifying win rates over 100 episodes, we aim to measure the effectiveness of our explanations in enhancing human strategic performance' l.683-687
- **C04_08:** 'quantified using the behavioral-footprint similarity implemented in the PM4Py library' C04_08.txt l.352-353
- **C04_10:** 'updated by 50% of CA-group learners who got their final solution correct in contrast to 36% of IA-group learners' C04_10.txt l.196-198
- **C04_11:** 'T2 assigns to each insight a confidence score [9] from 1.0 (minimum) to 10.0 (maximum)' C04_11.txt l.404-406; 'The assessment of LLM-based outputs is challenging, with the LLMs-as-a-Judge paradigm [6] being a popular solution' l.446-450
- **C04_12:** 'comparing their performances over suitable benchmarks with other systems from the literature' C04_12.txt l.234-235
- **C04_13:** 'Accuracy scores (F1) for the training and testing sets were 0.9887 and 0.9896, respectively' C04_13.txt l.104-105

### RQ4 — desafios em aberto

- **C04_01:** 'These "init-type" false positives, if not filtered, could distort aggregated metrics' C04_01.txt l.1467-1470; 'The study's external validity is also limited' l.1477-1479
- **C04_02:** 'the LLM struggled to retain the information provided and generated from previous prompts' C04_02.txt l.277-278
- **C04_03:** 'trust in PM4Py-UCM came not from the agent but from the scaffolding around it' C04_03.txt l.622-624; 'LLMs produce plausible structure but struggle with exact conformance to a standardized metamodel' l.525-527
- **C04_04:** 'Using an LLM to grade another LLM introduces subjectivity, prompt sensitivity, and potential bias propagation' C04_04.txt l.386-387
- **C04_05:** 'LLM-based studies risk inadvertent data leakage (train/test overlap) and protocol biases' C04_05.txt l.600-603; 'Generalization to highly domain-specific phrasing remains challenging where data are scarce' l.597-599; 'testing the approach on real-world datasets from various industries can provide a more comprehensive evaluation' l.651-653
- **C04_06:** 'the human receives an answer but cannot easily verify the intermediate encodings' C04_06.txt l.298-299
- **C04_07:** 'This study primarily evaluates process models using replay fitness. However, a comprehensive assessment should ideally encompass three additional dimensions: (1) precision... (2) simplicity... (3) generalization' C04_07.txt l.638-644; 'the question of scalability remains' l.676-679
- **C04_08:** 'The danger of knowledge-driven hallucination lies in its deceptive nature' C04_08.txt l.588
- **C04_09:** 'enabling traceable, logically consistent, and domain-aware decision-making' C04_09.txt l.39-41; 'extending PNoT for real-world applications where safety and compliance are critical' l.192-193
- **C04_10:** 'nearly 48% of the students didn’t find the correct solution even while aided by ChatGPT' C04_10.txt l.227-229
- **C04_11:** 'errors in the initial routing of the inquiry can result in a significantly lower quality output even if all the other tasks are performed optimally' C04_11.txt l.450-454; 'all the considered solutions need further work to reach high maturity' l.475-476
- **C04_12:** 'The procedures sketched above are not guaranteed to terminate, as the LLM module might be incapable of finding successful candidates' C04_12.txt l.141-142
- **C04_13:** 'we relied on a one-off, out-of-the-box execution of ChatGPT with no further model tuning' C04_13.txt l.113-115; 'Next steps will extend the experiments to include LLM model tuning, real data sets, and conducting a broad analysis of the different techniques employed' l.116-117

## Manifesto de figuras (C04)

- Diretório: `figures/C04_<ID>/` com PNGs extraídos por `pdfimages -png`.
- Status padrão: `caption-only`; nenhuma figura foi interpretada por visão.

| ID | Figuras/Tabelas | Status |
|---|---|:--:|
| C04_01 | Fig.1 p.4 UML Miner architecture; Fig.2 p.6 component diagram; Fig.3 p.7 XES log schema; Fig.4 p.9 process discovery; Fig.5 p.10 conformance checking; Fig.6 p.12 LLM feedback example (Qwen-2.5); Fig.7 p.13 quantitative metric box-plots; Fig.8 p.14 student ratings; Table 7 p.12 questionnaire mapping; Table 8 p.14 scores by LLM; Table 9 p.15 Wilcoxon tests | caption-only |
| C04_02 | Fig.1 p.3 methodology pipeline; Fig.2 p.4 example simulation log; Fig.3 p.5 PM (A) and BPD (B); Fig.4 p.8 Luneray PM/BPD/implementation code; Fig.5 p.9 generated narrative; Fig.6 p.10 distribution of people agents executing methods over time; Table 1 p.7 textual-summary combinations | caption-only |
| C04_03 | Fig.1 p.4 web interface with performance heat-maps; Fig.2 p.5 analytics dashboard; Fig.3 p.5 scenario execution/sequence diagram; Fig.4 p.6 model-family comparison; Fig.5 p.7 reflexive-mining pipeline; Fig.6 p.9 development timeline; Fig.7 p.10 weekly interaction mix; Fig.8 p.11 test-suite growth; Fig.9 p.12 maintainability/complexity; Table 1 p.8 interaction taxonomy; Table 2 p.9 intent distribution; Table 4 p.12 independent quality metrics | caption-only |
| C04_04 | Fig.1 p.4 research pipeline (sublogs -> discovery -> LLM1 -> LLM2); Fig.2 p.8 average LLM-assigned explanation scores per number of input events k; Table 1 p.5 traces/events per experiment; Table 2 p.6 scoring rubric; Table 3 p.9 per-experiment scores | caption-only |
| C04_05 | Fig.1 p.1 method and use case; Fig.2 p.3 graphical Declare model; Fig.3 p.3 LLM architecture; Fig.4 p.3 extraction pipeline; Fig.5 p.4 LoRA adaptation; Fig.6 p.6 template distribution; Table 1 p.3 Declare templates; Table 2 p.6 cross-validation; Table 3 p.7 state-of-the-art comparison; Table 4 p.7 prompting baselines | caption-only |
| C04_06 | Fig.1 p.4 high-level software architecture of FIDES; Fig.2 p.5 LEGO factory annotated with simulation parameters extracted from the event log; Fig.3 p.6 demonstration of the FIDES user interface; Table 1 p.7 few-shot routing/encoding accuracy over five runs | caption-only |
| C04_07 | Fig.1 p.5 four PM quality dimensions; Fig.3 p.7 four-stage methodology; Listing 1.1 p.9 prompt template; Table 1 p.11 red/white event logs; Table 2 p.12 global statistics; Fig.4 p.13 fitness plots; Table 3 p.14 model comparison; GPT-5 Strategic Interpretation Report p.22; Fig.6 p.25 red Petri net; Fig.7 p.26 white Petri net; Fig.5 p.24 pruning | caption-only |
| C04_08 | Fig.1 p.6 ground-truth process models for sales order ((a) original M+, (b) shuffled M*, (c) reversed M-, (d) label mapping); Table 1 p.5 process characteristics; Table 2 p.6 evaluated LLMs; Table 3 p.8 text-based similarity; Table 4 p.8 log-based similarity; Table 5 p.9 gap to best diagonal; Listings 1-2 p.5-6 reversed description and log abstraction | caption-only |
| C04_09 | Fig.1 p.2 conceptual overview of Petri-net-orchestrated prompting vs other structure-enhanced prompting; Algorithm 1 p.3 token-replay prompt orchestration; running example Petri net p.4 (project proposal evaluation) | caption-only |
| C04_10 | Fig.1 p.2 self-regulation framework for programming problem solving using generative AI; Fig.2 p.3 LAreflecT viewer interface with problem statement and prompt element; Fig.3 p.4 interaction patterns by case frequency (CA left, IA right); Fig.4 p.4 interaction patterns by time performance; Table 1 p.2 educational-intervention features and instantiation | caption-only |
| C04_11 | Fig.1 p.2 example AgWf; Fig.2 p.5 DFG/variants ensemble workflow; Fig.3 p.6 single-task bias detection; Fig.4 p.6 multi-task/multi-tool; Fig.5 p.6 multi-task/single-tool; Fig.6 p.7 router (textual insight vs code); Fig.7 p.10 root-cause analysis with grading and chain-of-thought | caption-only |
| C04_12 | Fig.1 p.3 architecture of LLM-driven DL concept learning (left) and LTL formula learning (right) with entailment/model checking and counterexample feedback; Fig.2 p.5 architecture of LLM-driven LTL strategy synthesis with model checking and negative-trace feedback | caption-only |
| C04_13 | Fig.1 p.1 multi-layered knowledge-graph schema; Table 1 p.1 pizza-line data distributions; Fig.2 p.2 Heuristics Miner model; Fig.3 p.2 causal models (all vs late cases); Fig.4 p.3 ChatGPT answers for process-view and causal-view narratives | caption-only |
