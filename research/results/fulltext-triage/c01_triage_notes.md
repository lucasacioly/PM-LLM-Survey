# Triagem de full text — C01

**Rótulo:** 28 papers: conversational, user, users, prompt, management, performance

**Status:** Concluído em 2026-11-22

**Base:** 131 registros da etapa 16; C01 possui 28 artigos neste recorte. 22 com PDF disponível foram lidos por completo; 6 sem PDF foram excluídos (5 por decisão prévia e `C01_15` após falha de recuperação).

## Critérios

- Full text disponível: leitura integral do `.txt` gerado por `pdftotext -layout`; decisão registrada em `Decision_Rationale`.
- Sem PDF: `EXCLUDE` com `Exclusion_Reason = Full text unavailable`; IDs sequenciais alocados após os artigos com PDF.
- Codificação RQ2: valores restritos ao vocabulário de `new.txt`; artigos fora do escopo são `EXCLUDE` com justificativa.
- Evidência visual: legendas e manifesto; PNGs extraídos com `pdfimages`, sem interpretação por visão.

## Ordem de leitura e decisões

| ID | Ordem | Decisão | Título |
|---|---:|:--:|---|
| C01_01 | 1 | INCLUDE | Leveraging large language models for agentic process analytics assistants: Assessing accuracy in process mining tasks |
| C01_02 | 4 | INCLUDE | A Proposal For Handling Query Ambiguity For Process Mining Tasks |
| C01_03 | 5 | INCLUDE | An LLM-Based Q&A Natural Language Interface to Process Mining |
| C01_04 | 6 | INCLUDE | Are Large Language Models Fluent in Declarative Process Mining? |
| C01_05 | 7 | INCLUDE | Bridging Domain Knowledge and Process Discovery Using Large Language Models |
| C01_06 | 8 | INCLUDE | ClustXRAI: Interactive Cluster Exploration and Explanation for Process Mining with Generative AI |
| C01_07 | 9 | INCLUDE | Conversationally Actionable Process Model Creation |
| C01_08 | 10 | INCLUDE | Development and Evaluation of an Interactive Web Interface for BPMN Elements Identification from Natural Language Text |
| C01_09 | 11 | INCLUDE | Locally Hosted Conversational Process Mining for Production Data via Graph-based Retrieval-Augmented Generation (GraphRAG) |
| C01_10 | 12 | INCLUDE | PM-LLM-Benchmark: Evaluating Large Language Models on Process Mining Tasks |
| C01_11 | 13 | INCLUDE | Process Copilots: Scaling Process Mining Through Conversational Interfaces |
| C01_12 | 15 | INCLUDE | Tell Me What to Do: Automatically Generating Process Improvement Suggestions |
| C01_13 | 16 | INCLUDE | Abstractions, Scenarios, and Prompt Definitions for Process Mining with LLMs: A Case Study |
| C01_14 | 17 | INCLUDE | Conversational Systems for AI-Augmented Business Process Management |
| C01_15 | 20 | EXCLUDE | Leveraging LLMs for Context-Aware Process Mining and Analysis on Multi-Source Data |
| C01_16 | 21 | INCLUDE | LLM-Assisted Optimization of Waiting Time in Business Processes: A Prompting Method |
| C01_17 | 22 | INCLUDE | ProcessTBench: An LLM Plan Generation Dataset for Process Mining |
| C01_18 | 23 | INCLUDE | Redesigning Business Processes to Reduce Waiting Times Using Large Language Models |
| C01_19 | 24 | INCLUDE | Revolutionizing Process Mining: A Novel Architecture for ChatGPT Integration and Enhanced User Experience through Optimized Prompt Engineering |
| C01_20 | 25 | INCLUDE | Stakeholder-specific Jargon-based Representation of Multimodal Data within Business Process |
| C01_21 | 26 | INCLUDE | The Role of ChatGPT in Elevating Customer Experience and Efficiency in Automotive After-Sales Business Processes |
| C01_22 | 27 | INCLUDE | Chit-Chat or Deep Talk: Prompt Engineering for Process Mining |
| C01_23 | 28 | INCLUDE | A Case for Business Process-Specific Foundation Models |
| C01_24 | 2 | EXCLUDE | Applying Text-to-SQL in Process Mining: Leveraging Natural Language for Data Insights |
| C01_25 | 3 | EXCLUDE | Bridging the Interpretability Gap in Process Mining: A Comprehensive Approach Combining Explainable Clustering and Generative AI |
| C01_26 | 14 | EXCLUDE | Revealing the Unspoken: Using LLMs to Mobilize and Enrich Tacit Knowledge in Event Logs of Knowledge-Intensive Processes |
| C01_27 | 18 | EXCLUDE | Enhancing Process Mining through LLMs: A User-Centric Approach |
| C01_28 | 19 | EXCLUDE | From Data to Actionable Insights: Utilizing AI and Process Mining in Manufacturing Processes |

## Decisões por artigo

### C01_01 — Leveraging large language models for agentic process analytics assistants: Assessing accuracy in process mining tasks

- **Decisão:** Full text presents an original LLM-based PM visual-analytics framework and a systematic accuracy evaluation of PM tasks; directly in scope.
- **Notas/correções:** Full-text review 2026-11-22: Authors corrected from cluster order to Diogo Reis; João Caldeira; Marta Jesus (full text l.15). Volume 332 (2027), DOI 10.1016/j.eswa.2026.133347, available online 19 June 2026 / ©2026 (l.1, l.72-75); Year 2027 retained from volume/manifest and online-first 2026 noted. TAXONOMY GAP: What-if/simulation analysis in Tax_Task. TAXONOMY GAP: Visualisation/Execution Error Rate (VER) in Tax_Evaluation.
- **Tarefa PM / papel LLM:** Extended process-analytics question taxonomy covering case, activity, resource, temporal, discovery/variant, and what-if/predictive questions; NL-to-Python code generation for process visual analytics; querying, performance analysis, prediction, and visual reporting over event logs. · Code generator and tool-using analytical interface for an agentic process-analytics assistant; Gemini-2.5-Flash used as LLM judge.
- **Avaliação:** 22 questions; commercial and open-source LLMs; LLM-as-Judge score on a bounded 1-10 scale; Visualisation Error Rate (VER); Kruskal-Wallis H-test; Dunn post-hoc test with Holm-Bonferroni correction; bootstrap 95% confidence intervals; GPT-4.1 best with 8.18 ± 2.3 and 25% VER, six-shot 8.59 ± 2.07 and 17% VER.
- **RQ1:** 'extended process analytics question taxonomy, including case, activity, resource, temporal, discovery and variant, and what-if and predictive dimensions'; C01_01.txt l.26-29
- **RQ3:** 'LLM-as-Judge score of μ = 8.18, σ = 2.3 and a Visualisation Error Rate of 25%'; C01_01.txt l.37-38
- **RQ4:** 'substantial challenges with domain-specific tools like PM4Py'; C01_01.txt l.39-42
- **Localizador:** C01_01.txt l.1,13-15,26-42,73-75,96-115,401,484,491-526,625,706-760,791,872-890,963-1022,1037-1057,1101-1180,1204-1290; Table 2 p.6; Table 7 p.13; Table 10 p.16

### C01_02 — A Proposal For Handling Query Ambiguity For Process Mining Tasks

- **Decisão:** Full paper proposing and empirically evaluating LLM-based conversational PM query handling, with contributed benchmark datasets and an uncertainty metric; clearly within LLM+PM scope.
- **Notas/correções:** Full-text review 2026-11-22: Venue refined to CEUR Workshop Proceedings vol. 4142 (7th OVERLAY workshop, Bologna, published 2025-12-22); authors confirmed as Das Neves, Zerva, Gianola. Only the CoT approach is evaluated; RAG and RAG+CoT are research proposals. TAXONOMY RESOLVED: semantic entropy / uncertainty quantification as evaluation dimension (Tax_Evaluation) [adopted: Uncertainty/Confidence]; TAXONOMY GAP: chain-of-thought query disambiguation and ambiguity resolution as task/role (Tax_Task/Tax_Role)
- **Tarefa PM / papel LLM:** Querying; Discovery; Conformance · Interface; Query Generator; Annotator
- **Avaliação:** Average semantic entropy (clustering via DeBERTa-large-MNLI bidirectional entailment): Query-PM-LLM 0.996114, AmbQuery-PM-LLM 1.128019, AmbQuery-PM-LLM+CoT 0.413015; number of questions per dataset
- **RQ1:** 'conversational agents that can solve specific process mining tasks have already been developed' (C01_02.txt l.69-71)
- **RQ3:** 'The use of CoT drastically reduced the entropy on AmbQuery-PM-LLM' (C01_02.txt l.271-273); 'AmbQuery-PM-LLM + CoT 0.413015' (C01_02.txt l.278-283, Table 1)
- **RQ4:** 'the inherent ambiguity of natural language can result not only in misinterpretation of user intents, but also in hallucinations or biased responses' (C01_02.txt l.72-74)
- **Localizador:** C01_02.txt l.67-95; l.139-153; l.169-193; l.195-240; l.243-283; l.288-296; Table 1 p.5; Fig.1 p.4

### C01_03 — An LLM-Based Q&A Natural Language Interface to Process Mining

- **Decisão:** Full paper designs and evaluates an LLM semantic parser that converts natural-language PM questions into logical representations executed by PM4Py, with a 794-question benchmark and explicit baselines.
- **Notas/correções:** Full-text review 2026-11-22: venue confirmed as LNBIP 533, ICPM 2024 Workshops, pp. 5-17, published 2025. TAXONOMY RESOLVED: QDMR-like abstract logical representation translated to PM tool API calls is not captured by NL->SQL/NL->Code (Tax_Architecture); PM question taxonomy as prompt structure is a distinct grounding mechanism (Tax_Grounding) [adopted: NL→Declarative Specification; Ontology/Schema-grounded]
- **Tarefa PM / papel LLM:** Natural-language Q&A/querying over event logs and process mining tool analyses, including conformance, rework and performance questions · Interface; Query Generator (semantic parsing into a QDMR-like logical representation mapped to PM4Py API calls)
- **Avaliação:** Pass/partial pass/fail rates: rule-based 302/125/193 (48.71%/20.16%/31.13%), GPT-based 376/108/136 (60.65%/17.42%/21.94%), hybrid 350/153/117 (56.45%/24.68%/18.87%), ground truth 524/96/0 (84.52%/15.48%/0%); qualitative cost, response-time and predictability analysis; taxonomic coverage of example set
- **RQ1:** 'we explore the integration of LLMs (GPT-4 in particular) into our previously proposed framework' (C01_03.txt l.70-73)
- **RQ3:** 'The GPT-based parser is able to answer more questions with a fully accurate response when compared to rule-based and hybrid approaches' (C01_03.txt l.466-468); '376 (60.65%)' (C01_03.txt l.456-462, Table 2)
- **RQ4:** 'the GPT-based parser lacks predictability (even with the use of the seed parameter)' (C01_03.txt l.474-478)
- **Localizador:** C01_03.txt l.54-89; l.178-204; l.227-243; l.366-422; l.425-490; l.493-516; Table 1 p.12; Table 2 p.14; Fig.1 p.9; Fig.2 p.13

### C01_04 — Are Large Language Models Fluent in Declarative Process Mining?

- **Decisão:** Full text provides an empirical LLM study on declarative process mining with a formal evaluation framework; directly in scope.
- **Notas/correções:** Full-text review 2026-11-22: venue can be refined to Proceedings of the Thirty-Fourth International Joint Conference on Artificial Intelligence (IJCAI-25), p.4500 (l.1, l.64). Cluster authors are abbreviated; full text lists Valeria Fionda; Antonio Ielo; Francesco Ricca (l.8). TAXONOMY GAP: formal symbolic verification/grounding in Tax_Grounding. TAXONOMY RESOLVED: declarative specification translation/comprehension in Tax_Task. [adopted: Declarative Specification Translation]
- **Tarefa PM / papel LLM:** Bidirectional translation between natural-language process descriptions and formal Declare specifications; declarative process specification comprehension and generation; semantic equivalence checking relevant to conformance-oriented process mining. · Interpreter and formal-specification generator translating NL to Declare and Declare to NL.
- **Avaliação:** Constraint-based Jaccard similarity, soundness, completeness, semantic equivalence, and trace-based similarity using bounded counterexamples up to length 10; LTLf satisfiability solving via aaltaf and ASP model counting; GPT4o strongest on constraint similarity, with soundness/completeness still challenging.
- **RQ1:** 'bidirectional translation task, to assess LLMs performance quantitatively'; C01_04.txt l.24-28
- **RQ3:** 'counterexamples of length up to 10'; C01_04.txt l.295-297
- **RQ4:** 'challenges persist when considering the soundness and completeness'; C01_04.txt l.961-965
- **Localizador:** C01_04.txt l.1,6-11,24-35,69,77-87,116-140,207-297,303-338,673,860-974; Table 1 p.3; Figure 4 p.8; Figure 6 p.11

### C01_05 — Bridging Domain Knowledge and Process Discovery Using Large Language Models

- **Decisão:** Full-text case study showing LLM-encoded domain knowledge concretely steering process discovery through validated declarative constraints, with real event log and expert feedback.
- **Notas/correções:** Full-text review 2026-11-22: full text is arXiv:2408.17316v1 (30 Aug 2024) of the LNBIP 2025 paper (vol. 534, pp. 44-56); 2025 metadata year refers to the published version. Implementation available at github.com/aliNorouzifar/IMr-LLM.git. TAXONOMY RESOLVED: natural-language-to-declarative-rule/constraint generation role (Tax_Role); syntax- and label-validation of generated constraints as grounding (Tax_Grounding) [adopted: Formalizer/Planner; Rule/SOP-grounded; NL→Declarative Specification]
- **Tarefa PM / papel LLM:** Discovery · Interface; Annotator; Code Generator
- **Avaliação:** Qualitative comparison of discovered models against a manually built normative model; declarative rule validation (syntax/type checks and activity-label consistency against event log); no numeric fitness/precision reported
- **RQ1:** 'LLMs play a crucial role by translating textual inputs into declarative rules, which IMr then integrates' (C01_05.txt l.104-108)
- **RQ3:** 'These rules are validated using a predefined program to ensure that the activity labels are consistent with the event log and that the declarative constraints are free of syntax errors' (C01_05.txt l.535-537)
- **RQ4:** 'LLMs tend to provide answers that appear confident and definitive, often without indicating any uncertainty' (C01_05.txt l.319-321); 'there is still room for improvement in precision and completeness' (C01_05.txt l.593-595)
- **Localizador:** C01_05.txt l.24-40; l.92-111; l.150-177; l.269-285; l.287-343; l.345-355; l.457-464; l.520-582; l.584-599; Fig.1 p.2; Fig.3 p.6; Table 1 p.4

### C01_06 — ClustXRAI: Interactive Cluster Exploration and Explanation for Process Mining with Generative AI

- **Decisão:** Demonstrator with an implemented RAG/LLM chatbot that verbalizes process-minning XAI explanations and lets analysts explore discovered clusters; INCLUDE despite demo format and lack of quantitative evaluation.
- **Notas/correções:** Full-text review 2026-11-22: full text is a 2025 CEUR demonstrator/late-breaking paper; authors confirmed from title page;chat responses generated with ChatGPT 4o-mini. TAXONOMY GAP: verbalizing XAI rules and comparing process clusters as a dedicated LLM role/task (Tax_Role/Tax_Task)
- **Tarefa PM / papel LLM:** Interactive exploration, interpretation and comparison of process-discovery clusters and subprocesses; explanation of PM metrics and cluster differences · Interface; Interpreter; Report Writer (verbalizes XAI rules, compares clusters, explains metrics and suggests cluster names)
- **Avaliação:** Qualitative demonstrator walkthrough with screenshots: cluster overview, important clusters, cluster explanation and direct cluster comparison; no quantitative accuracy, user-study or LLM benchmark reported; user studies listed as future work
- **RQ1:** 'This paper presents the demonstrator ClustXRAI that implements the XAI method for explainable clustering in process mining' (C01_06.txt l.74-80)
- **RQ3:** 'To reduce hallucinations and ensure concise, reliable responses, we apply chain-of-thought prompting' (C01_06.txt l.153-157)
- **RQ4:** 'as an unsupervised learning method, clustering lacks inherent interpretability' (C01_06.txt l.40-44)
- **Localizador:** C01_06.txt l.13-24; l.32-85; l.88-101; l.128-181; l.183-242; l.245-318; Fig.1-7

### C01_07 — Conversationally Actionable Process Model Creation

- **Decisão:** Full text evaluates LLM-based conversational process model creation and redesign, a core LLM-for-PM use case; directly in scope.
- **Notas/correções:** Full-text review 2026-11-22: manuscript is an author version with 'Authors Suppressed Due to Excessive Length' (l.54); final authenticated version at https://link.springer.com/chapter/10.1007/978-3-031-81375-7_3 (l.2-3). TAXONOMY GAP: conversational model creation/redesign based on change patterns in Tax_Task. TAXONOMY GAP: syntactic versus semantic process-model change correctness in Tax_Evaluation.
- **Tarefa PM / papel LLM:** Conversational process model creation and iterative redesign using change patterns; prompt design for process model refinement; assessment of syntactic and semantic correctness and user satisfaction. · Conversational interface and process-model interpreter/generator supporting domain experts in model creation and redesign.
- **Avaliação:** Syntactic and semantic correctness of prompt-induced redesigns; user-study ratings of satisfaction, model completeness, correctness, layout, and representation quality; reported 90% correctness, 70% completeness, 70% structural correctness, and 1/10 hallucination.
- **RQ1:** 'chatbots to empower domain experts in the creation and redesign of process models'; C01_07.txt l.26-29
- **RQ3:** 'effectiveness is assessed based on the syntactic and semantic correctness of the resulting process models'; C01_07.txt l.86-89
- **RQ4:** 'subjective evaluation of correctness, further threaten the validity'; C01_07.txt l.545-551
- **Localizador:** C01_07.txt l.2-3,6-10,20-39,54,70-92,134-217,282-312,392-461,476-536,545-610,654-695,752-785; Table 1 p.8; Table 2 p.9; Fig.9 p.11

### C01_08 — Development and Evaluation of an Interactive Web Interface for BPMN Elements Identification from Natural Language Text

- **Decisão:** Kept by default INCLUDE: the full text reports a user study in which ChatGPT is applied to BPMN element identification from process descriptions and documents trust/precision findings relevant to RQ3/RQ4, although the authors' own tool is non-LLM.
- **Notas/correções:** Full-text review 2026-11-22: paper is the CENTERIS/ProjMAN/HCist 2024 conference version published in Procedia Computer Science 256 (2025), pp. 431-438; author list uses Lucineia Heloisa Thoma in the full text (l.16), correcting the truncated 'Thom' form; abstract refers to ten users but the study reports 9 attendees. LLM (ChatGPT) is a comparison condition rather than the proposed system; the proposed tagger is traditional NLP. TAXONOMY GAP: LLM as experimental baseline/comparator rather than the analyzed system (Tax_Role/Tax_Evaluation)
- **Tarefa PM / papel LLM:** Discovery · Interface
- **Avaliação:** Task completion time; answer correctness/error counts; 1-5 Likert satisfaction and usability ratings; 9 student participants (6 postgraduate, 4 undergraduate originally recruited) in a laboratory usability study
- **RQ1:** 'we included ChatGPT in our research as a potential alternative to traditional NLP approaches' (C01_08.txt l.348-350)
- **RQ3:** 'they still lack precision when dealing with complex process description structures, like multiple branches orchestrated by gateways with different functionalities' (C01_08.txt l.360-362)
- **RQ4:** 'they probably do not trust the responses given by ChatGPT and do not want to argue with it about them' (C01_08.txt l.363-365)
- **Localizador:** C01_08.txt l.97-110; l.233-257; l.259-310; l.312-342; l.344-375; Fig.1 p.435; Fig.2 p.437

### C01_09 — Locally Hosted Conversational Process Mining for Production Data via Graph-based Retrieval-Augmented Generation (GraphRAG)

- **Decisão:** Full architecture and evaluation of a local GraphRAG conversational PM chatbot over production event logs, with PM4Py-derived DFG/activity/variant facts and explicit ground-truth assessment.
- **Notas/correções:** Full-text review 2026-11-22: venue refined to Journal of Mechanical Engineering SI 14 (2025), pp. 39-59; DOI 10.24191/jmeche.v14i1.5757; code at github.com/amosshunfann97/PMChat. TAXONOMY GAP: GraphRAG over a process graph with hybrid retrieval and cross-encoder reranking of PM-artifact chunks (Tax_Architecture)
- **Tarefa PM / papel LLM:** Conversational querying of production event logs; activity-, process- and variant-level questions including bottlenecks, rework, self-loops, transitions and variants · Interface; Report Writer (Qwen3-4B generates natural-language answers from retrieved PM facts)
- **Avaliação:** Three-tier qualitative ratings (Satisfactory, Partially Satisfactory, Unsatisfactory) against ground truth for 15 queries across two parts; per-query generation time in seconds (roughly 2-16 s); ratings and full retrieval data in public GitHub repository; no aggregate accuracy percentage in main text
- **RQ1:** 'a conversational process mining chatbot that uses GraphRAG, specifically designed for production processes' (C01_09.txt l.85-87)
- **RQ3:** 'Satisfactory ratings for the majority of questions' (C01_09.txt l.879-888); 'queries requiring comprehensive lists of entities ... sometimes resulted in Partially Satisfactory responses' (C01_09.txt l.923-928)
- **RQ4:** 'the restricted context window of LLMs, which can hinder their effectiveness when analysing larger event logs' (C01_09.txt l.132-134); 'data privacy is a critical concern, especially when using closed-source LLMs' (C01_09.txt l.134-138)
- **Localizador:** C01_09.txt l.26-45; l.67-90; l.196-291; l.293-412; l.414-448; l.450-488; l.879-946; l.952-962; Tables 1-10 pp.45-54; Fig.1 p.42; Fig.2 p.43

### C01_10 — PM-LLM-Benchmark: Evaluating Large Language Models on Process Mining Tasks

- **Decisão:** Full text defines and applies a comprehensive PM-specific LLM benchmark with detailed evaluation methodology; directly in scope.
- **Notas/correções:** Full-text review 2026-11-22: full text gives © The Author(s) 2025, A. Delgado and T. Slaats (Eds.), ICPM 2024 Workshops, LNBIP 533, pp. 610-623, 2025 (l.48-50); venue refined from generic LNBIP. TAXONOMY RESOLVED: fairness/discrimination assessment in Tax_Task. [adopted: Fairness/Bias Assessment] TAXONOMY GAP: ground-truth-free LLM judging with egocentric and verbosity bias in Tax_Evaluation.
- **Tarefa PM / papel LLM:** Comprehensive benchmark of PM tasks including process-mining-specific and process-specific domain knowledge, querying, discovery, conformance, anomaly/root-cause analysis, prediction, fairness assessment, and reporting. · Interpreter of PM artifacts and questions; hypothesis generator; code generator in the code-generation implementation paradigm.
- **Avaliação:** LLM-as-Judge scores 1-10 using gpt-4o-20240513; 5 answering LLMs by 5 evaluating LLMs cross-validation; model-category and prompt-category averages; quantization comparisons; bias checks for egocentric preference and verbosity; Claude-3.5-sonnet 8.4, gpt-4o 8.3, Qwen2-72B 7.6; tiny models inadequate.
- **RQ1:** 'first comprehensive benchmark for PM'; C01_10.txt l.19-21
- **RQ3:** 'gpt-4o-20240513 as a judge'; C01_10.txt l.338-340
- **RQ4:** 'further research is needed to overcome the evaluation biases'; C01_10.txt l.27-30
- **Localizador:** C01_10.txt l.1-6,16-30,37-88,131-177,184-291,307-352,396-529,536-578; Table 1 p.4; Table 2 p.6; Table 3 p.7; Table 4 p.7; Table 5 p.8

### C01_11 — Process Copilots: Scaling Process Mining Through Conversational Interfaces

- **Decisão:** Describes a deployed enterprise LLM conversational interface over process event data and business annotations with concrete grounding and inspection mechanisms; INCLUDE despite demo-paper format.
- **Notas/correções:** Full-text review 2026-11-22: demo paper from the BPM 2025 Demonstrations & Resources Forum (CEUR WS), authors confirmed as Ullrich, Lata, Seeliger (Celonis). No controlled evaluation is reported. TAXONOMY RESOLVED: grounding via task-specific semantic Knowledge Model plus tool/scope configuration (Tax_Grounding/Tax_Architecture) [adopted: Ontology/Schema-grounded]
- **Tarefa PM / papel LLM:** Querying; Reporting; Recommendation · Interface; Report Writer
- **Avaliação:** Demo/maturity report: general availability since 2025, deployment in seven process domains, tested with hundreds of users across roles; user helpful/not-helpful ratings, regeneration, monitoring of interactions; no quantitative accuracy or benchmark results
- **RQ1:** 'We introduce Celonis Process Copilots, an LLM-powered conversational interface readily integrated into the Celonis platform' (C01_11.txt l.12-13)
- **RQ3:** 'It has been tested with hundreds of users, encompassing a wide range of roles' (C01_11.txt l.148-150)
- **RQ4:** 'enterprise environments demand much greater accuracy' and 'Narrowing a Copilot's scope to a focused task better grounds the AI and reduces the risk of costly errors' (C01_11.txt l.85-88)
- **Localizador:** C01_11.txt l.64-82; l.84-110; l.115-141; l.144-162; l.174-181; Fig.1 p.4; Fig.2 p.5

### C01_12 — Tell Me What to Do: Automatically Generating Process Improvement Suggestions

- **Decisão:** INCLUDE as a PM-adjacent LLM method: it does not analyze event logs directly, but addresses the documented gap from process-mining insights to actionable improvement suggestions using LLM/RAG-generated, source-traceable recommendations.
- **Notas/correções:** Full-text review 2026-11-22: venue refined to 58th HICSS 2025, pp. 5643-5652, DOI 10.24251/hicss.2025.676; implementation at github.com/AlexBPI/SuggestionGen. The method uses customer-feedback text rather than event logs, with PM positioned as motivation/complement. TAXONOMY GAP: social-media posts, customer feedback and external scientific/web knowledge bases as PM-adjacent artifacts (Tax_Artifact); outside-in weakness-to-suggestion generation as a task/role (Tax_Task/Tax_Role)
- **Tarefa PM / papel LLM:** Outside-in identification of process weaknesses and automatic generation of actionable process improvement suggestions that complement PM-derived insights · Interface; Interpreter; Query Generator; Hypothesis Generator; Report Writer
- **Avaliação:** 1-5 usefulness ratings: generated suggestions mean 4.12 vs human-generated mean 3.81; median and interquartile range shown in Figure 5; five illustrative suggestion examples in Table 1
- **RQ1:** 'we propose a natural language-driven technique leveraging Large Language Models (LLMs) and social media posts' (C01_12.txt l.29-33)
- **RQ3:** 'With an average rating of 4.12 for the generated suggestions, our technique achieved a higher rating than the human annotators, whose suggestions achieved an average of 3.81' (C01_12.txt l.352-356)
- **RQ4:** 'our technique cannot guarantee that a generated improvement suggestion is relevant and addresses the root cause' (C01_12.txt l.513-519)
- **Localizador:** C01_12.txt l.16-49; l.53-119; l.124-171; l.172-283; l.284-344; l.347-387; l.439-451; l.481-528; Fig.1 p.5645; Fig.2 p.5646; Fig.3 p.5647; Fig.4 p.5649; Fig.5 p.5650; Table 1 p.5650

### C01_13 — Abstractions, Scenarios, and Prompt Definitions for Process Mining with LLMs: A Case Study

- **Decisão:** Full text applies LLMs to PM abstractions and evaluates multiple PM question types with a concrete SQL verification loop; directly in scope.
- **Notas/correções:** Full-text review 2026-11-22: provided full text is arXiv:2307.02194v2 [cs.DB] 14 Jul 2023 (l.10), while manifest/DOI refer to the published LNBIP version with Year 2024; Year 2024 retained. TAXONOMY GAP: question-specific acceptance-criteria design in Tax_Evaluation. TAXONOMY RESOLVED: privacy-preserving/private LLM consideration is only partly covered by Local/Private in Tax_Deployment. [adopted: Privacy/Data-sovereign]
- **Tarefa PM / papel LLM:** Process querying over textual abstractions of event logs and process models; descriptive and conformance/anomaly questions; root-cause and process-improvement questions; hypothesis formulation and SQL verification against the full event log. · Interface for natural-language PM questions; interpreter of process abstractions; query generator for DuckDB SQL hypothesis verification; hypothesis generator.
- **Avaliação:** Qualitative case study using acceptance criteria per question and green/orange/red ratings across abstractions; hypothesis verified against the whole Road Traffic log with a generated DuckDB SQL query; no aggregate quantitative accuracy metric.
- **RQ1:** 'textual abstractions of standard process mining artifacts'; C01_13.txt l.22-25
- **RQ3:** 'verify hypotheses against the entire dataset (by means of a SQL query)'; C01_13.txt l.274-277
- **RQ4:** 'companies may be reticent to upload their core data to public LLMs'; C01_13.txt l.527-531
- **Localizador:** C01_13.txt l.1-10,15-28,45-74,97-129,131-240,244-277,279-367,368-394,396-451,433-518,520-536; Table 1 p.7; Listings 1.1-1.6 p.4-10

### C01_14 — Conversational Systems for AI-Augmented Business Process Management

- **Decisão:** Survey explicitly covering LLMs/conversational systems applied to process mining, predictive monitoring and redesign, plus an 11-item open-challenge taxonomy; INCLUDE for RQ1/RQ4.
- **Notas/correções:** Full-text review 2026-11-22: metadata consistent; full text is a survey with search completed January 2024, so LLM-specific results are partly forward-looking. TAXONOMY GAP: proactive/conversationally actionable ABPMS with LLM-initiated dialogue (Tax_Role/Tax_Architecture); TAXONOMY RESOLVED: literature survey as evidence type (Tax_Evaluation) [adopted: Secondary Study/Position Paper]
- **Tarefa PM / papel LLM:** Querying; Discovery; Conformance; Performance; Prediction; Recommendation; Reporting · Interface; Report Writer; Agent; Code Generator
- **Avaliação:** Search-protocol statistics (papers per BPM area, duplicates, exclusions, final set); taxonomy of 11 research challenges (RC1-RC11); no LLM performance metrics
- **RQ1:** 'CSs have the potential to empower the four main data-driven BPM approaches, namely: Descriptive Process Analytics, Predictive Process Analytics, Prescriptive Process Optimization, and Augmented Process Execution' (C01_14.txt l.72-75)
- **RQ3:** '54 studies were finally selected to conduct the survey analysis' (C01_14.txt l.264-265)
- **RQ4:** 'integrating ABPMSs into a human workforce alters the role of human employees and dynamics, fueling a lack of trust, a notorious barrier to the adoption of automated technologies' (C01_14.txt l.62-65)
- **Localizador:** C01_14.txt l.35-81; l.184-231; l.243-272; l.280-374; l.377-468; l.496-550; l.575-593; l.614-634; Table 1 p.6; Table 2 p.13; Fig.1 p.6

### C01_15 — Leveraging LLMs for Context-Aware Process Mining and Analysis on Multi-Source Data

- **Decisão:** EXCLUDE — `Full text unavailable` after recovery attempts; no valid PDF was obtained for the master record.
- **Notas/correções:** Full-text review 2026-11-22: DOI `10.1109/cict64037.2024.10899487` is closed in OpenAlex (no OA URL or repository location) and the Crossref IEEE link returned HTTP 418 HTML. The previously mapped PDF/text/figures were the 2023 arXiv technical report by Berti and Qafari (SHA-256 `84be699dd0b5042d18e39cb5f409f301e73c4046614f1a220733a85cf9c4a55d`), not the Gopalan et al. CICT paper in the master; they were moved to `research/results/fulltext-triage/quarantine/`. Master metadata retained; no RQ coding performed.

### C01_16 — LLM-Assisted Optimization of Waiting Time in Business Processes: A Prompting Method

- **Decisão:** Full text proposes and evaluates an LLM prompting method for PM-based waiting-time analysis and redesign; directly in scope.
- **Notas/correções:** Full-text review 2026-11-22: full text matches cluster metadata and gives BPM 2024, LNCS 14940, pp. 474-492 (l.47-49); no correction needed. TAXONOMY GAP: process redesign recommendation grounded in waiting-time cause patterns fits Recommendation but lacks a finer redesign-pattern tag. TAXONOMY GAP: recommender-system properties such as relevance, novelty, and serendipity lack specific Tax_Evaluation values.
- **Tarefa PM / papel LLM:** Waiting-time cause analysis and decomposition; descriptive analysis of waiting-time magnitude, causes, and resources; prescriptive recommendation of process redesign options to reduce waiting time. · Conversational analyst/interpreter of structured waiting-time reports and generator of redesign recommendations.
- **Avaliação:** Accuracy scored 0-5 against manually built ground truth using a GPT-4 Turbo referee; 350 responses, with 183 manually cross-checked; mean 4.3/5 and 66% score 5; user study with 12 analysts on usefulness (M=4.41), sufficiency (M=3.75), satisfaction (M=4.08), and recommender properties.
- **RQ1:** 'develop a prompting method for an LLM to analyze waiting times in a process'; C01_16.txt l.66-69
- **RQ3:** 'enhanced-structured method achieved a mean accuracy rating of 4.3/5.0'; C01_16.txt l.460-466
- **RQ4:** 'Prompt brittleness occurs when slight changes in input phrasing lead to significantly different outputs'; C01_16.txt l.739-744
- **Localizador:** C01_16.txt l.12-34,39-74,147-164,172-230,233-402,404-459,460-477,475-690,693-760,747-760; Fig.1 p.3; Fig.2 p.5; Fig.3 p.9; Fig.4 p.13; Table 1 p.10

### C01_17 — ProcessTBench: An LLM Plan Generation Dataset for Process Mining

- **Decisão:** Provides a benchmark dataset that applies PM discovery and conformance checking to evaluate LLM agent plans; directly relevant to RQ2/RQ3 even though it is a preprint/dataset paper.
- **Notas/correções:** Full-text review 2026-11-22: arXiv:2409.09191v2 (19 Sep 2024); internal discrepancy noted: l.91 reports 565 TaskBench Multimedia queries selected, l.209 reports 532 base queries in ProcessTBench. TAXONOMY GAP: LLM plan generation / agent behavior conformance as PM task (Tax_Task); paraphrase and multilingual robustness as evaluation dimension (Tax_Evaluation)
- **Tarefa PM / papel LLM:** Discovery; Conformance · Agent; Code Generator
- **Avaliação:** Replay fitness and alignment fitness against ground-truth Petri nets; process complexity (Cardoso, cyclomatic), degree of concurrency, plan length and variant counts; paraphrase equivalence: 1,965 equivalent, 397 worse, 389 better, mean alignment difference 0.00 (SD 0.11), Wilcoxon signed-rank p=0.56
- **RQ1:** 'ProcessTBench synthetic dataset, an extension of the TaskBench dataset specifically designed to evaluate LLMs within a process mining framework' (C01_17.txt l.31-33)
- **RQ3:** 'The metrics used for validation are replay and alignment fitness' (C01_17.txt l.186-188)
- **RQ4:** 'plan generation remains in its early stages, often struggling with the reliability needed for complex tasks' (C01_17.txt l.47-49)
- **Localizador:** C01_17.txt l.22-36; l.47-82; l.85-203; l.206-231; l.370-392; l.405-438; Fig.1 p.3; Fig.2 p.4-5; Table 1 p.4; Table 2 p.5

### C01_18 — Redesigning Business Processes to Reduce Waiting Times Using Large Language Models

- **Decisão:** Demo paper describing an implemented conversational interface integrated with the Kronos PM tool; the LLM queries PM-derived waiting-time analyses and returns redesign recommendations, so INCLUDE despite limited evaluation.
- **Notas/correções:** Full-text review 2026-11-22: full text is the 2024 CEUR demo paper in the BPM 2024 forum; venue refined to CEUR-WS vol. 3758, pp. 116-120. This is a proof-of-concept with preliminary expert validation only. TAXONOMY GAP: LLM as redesign advisor/strategy recommender (Tax_Role/Tax_Task) and catalog of redesign heuristics plus waiting-time analysis results as PM-adjacent artifacts (Tax_Artifact)
- **Tarefa PM / papel LLM:** Conversational querying of waiting-time causes and performance problems; recommendation of process redesign options to reduce waiting time · Interface; Query Generator; Code Generator; Report Writer
- **Avaliação:** Proof-of-concept/demo status; initial user validation with process-mining experts; preliminary indications of usefulness for conversational exploration and redesign support; no quantitative results reported
- **RQ1:** 'a conversational interface integrated with the Kronos tool to analyze waiting time causes and suggest process redesigns' (C01_18.txt l.8-14)
- **RQ3:** 'An initial user validation has been conducted with process mining experts. The preliminary results indicate the tool's usefulness' (C01_18.txt l.181-184)
- **RQ4:** 'The primary limitation of our tool is its reliance on pre-configured LLM instructions, which may not cover all user queries' (C01_18.txt l.190-193)
- **Localizador:** C01_18.txt l.7-17; l.22-40; l.62-120; l.122-173; l.181-201; Fig.1-3 pp.2-4

### C01_19 — Revolutionizing Process Mining: A Novel Architecture for ChatGPT Integration and Enhanced User Experience through Optimized Prompt Engineering

- **Decisão:** Full text presents and empirically evaluates a concrete ChatGPT-plus-PM architecture; directly in scope.
- **Notas/correções:** Full-text review 2026-11-22: no DOI or venue beyond arXiv appears in the full text; cluster venue arXiv and Year 2024 retained. TAXONOMY GAP: user-experience/accessibility outcomes and expert-panel quality ratings need explicit Tax_Evaluation values. TAXONOMY GAP: ETL/PM-tool API integration needs a more specific architecture tag than Tool-augmented.
- **Tarefa PM / papel LLM:** Integration of ChatGPT with process mining tools for conversational analytics, interpretation, and improvement recommendations across dashboard, discovery, performance, conformance, and organizational mining modules. · Conversational interface, process-data interpreter, and report/recommendation writer.
- **Avaliação:** 10-member expert panel rating outputs as Good, Mediocre, Bad, or N.A.; 72% Good, 19% Mediocre, 8% Bad, 1% N.A.; sector-level Good rates 67% public, 71% service, 77% industrial; zero-shot versus optimized prompt comparison.
- **RQ1:** 'integrating Large Language Models (LLMs), such as ChatGPT, into process mining tools'; C01_19.txt l.20-23
- **RQ3:** '72% of the results were "Good"'; C01_19.txt l.643-645
- **RQ4:** 'assessment of scalability across various business environments'; C01_19.txt l.36-38
- **Localizador:** C01_19.txt l.20-39,47-86,98-145,212-286,287-355,435-457,468-503,517-577,579-619,621-716,718-754; Table 1 p.8; Table 2 p.9; Fig.3 p.10; Fig.5 p.11; Fig.6 p.11; Fig.7 p.12; Fig.8 p.12

### C01_20 — Stakeholder-specific Jargon-based Representation of Multimodal Data within Business Process

- **Decisão:** Peripheral but LLM-involving: LLMs produce silver/jargon data for a PM-related personalized process-model explanation system with a quantitative evaluation; INCLUDE by default.
- **Notas/correções:** Full-text review 2026-11-22: CEUR PoEM 2024 companion proceedings; LLM (ChatGPT) is used to create silver training data and jargon corpora, while the deployed models are custom transformers trained on a single A40 GPU. TAXONOMY GAP: stakeholder-personalized process model verbalization (Tax_Role/Tax_Artifact); next-token prediction accuracy as proxy for text quality (Tax_Evaluation)
- **Tarefa PM / papel LLM:** Reporting · Annotator; Report Writer
- **Avaliação:** Next-token prediction accuracy (%) across process model representations, five domains and three profiles (Table 2); overall average 88.49%; best petri2ownw average 90.55%; manually annotated token relevance; cross-domain generalization questions
- **RQ1:** 'we generated domain-specific jargon corpora for the medical, police, software development, logistics, and accounting domains' (C01_20.txt l.289-290)
- **RQ3:** 'the models demonstrate a robust ability to generate domain-specific, personalized outputs, with an average accuracy of 88.49% across all categories' (C01_20.txt l.387-388)
- **RQ4:** 'The precision required in process models leads to the use of jargon, which, while transparent to domain experts, can be confusing or opaque to others' (C01_20.txt l.32-34); 'conducting studies and experiments with stakeholders' (C01_20.txt l.404-407)
- **Localizador:** C01_20.txt l.24-48; l.79-94; l.114-121; l.151-199; l.212-242; l.245-256; l.289-295; l.320-388; l.389-407; Fig.1 p.4; Fig.2 p.5; Table 1 p.6; Table 2 p.7

### C01_21 — The Role of ChatGPT in Elevating Customer Experience and Efficiency in Automotive After-Sales Business Processes

- **Decisão:** INCLUDE by default as a peripheral case: the study uses process mining to locate inefficiencies and then proposes ChatGPT interventions at specific stages; however, it does not implement or evaluate an LLM applied to PM.
- **Notas/correções:** Full-text review 2026-11-22: author name normalized from the full text as Piotr Sliz; venue refined to Applied System Innovation 7, 29, DOI 10.3390/asi7020029. ChatGPT use is prospective; process mining identifies candidate deployment stages, but no LLM-PM integration or LLM evaluation is implemented. INCLUDE as a peripheral boundary case. TAXONOMY GAP: PM-guided identification of prospective LLM deployment sites and conceptual ChatGPT roles without implemented architecture (Tax_Architecture/Tax_Role)
- **Tarefa PM / papel LLM:** Performance analysis of automotive after-sales processes to locate delay stages and prospectively identify where ChatGPT could reduce completion time · Interface; Hypothesis Generator (prospective customer-service/documentation support; no LLM implementation or evaluation)
- **Avaliação:** Process-mining findings: Figure 3A covers 95.6% of activities and 81.3% of connections; Figure 3B covers 100% of activities and 83.9% of connections; happy path 45.68% (185/405 cases) with 11-day throughput; median throughput time 114 h (min 8 h, max 9,929 h); first variant 46%; expert reference durations versus process mean/median in Table 4; no ChatGPT performance metrics
- **RQ1:** 'objective is to identify, utilizing process-mining, the stages of the after-sales service process in the automotive sector where the implementation of ChatGPT could be applied' (C01_21.txt l.100-104)
- **RQ3:** 'the process-mining results obtained, including the happy path given in Figure 4, were shared with four selected experts' (C01_21.txt l.901-908)
- **RQ4:** 'its limitations are primarily related to the non-probabilistic technique of research-sample selection' (C01_21.txt l.1309-1313); 'The issue of reliability presents a significant knowledge gap' (C01_21.txt l.1224-1226)
- **Localizador:** C01_21.txt l.10-29; l.94-107; l.345-379; l.440-489; l.612-658; l.670-857; l.901-951; l.1131-1187; l.1189-1264; l.1269-1363; Fig.2 p.7; Fig.3 p.8; Fig.4 p.9; Fig.5 p.10; Fig.6 p.10; Tables 4-5 pp.11-13

### C01_22 — Chit-Chat or Deep Talk: Prompt Engineering for Process Mining

- **Decisão:** Full text builds and evaluates an LLM-based conversational agent for PM queries on a public benchmark corpus; directly in scope.
- **Notas/correções:** Full-text review 2026-11-22: arXiv:2307.09909v1 [cs.AI] 19 Jul 2023 (l.15); no DOI or venue appears in the full text; cluster arXiv/Year 2023 retained. TAXONOMY GAP: SQL error-feedback and self-correction loop is only partly covered by Query-verified/Self-correcting. TAXONOMY RESOLVED: prompt-emulated multi-role orchestration is only partly covered by Multi-agent. [adopted: Symbolic/Compound Orchestration]
- **Tarefa PM / papel LLM:** Conversational querying of event logs; natural-language-to-SQL translation for process mining questions; question understanding, bottleneck/conformance querying, and prompt/orchestration engineering. · Conversational interface and interpreter of PM questions; SQL query generator; orchestrated agent emulating data engineer, process analyst, and domain-expert roles.
- **Avaliação:** Manual categories of answered, partially answered, understood, and partially understood; 36% answered, 32% partially answered, 19% understood, 58% partially understood; GPT-3.5 zero/few-shot versus GPT-4 few-shot; total cost about USD 60 for ~800 questions; comparison against Barbieri et al. results.
- **RQ1:** 'conversational agents capable of directly extracting answers from event data'; C01_22.txt l.31-33
- **RQ3:** 'in 68% of cases, the model provided either the correct or a partially correct answer'; C01_22.txt l.51-54
- **RQ4:** 'Detecting answers that are technically correct but semantically incorrect is another challenge'; C01_22.txt l.362-364
- **Localizador:** C01_22.txt l.1-15,28-54,62-95,98-198,201-224,226-345,348-371; Fig.1 p.3; Fig.2 p.4; Fig.3 p.5; Table 1 p.7; Table 2 p.8

### C01_23 — A Case for Business Process-Specific Foundation Models

- **Decisão:** Earliest work in the set; explicitly argues for foundation models (LLMs as first examples) applied to process mining, optimization and decision making and states core open challenges. INCLUDE for RQ1/RQ4 despite being a position paper.
- **Notas/correções:** Full-text review 2026-11-22: arXiv:2210.14739v2 (30 Nov 2022), 'Preprint. Under review'; metadata consistent. Position paper with no implementation/evaluation. TAXONOMY GAP: multimodal foundation-model architecture (MoME / mixture-of-modality experts) (Tax_Architecture); constrained decoding and guardrails as grounding (Tax_Grounding); TAXONOMY RESOLVED: position/vision paper as evidence type (Tax_Evaluation) [adopted: Secondary Study/Position Paper]
- **Tarefa PM / papel LLM:** Discovery; Conformance; Prediction; Recommendation; Performance · Interface; Report Writer; Agent
- **Avaliação:** None (position/vision paper): no experiments, benchmarks or metrics; qualitative comparison of dual-encoder vs fusion-encoder multi-modal architectures from literature
- **RQ1:** 'business process data representations have unique characteristics that warrant the development of a new class of foundation models to handle tasks like process mining, optimization, and decision making' (C01_23.txt l.23-26)
- **RQ4:** 'a big reason for this, is the inherent proprietary nature of business processes, resulting in most corporations being unwilling to share their data and models' (C01_23.txt l.290-292)
- **Localizador:** C01_23.txt l.19-28; l.78-87; l.104-115; l.117-139; l.142-175; l.177-250; l.282-305; l.335-392; l.394-410; Fig.1 p.2; Fig.2 p.4

## Excluídos por indisponibilidade de full text

| ID | Ordem | Título | Motivo |
|---|---:|---|---|
| C01_24 | 2 | Applying Text-to-SQL in Process Mining: Leveraging Natural Language for Data Insights | Full text unavailable |
| C01_25 | 3 | Bridging the Interpretability Gap in Process Mining: A Comprehensive Approach Combining Explainable Clustering and Generative AI | Full text unavailable |
| C01_26 | 14 | Revealing the Unspoken: Using LLMs to Mobilize and Enrich Tacit Knowledge in Event Logs of Knowledge-Intensive Processes | Full text unavailable |
| C01_27 | 18 | Enhancing Process Mining through LLMs: A User-Centric Approach | Full text unavailable |
| C01_28 | 19 | From Data to Actionable Insights: Utilizing AI and Process Mining in Manufacturing Processes | Full text unavailable |

## Evidências para as RQs

### RQ1 — casos de uso documentados

- **C01_01:** 'extended process analytics question taxonomy, including case, activity, resource, temporal, discovery and variant, and what-if and predictive dimensions'; C01_01.txt l.26-29
- **C01_02:** 'conversational agents that can solve specific process mining tasks have already been developed' (C01_02.txt l.69-71)
- **C01_03:** 'we explore the integration of LLMs (GPT-4 in particular) into our previously proposed framework' (C01_03.txt l.70-73)
- **C01_04:** 'bidirectional translation task, to assess LLMs performance quantitatively'; C01_04.txt l.24-28
- **C01_05:** 'LLMs play a crucial role by translating textual inputs into declarative rules, which IMr then integrates' (C01_05.txt l.104-108)
- **C01_06:** 'This paper presents the demonstrator ClustXRAI that implements the XAI method for explainable clustering in process mining' (C01_06.txt l.74-80)
- **C01_07:** 'chatbots to empower domain experts in the creation and redesign of process models'; C01_07.txt l.26-29
- **C01_08:** 'we included ChatGPT in our research as a potential alternative to traditional NLP approaches' (C01_08.txt l.348-350)
- **C01_09:** 'a conversational process mining chatbot that uses GraphRAG, specifically designed for production processes' (C01_09.txt l.85-87)
- **C01_10:** 'first comprehensive benchmark for PM'; C01_10.txt l.19-21
- **C01_11:** 'We introduce Celonis Process Copilots, an LLM-powered conversational interface readily integrated into the Celonis platform' (C01_11.txt l.12-13)
- **C01_12:** 'we propose a natural language-driven technique leveraging Large Language Models (LLMs) and social media posts' (C01_12.txt l.29-33)
- **C01_13:** 'textual abstractions of standard process mining artifacts'; C01_13.txt l.22-25
- **C01_14:** 'CSs have the potential to empower the four main data-driven BPM approaches, namely: Descriptive Process Analytics, Predictive Process Analytics, Prescriptive Process Optimization, and Augmented Process Execution' (C01_14.txt l.72-75)
- **C01_15:** EXCLUDE — `Full text unavailable`; no RQ evidence coded.
- **C01_16:** 'develop a prompting method for an LLM to analyze waiting times in a process'; C01_16.txt l.66-69
- **C01_17:** 'ProcessTBench synthetic dataset, an extension of the TaskBench dataset specifically designed to evaluate LLMs within a process mining framework' (C01_17.txt l.31-33)
- **C01_18:** 'a conversational interface integrated with the Kronos tool to analyze waiting time causes and suggest process redesigns' (C01_18.txt l.8-14)
- **C01_19:** 'integrating Large Language Models (LLMs), such as ChatGPT, into process mining tools'; C01_19.txt l.20-23
- **C01_20:** 'we generated domain-specific jargon corpora for the medical, police, software development, logistics, and accounting domains' (C01_20.txt l.289-290)
- **C01_21:** 'objective is to identify, utilizing process-mining, the stages of the after-sales service process in the automotive sector where the implementation of ChatGPT could be applied' (C01_21.txt l.100-104)
- **C01_22:** 'conversational agents capable of directly extracting answers from event data'; C01_22.txt l.31-33
- **C01_23:** 'business process data representations have unique characteristics that warrant the development of a new class of foundation models to handle tasks like process mining, optimization, and decision making' (C01_23.txt l.23-26)

### RQ2 — taxonomia observada em C01

| Dimensão | Valores observados |
|---|---|
| Task | Anomaly Detection, Conformance, Declarative Specification Translation, Discovery, Fairness/Bias Assessment, Performance, Prediction, Querying, Recommendation, Reporting |
| Role | Agent, Annotator, Code Generator, Formalizer/Planner, Hypothesis Generator, Interface, Interpreter, Query Generator, Report Writer |
| Grounding | Artifact-grounded, Auditable, Code-verified, Human-verified, Ontology/Schema-grounded, Query-verified, Rule/SOP-grounded, Self-correcting, Ungrounded |
| Deployment | Cloud/API, Enterprise, High-stakes, Local/Private, Open-source, Privacy/Data-sovereign, Prototype |
| Evaluation | Benchmark, Case Study, Examples, Expert Review, LLM-as-judge, PM Metrics, Secondary Study/Position Paper, Text Quality, Uncertainty/Confidence, User Study |
| Architecture | Abstraction-based, Fine-tuning, Human-in-the-loop, Multi-agent, NL→Code, NL→Declarative Specification, NL→SQL, Prompt-only, RAG, Symbolic/Compound Orchestration, Tool-augmented |
| Artifact | DFGs, Event Logs, Metadata, OCEL, Process Models, Reports, Variants, Visualizations |

**Gaps de vocabulário sinalizados:**

- GraphRAG over a process graph with hybrid retrieval and cross-encoder reranking of PM-artifact chunks (Tax_Architecture)
- LLM as experimental baseline/comparator rather than the analyzed system (Tax_Role/Tax_Evaluation)
- LLM as redesign advisor/strategy recommender (Tax_Role/Tax_Task) and catalog of redesign heuristics plus waiting-time analysis results as PM-adjacent artifacts (Tax_Artifact)
- LLM plan generation / agent behavior conformance as PM task (Tax_Task)
- TAXONOMY RESOLVED: PM fairness/bias assessment is not a dedicated Tax_Task value (Tax_Task) [adopted: Fairness/Bias Assessment]; TAXONOMY GAP: multi-prompt hypothesis-generation/SQL-testing workflows are not dedicated Tax_Task values (Tax_Task/Tax_Role/Tax_Architecture)
- PM-guided identification of prospective LLM deployment sites and conceptual ChatGPT roles without implemented architecture (Tax_Architecture/Tax_Role)
- TAXONOMY RESOLVED: QDMR-like abstract logical representation translated to PM tool API calls is not captured by NL->SQL/NL->Code (Tax_Architecture) [adopted: NL→Declarative Specification; Ontology/Schema-grounded]
- SQL error-feedback and self-correction loop is only partly covered by Query-verified/Self-correcting. TAXONOMY RESOLVED: prompt-emulated multi-role orchestration is only partly covered by Multi-agent. [adopted: Symbolic/Compound Orchestration]
- What-if/simulation analysis in Tax_Task. TAXONOMY GAP: Visualisation/Execution Error Rate (VER) in Tax_Evaluation.
- conversational model creation/redesign based on change patterns in Tax_Task. TAXONOMY GAP: syntactic versus semantic process-model change correctness in Tax_Evaluation.
- TAXONOMY RESOLVED: fairness/discrimination assessment in Tax_Task [adopted: Fairness/Bias Assessment]. TAXONOMY GAP: ground-truth-free LLM judging with egocentric and verbosity bias in Tax_Evaluation.
- TAXONOMY GAP: formal symbolic verification/grounding in Tax_Grounding. TAXONOMY RESOLVED: declarative specification translation/comprehension in Tax_Task [adopted: Declarative Specification Translation].
- TAXONOMY RESOLVED: grounding via task-specific semantic Knowledge Model plus tool/scope configuration (Tax_Grounding/Tax_Architecture) [adopted: Ontology/Schema-grounded]
- multimodal foundation-model architecture (MoME / mixture-of-modality experts) (Tax_Architecture)
- TAXONOMY RESOLVED: natural-language-to-declarative-rule/constraint generation role (Tax_Role) [adopted: Formalizer/Planner; Rule/SOP-grounded; NL→Declarative Specification]
- TAXONOMY GAP: proactive/conversationally actionable ABPMS with LLM-initiated dialogue (Tax_Role/Tax_Architecture); TAXONOMY RESOLVED: literature survey as evidence type (Tax_Evaluation) [adopted: Secondary Study/Position Paper]
- process redesign recommendation grounded in waiting-time cause patterns fits Recommendation but lacks a finer redesign-pattern tag. TAXONOMY GAP: recommender-system properties such as relevance, novelty, and serendipity lack specific Tax_Evaluation values.
- TAXONOMY GAP: question-specific acceptance-criteria design in Tax_Evaluation. TAXONOMY RESOLVED: privacy-preserving/private LLM consideration is only partly covered by Local/Private in Tax_Deployment [adopted: Privacy/Data-sovereign].
- TAXONOMY RESOLVED: semantic entropy / uncertainty quantification as evaluation dimension (Tax_Evaluation) [adopted: Uncertainty/Confidence]
- social-media posts, customer feedback and external scientific/web knowledge bases as PM-adjacent artifacts (Tax_Artifact)
- stakeholder-personalized process model verbalization (Tax_Role/Tax_Artifact)
- user-experience/accessibility outcomes and expert-panel quality ratings need explicit Tax_Evaluation values. TAXONOMY GAP: ETL/PM-tool API integration needs a more specific architecture tag than Tool-augmented.
- verbalizing XAI rules and comparing process clusters as a dedicated LLM role/task (Tax_Role/Tax_Task)

### RQ3 — avaliação, métricas e benchmarks

- **C01_01:** 'LLM-as-Judge score of μ = 8.18, σ = 2.3 and a Visualisation Error Rate of 25%'; C01_01.txt l.37-38
- **C01_02:** 'The use of CoT drastically reduced the entropy on AmbQuery-PM-LLM' (C01_02.txt l.271-273); 'AmbQuery-PM-LLM + CoT 0.413015' (C01_02.txt l.278-283, Table 1)
- **C01_03:** 'The GPT-based parser is able to answer more questions with a fully accurate response when compared to rule-based and hybrid approaches' (C01_03.txt l.466-468); '376 (60.65%)' (C01_03.txt l.456-462, Table 2)
- **C01_04:** 'counterexamples of length up to 10'; C01_04.txt l.295-297
- **C01_05:** 'These rules are validated using a predefined program to ensure that the activity labels are consistent with the event log and that the declarative constraints are free of syntax errors' (C01_05.txt l.535-537)
- **C01_06:** 'To reduce hallucinations and ensure concise, reliable responses, we apply chain-of-thought prompting' (C01_06.txt l.153-157)
- **C01_07:** 'effectiveness is assessed based on the syntactic and semantic correctness of the resulting process models'; C01_07.txt l.86-89
- **C01_08:** 'they still lack precision when dealing with complex process description structures, like multiple branches orchestrated by gateways with different functionalities' (C01_08.txt l.360-362)
- **C01_09:** 'Satisfactory ratings for the majority of questions' (C01_09.txt l.879-888); 'queries requiring comprehensive lists of entities ... sometimes resulted in Partially Satisfactory responses' (C01_09.txt l.923-928)
- **C01_10:** 'gpt-4o-20240513 as a judge'; C01_10.txt l.338-340
- **C01_11:** 'It has been tested with hundreds of users, encompassing a wide range of roles' (C01_11.txt l.148-150)
- **C01_12:** 'With an average rating of 4.12 for the generated suggestions, our technique achieved a higher rating than the human annotators, whose suggestions achieved an average of 3.81' (C01_12.txt l.352-356)
- **C01_13:** 'verify hypotheses against the entire dataset (by means of a SQL query)'; C01_13.txt l.274-277
- **C01_14:** '54 studies were finally selected to conduct the survey analysis' (C01_14.txt l.264-265)
- **C01_15:** EXCLUDE — `Full text unavailable`; no RQ evidence coded.
- **C01_16:** 'enhanced-structured method achieved a mean accuracy rating of 4.3/5.0'; C01_16.txt l.460-466
- **C01_17:** 'The metrics used for validation are replay and alignment fitness' (C01_17.txt l.186-188)
- **C01_18:** 'An initial user validation has been conducted with process mining experts. The preliminary results indicate the tool's usefulness' (C01_18.txt l.181-184)
- **C01_19:** '72% of the results were "Good"'; C01_19.txt l.643-645
- **C01_20:** 'the models demonstrate a robust ability to generate domain-specific, personalized outputs, with an average accuracy of 88.49% across all categories' (C01_20.txt l.387-388)
- **C01_21:** 'the process-mining results obtained, including the happy path given in Figure 4, were shared with four selected experts' (C01_21.txt l.901-908)
- **C01_22:** 'in 68% of cases, the model provided either the correct or a partially correct answer'; C01_22.txt l.51-54

### RQ4 — desafios em aberto

- **C01_01:** 'substantial challenges with domain-specific tools like PM4Py'; C01_01.txt l.39-42
- **C01_02:** 'the inherent ambiguity of natural language can result not only in misinterpretation of user intents, but also in hallucinations or biased responses' (C01_02.txt l.72-74)
- **C01_03:** 'the GPT-based parser lacks predictability (even with the use of the seed parameter)' (C01_03.txt l.474-478)
- **C01_04:** 'challenges persist when considering the soundness and completeness'; C01_04.txt l.961-965
- **C01_05:** 'LLMs tend to provide answers that appear confident and definitive, often without indicating any uncertainty' (C01_05.txt l.319-321); 'there is still room for improvement in precision and completeness' (C01_05.txt l.593-595)
- **C01_06:** 'as an unsupervised learning method, clustering lacks inherent interpretability' (C01_06.txt l.40-44)
- **C01_07:** 'subjective evaluation of correctness, further threaten the validity'; C01_07.txt l.545-551
- **C01_08:** 'they probably do not trust the responses given by ChatGPT and do not want to argue with it about them' (C01_08.txt l.363-365)
- **C01_09:** 'the restricted context window of LLMs, which can hinder their effectiveness when analysing larger event logs' (C01_09.txt l.132-134); 'data privacy is a critical concern, especially when using closed-source LLMs' (C01_09.txt l.134-138)
- **C01_10:** 'further research is needed to overcome the evaluation biases'; C01_10.txt l.27-30
- **C01_11:** 'enterprise environments demand much greater accuracy' and 'Narrowing a Copilot's scope to a focused task better grounds the AI and reduces the risk of costly errors' (C01_11.txt l.85-88)
- **C01_12:** 'our technique cannot guarantee that a generated improvement suggestion is relevant and addresses the root cause' (C01_12.txt l.513-519)
- **C01_13:** 'companies may be reticent to upload their core data to public LLMs'; C01_13.txt l.527-531
- **C01_14:** 'integrating ABPMSs into a human workforce alters the role of human employees and dynamics, fueling a lack of trust, a notorious barrier to the adoption of automated technologies' (C01_14.txt l.62-65)
- **C01_15:** EXCLUDE — `Full text unavailable`; no RQ evidence coded.
- **C01_16:** 'Prompt brittleness occurs when slight changes in input phrasing lead to significantly different outputs'; C01_16.txt l.739-744
- **C01_17:** 'plan generation remains in its early stages, often struggling with the reliability needed for complex tasks' (C01_17.txt l.47-49)
- **C01_18:** 'The primary limitation of our tool is its reliance on pre-configured LLM instructions, which may not cover all user queries' (C01_18.txt l.190-193)
- **C01_19:** 'assessment of scalability across various business environments'; C01_19.txt l.36-38
- **C01_20:** 'The precision required in process models leads to the use of jargon, which, while transparent to domain experts, can be confusing or opaque to others' (C01_20.txt l.32-34); 'conducting studies and experiments with stakeholders' (C01_20.txt l.404-407)
- **C01_21:** 'its limitations are primarily related to the non-probabilistic technique of research-sample selection' (C01_21.txt l.1309-1313); 'The issue of reliability presents a significant knowledge gap' (C01_21.txt l.1224-1226)
- **C01_22:** 'Detecting answers that are technically correct but semantically incorrect is another challenge'; C01_22.txt l.362-364
- **C01_23:** 'a big reason for this, is the inherent proprietary nature of business processes, resulting in most corporations being unwilling to share their data and models' (C01_23.txt l.290-292)

## Manifesto de figuras (C01)

- Diretório: `figures/C01_<ID>/` com PNGs extraídos por `pdfimages -png`.
- Status padrão: `caption-only`; nenhuma figura foi interpretada por visão.

| ID | Figuras/Tabelas | Status |
|---|---|:--:|
| C01_01 | Fig.1 p.2 DFG; Fig.2 p.6 study framework; Fig.3 p.7 question taxonomy; Fig.4 p.9 zero-shot prompt; Fig.5 p.10 chain-of-thought prompt; Fig.6 p.13 result distributions; Fig.7 p.14 confidence intervals; Fig.8 p.15 prompting strategies; Fig.9 p.16 question categories; Fig.10 p.16 NL interface; Fig.11 p.17 prototype UI; Fig.12-13 p.17 code examples | caption-only |
| C01_02 | Fig.1 p.4 RAG/CoT system overview; Table 1 p.5 entropy results | caption-only |
| C01_03 | Fig.1 p.9 LLM-based architecture; Fig.2 p.13 hybrid architecture; Table 1 p.12 taxonomic coverage; Table 2 p.14 experimental results | caption-only |
| C01_04 | Fig.1 p.2 Declare translation example; Fig.2 p.4 evaluation framework; Fig.3 p.7 overall metrics; Fig.4 p.8 semantic metrics; Fig.5 p.10 metric trends; Fig.6 p.11 radar charts; Table 1 p.3 Declare templates | caption-only |
| C01_05 | Fig.1 p.2 LLM-IMr framework; Fig.2 p.5 motivating example models; Fig.3 p.6 framework components; Fig.4 p.7 normative UWV model; Fig.5 p.8 discovered models; Table 1 p.4 declarative templates | caption-only |
| C01_06 | Fig.1 p.299 architecture; Fig.2 p.300 Power BI dashboard; Fig.3 p.301 selected clusters; Fig.4-7 p.301-303 interactive walkthrough | caption-only |
| C01_07 | Fig.1 p.2 expert-modeler interaction; Fig.2 p.3 conversational process modeling; Fig.3 p.4 chatbot interaction; Fig.4 p.5 BPMN vs Mermaid; Fig.5 p.5 redesign example; Fig.6 p.6 prompt structure; Fig.7 p.7 correctness example; Fig.8 p.9 claim process; Fig.9 p.11 user-study results; Table 1 p.8 prompt round 1; Table 2 p.9 prompt round 2 | caption-only |
| C01_08 | Fig.1 p.435 tagged process description example; Fig.2 p.437 time distribution across scenarios | caption-only |
| C01_09 | Fig.1 p.42 Analytics Canvas; Fig.2 p.43 active GraphRAG architecture; Table 1 p.45 event log; Table 2 p.46 chunks; Table 3 p.49 performance; Tables 4-10 pp.49-54 example responses | caption-only |
| C01_10 | Table 1 p.4 benchmark prompts; Table 2 p.6 LLM scores; Table 3 p.7 model categories; Table 4 p.7 answer/evaluate cross-validation; Table 5 p.8 prompt categories | none |
| C01_11 | Fig.1 p.4 setup interface with tools; Fig.2 p.5 conversational interface with DPO recommended insights | caption-only |
| C01_12 | Fig.1 p.5645 technique overview; Fig.2 p.5646 knowledge-base population; Fig.3 p.5647 RAG suggestion generation; Fig.4 p.5649 evaluation procedure; Fig.5 p.5650 rating boxplots; Table 1 p.5650 generated examples | caption-only |
| C01_13 | Fig.1 p.2 approach summary; Fig.2 p.5 Petri-net example; Table 1 p.7 experimental results; Listings 1.1-1.6 p.4-10 abstractions, prompts, and SQL | caption-only |
| C01_14 | Fig.1 p.6 publications per year and BPM area; Table 1 p.6 search statistics; Table 2 p.13 research challenges RC1-RC11 | caption-only |
| C01_15 | EXCLUDE — `Full text unavailable`; text/figures moved to quarantine | caption-only |
| C01_16 | Fig.1 p.3 research process; Fig.2 p.5 prompting method overview; Fig.3 p.9 accuracy results; Fig.4 p.13 survey results; Table 1 p.10 interview participants | caption-only |
| C01_17 | Fig.1 p.3 data generation pipeline; Fig.2 p.4-5 query action distribution and paraphrase conformance; Table 1 p.4 process-feature statistics; Table 2 p.5 sample event log | caption-only |
| C01_18 | Fig.1 p.2 tool architecture; Fig.2 p.4 conversational workflow; Fig.3 p.4 chat interface | caption-only |
| C01_19 | Fig.1 p.1 PM lifecycle; Fig.2 p.5 proposed architecture; Fig.3 p.10 activities/events by sector; Fig.4 p.10 expert-panel distribution; Fig.5 p.11 zero-shot vs optimized prompts; Fig.6 p.11 expert-panel results; Fig.7 p.12 sector results; Fig.8 p.12 gender results; Table 1 p.8 prompt sections; Table 2 p.9 companies | caption-only |
| C01_20 | Fig.1 p.4 jargon/personalized paraphraser architecture; Fig.2 p.5 Solve4X multimodal data; Table 1 p.6 stakeholder profiles; Table 2 p.7 accuracy results | caption-only |
| C01_21 | Fig.2 p.7 dealership database structure; Fig.3 p.8 after-sales process maps; Fig.4 p.9 happy path; Fig.5 p.10 throughput times; Fig.6 p.10 stages with high ChatGPT potential; Table 4 p.11 expert versus PM times; Table 5 pp.12-13 expert interview results | caption-only |
| C01_22 | Fig.1 p.3 conversational-agent architecture; Fig.2 p.4 prompt-engineering process; Fig.3 p.5 user/LLM process; Table 1 p.7 question results; Table 2 p.8 GPT-3.5 vs GPT-4 comparison | caption-only |
| C01_23 | Fig.1 p.2 mortgage loan application process example; Fig.2 p.4 MoME transformer pre-training for a business process foundation model | caption-only |
