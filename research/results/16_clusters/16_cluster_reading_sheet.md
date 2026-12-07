# Fila de leitura da triagem de full text (etapa 16) — com desfecho da etapa 17

**Registros:** 131 · **Grupos:** 8 · **Embeddings:** `all-MiniLM-L6-v2` · **PCA(5)** → **KMeans(k=8, n_init=100, seed=0)**

> **Desfecho da triagem (2026-11-22):** 131 registros · 98 PDFs lidos ·
> 97 INCLUDE · 34 EXCLUDE (33 sem PDF + `C02_01`). As colunas `decisão` abaixo
> preservam o resultado histórico de título/resumo (`aprovado`/`indeciso`);
> a decisão final de full text está em
> `research/results/fulltext-triage/17_unified_triage_extraction.csv`.
>
> **Por cluster (registros / full text / INCLUDE / EXCLUDE):** C01 28/22/22/6 ·
> C02 24/20/19/5 · C03 22/14/14/8 · C04 18/13/13/5 · C05 14/10/10/4 ·
> C06 12/9/9/3 · C07 8/6/6/2 · C08 5/4/4/1.

Agrupamento por proximidade semântica de `Title + Keywords + Abstract`, para tornar a
leitura de full text mais barata: papers com a mesma tarefa de PM e o mesmo tipo de
artefato aparecem lado a lado. **Não é a taxonomia final** — é uma base de partida, e
nenhum registro foi excluído. Os 69 rejeitados da triagem de título/resumo não entram.

Dentro de cada grupo, a ordem é ano decrescente. `indeciso` = precisa de nova triagem
de título/resumo; `aprovado` = segue para leitura do PDF.

## Correções e recuperações (2026-11-22)

- **C02_11** (C02, #12): o PDF antes mapeado era de Bibalan et al.
  (arXiv:2512.19841v1). O PDF correto de Su et al., *An Adaptive Multi-Agent
  Framework for Semantic-Aware Process Mining* (DOI
  `10.3390/computers14110481`), foi recuperado via UTS Open Access; título,
  autores e DOI foram validados e o texto reextraído com `pdftotext -layout`.
  Decisão final mantida em **INCLUDE**.
- **C01_15** (C01, #20) e **C02_04** (C02, #5): falha de recuperação de PDF;
  ambos `EXCLUDE` por `Full text unavailable`. Os PDFs/textos/figuras inválidos
  (paper errado em C01_15, texto duplicado de C02_13 em C02_04) foram movidos
  para `research/results/fulltext-triage/quarantine/`.
- **C02_07** (C02, #8): título e autores corrigidos a partir do full text
  (El Kodssi; Sbai; Ait Manssour; DOI `10.1007/s44443-026-00700-y`); a versão
  anterior era uma paráfrase incorreta. Permanece **INCLUDE**.
- **C03_08** (C03, #14): typo corrigido nesta folha e no master
  (`Business ProcessManagement` → `Business Process Management`); autores
  completos recuperados do full text. Permanece **INCLUDE**.

Detalhes e hashes em
`research/results/fulltext-triage/17_pdf_recovery_attempts.md`.

## C01 — 28 papers

**Rótulo:** 28 papers: conversational, user, users, prompt, management, performance

**Termos:** conversational, user, users, prompt, management, performance

**Composição:** 17 aprovado(s) · 11 indeciso(s) · **Anos:** 2022–2027

**Representative:** Revolutionizing Process Mining: A Novel Architecture for ChatGPT Integration and Enhanced User Experience through Optimized Prompt Engineering

| # | ano | decisão | título | venue |
|---:|---:|:--:|---|---|
| 1 | 2027 | aprovado | Leveraging large language models for agentic process analytics assistants: Assessing accuracy in process mining tasks | EXPERT SYSTEMS WITH APPLICATIONS |
| 2 | 2026 | aprovado | Applying Text-to-SQL in Process Mining: Leveraging Natural Language for Data Insights | Lecture Notes in Networks and Systems |
| 3 | 2026 | aprovado | Bridging the Interpretability Gap in Process Mining: A Comprehensive Approach Combining Explainable Clustering and Generative AI | Communications in Computer and Information Science |
| 4 | 2025 | indeciso | A Proposal For Handling Query Ambiguity For Process Mining Tasks | CEUR Workshop Proceedings |
| 5 | 2025 | aprovado | An LLM-Based Q&A Natural Language Interface to Process Mining | Lecture Notes in Business Information Processing |
| 6 | 2025 | aprovado | Are Large Language Models Fluent in Declarative Process Mining? | IJCAI International Joint Conference on Artificial Intelligence |
| 7 | 2025 | aprovado | Bridging Domain Knowledge and Process Discovery Using Large Language Models | Lecture Notes in Business Information Processing |
| 8 | 2025 | indeciso | ClustXRAI: Interactive Cluster Exploration and Explanation for Process Mining with Generative AI | CEUR Workshop Proceedings |
| 9 | 2025 | aprovado | Conversationally Actionable Process Model Creation | Lecture Notes in Computer Science |
| 10 | 2025 | indeciso | Development and Evaluation of an Interactive Web Interface for BPMN Elements Identification from Natural Language Text | Procedia Computer Science |
| 11 | 2025 | aprovado | Locally Hosted Conversational Process Mining for Production Data via Graph-based Retrieval-Augmented Generation (GraphRAG) | Journal of Mechanical Engineering |
| 12 | 2025 | aprovado | PM-LLM-Benchmark: Evaluating Large Language Models on Process Mining Tasks | Lecture Notes in Business Information Processing |
| 13 | 2025 | indeciso | Process Copilots: Scaling Process Mining Through Conversational Interfaces | CEUR Workshop Proceedings |
| 14 | 2025 | aprovado | Revealing the Unspoken: Using LLMs to Mobilize and Enrich Tacit Knowledge in Event Logs of Knowledge-Intensive Processes | Americas Conference on Information Systems, AMCIS 2025 |
| 15 | 2025 | aprovado | Tell Me What to Do: Automatically Generating Process Improvement Suggestions | Proceedings of the Annual Hawaii International Conference on System Sciences |
| 16 | 2024 | aprovado | Abstractions, Scenarios, and Prompt Definitions for Process Mining with LLMs: A Case Study | Lecture Notes in Business Information Processing |
| 17 | 2024 | aprovado | Conversational Systems for AI-Augmented Business Process Management | Lecture Notes in Business Information Processing |
| 18 | 2024 | aprovado | Enhancing Process Mining through LLMs: A User-Centric Approach | 2024 IEEE 8th International Conference on Information and Communication Technology, CICT 2024 |
| 19 | 2024 | aprovado | From Data to Actionable Insights: Utilizing AI and Process Mining in Manufacturing Processes | Lecture Notes in Business Information Processing |
| 20 | 2024 | aprovado | Leveraging LLMs for Context-Aware Process Mining and Analysis on Multi-Source Data | 2024 IEEE 8th International Conference on Information and Communication Technology, CICT 2024 |
| 21 | 2024 | aprovado | LLM-Assisted Optimization of Waiting Time in Business Processes: A Prompting Method | Lecture Notes in Computer Science |
| 22 | 2024 | indeciso | ProcessTBench: An LLM Plan Generation Dataset for Process Mining | arXiv |
| 23 | 2024 | indeciso | Redesigning Business Processes to Reduce Waiting Times Using Large Language Models | CEUR Workshop Proceedings |
| 24 | 2024 | indeciso | Revolutionizing Process Mining: A Novel Architecture for ChatGPT Integration and Enhanced User Experience through Optimized Prompt Engineering | arXiv |
| 25 | 2024 | indeciso | Stakeholder-specific Jargon-based Representation of Multimodal Data within Business Process | CEUR Workshop Proceedings |
| 26 | 2024 | indeciso | The Role of ChatGPT in Elevating Customer Experience and Efficiency in Automotive After-Sales Business Processes | Applied System Innovation |
| 27 | 2023 | indeciso | Chit-Chat or Deep Talk: Prompt Engineering for Process Mining | arXiv |
| 28 | 2022 | indeciso | A Case for Business Process-Specific Foundation Models | arXiv |

Arquivo: `clusters/C01_conversational_user_users_prompt_management_perf.csv`

---

## C02 — 24 papers

**Rótulo:** 24 papers: predictive, monitoring, predictive monitoring, prediction, activity, semantic

**Termos:** predictive, monitoring, predictive monitoring, prediction, activity, semantic

**Composição:** 17 aprovado(s) · 7 indeciso(s) · **Anos:** 2024–2026

**Representative:** Enhancing next activity prediction in process mining with Retrieval-Augmented Generation

| # | ano | decisão | título | venue |
|---:|---:|:--:|---|---|
| 1 | 2026 | indeciso | A Systematic Review of Generative AI Applications in Process Mining: Techniques, Challenges, and Future Directions | 2026 2nd International Conference on Computational Intelligence Approaches and Applications, ICCIAA 2026 - Proceedings |
| 2 | 2026 | aprovado | An In-Context Foundation Model for Predictive Process Monitoring on Event Logs | IEEE Access |
| 3 | 2026 | indeciso | Efficient Online Continual Foundation Model Fine-Tuning for Predictive Process Monitoring | arXiv |
| 4 | 2026 | aprovado | Enhancing next activity prediction in process mining with Retrieval-Augmented Generation | Information Systems |
| 5 | 2026 | aprovado | Enhancing Predictive Process Monitoring on Small-Scale Event Logs Using LLMs | Lecture Notes in Business Information Processing |
| 6 | 2026 | aprovado | GRAG4PM: Graph Retrieval Augmented Generation Framework Adapted for Process Mining | Applied Sciences (Switzerland) |
| 7 | 2026 | aprovado | IoT Miner – Intelligent Extraction of Event Logs from Sensor Data for Process Mining | Lecture Notes in Business Information Processing |
| 8 | 2026 | aprovado | MEGAEL: automated multimodal event generation for IoT-driven process mining using generative AI | Journal of King Saud University - Computer and Information Sciences |
| 9 | 2026 | aprovado | Multimodal Zero-Shot Activity Recognition for Process Mining of Robotic Systems | Lecture Notes in Business Information Processing |
| 10 | 2026 | aprovado | Predicting Benefits from Event Logs using Generative AI | APIT 2026 - Proceedings of 2026 8th Asia Pacific Information Technology Conference |
| 11 | 2026 | aprovado | PRISMA: Physically-Aware Reasoning and Intelligent Semantic Mining Architecture for IoT Process Discovery Using Deep Learning and Large Language Models | IEEE Access |
| 12 | 2025 | aprovado | An Adaptive Multi-Agent Framework for Semantic-Aware Process Mining | Computers |
| 13 | 2025 | indeciso | Domain Adaptation of LLMs for Process Data | arXiv |
| 14 | 2025 | aprovado | Enhancement of Low-Level Event Abstraction with Large Language Models (LLMs) | Lecture Notes in Business Information Processing |
| 15 | 2025 | aprovado | Enhancing Predictive Process Monitoring Using Semantic Information | Lecture Notes in Business Information Processing |
| 16 | 2025 | indeciso | ExOAR: Expert-Guided Object and Activity Recognition from Textual Data | arXiv |
| 17 | 2025 | aprovado | LLM-Based Event Abstraction and Integration for IoT-Sourced Logs | Lecture Notes in Business Information Processing |
| 18 | 2025 | aprovado | LLMs that Understand Processes: Instruction-tuning for Semantics-Aware Process Mining | Proceedings - 2025 7th International Conference on Process Mining, ICPM 2025 |
| 19 | 2025 | aprovado | Next timestamp prediction in business process monitoring using large language models | Proceedings of SPIE - The International Society for Optical Engineering |
| 20 | 2025 | aprovado | Straight Outta Logs: Can Large Language Models Overcome Preprocessing in Next Event Prediction? | Lecture Notes in Business Information Processing |
| 21 | 2024 | aprovado | Evaluating the Ability of LLMs to Solve Semantics-Aware Process Mining Tasks | Proceedings - 2024 6th International Conference on Process Mining, ICPM 2024 |
| 22 | 2024 | indeciso | LLMs and Process Mining: Challenges in RPA | Lecture Notes in Business Information Processing |
| 23 | 2024 | indeciso | SWDG: Service Workflow Deep Generation Using Large Language Model and Graph Neural Network | Proceedings - 2024 IEEE International Conference on Software Services Engineering, SSE 2024 |
| 24 | 2024 | indeciso | Work Tagger: A Labelling Companion | CEUR Workshop Proceedings |

Arquivo: `clusters/C02_predictive_monitoring_predictive_monitoring_pred.csv`

---

## C03 — 22 papers

**Rótulo:** 22 papers: analysis, evaluation, automation, pm4py, strategies, performance

**Termos:** analysis, evaluation, automation, pm4py, strategies, performance

**Composição:** 9 aprovado(s) · 13 indeciso(s) · **Anos:** 2024–2026

**Representative:** Bridging the Gap Between Traditional Process Mining and Object-Centric Process Mining †

| # | ano | decisão | título | venue |
|---:|---:|:--:|---|---|
| 1 | 2026 | aprovado | An Automating Tendering Performance Interpretation via Process Mining and an LLM-Based Agent | Engineering, Technology and Applied Science Research |
| 2 | 2026 | indeciso | Bridging Object-Centric Process Mining and LLM-Based Multi-Agent Systems: A Systematic Literature Review | 2026 IEEE Jordan Conference on Applied Electrical Engineering and Computing Technologies (AEECT) |
| 3 | 2026 | indeciso | Convergence of Large Language Models, Internet of Things, and Process Mining: A Systematic Literature Review | IEEE Access |
| 4 | 2026 | aprovado | Extracting Multi-Destination Tourism Flows Using LLM-Driven Process Mining: A Case Study of Structural Shifts in Thai Domestic Travel via Social Media Group Before-, During-, and After COVID-19 | KST 2026 - 18th International Conference on Knowledge and Smart Technology |
| 5 | 2026 | aprovado | HealthProcessAI: a technical framework and proof-of-concept for LLM-enhanced healthcare process mining | Frontiers in Artificial Intelligence |
| 6 | 2025 | indeciso | AI-Enhanced Business Process Automation: A Case Study in the Insurance Domain Using Object-Centric Process Mining | Lecture Notes in Business Information Processing |
| 7 | 2025 | indeciso | Bridging the Gap Between Traditional Process Mining and Object-Centric Process Mining † | Engineering Proceedings |
| 8 | 2025 | indeciso | Evaluation of Integrating LLMs with Telemetry Data from Optical Networks | 2025 IEEE International Conference on Machine Learning for Communication and Networking, ICMLCN 2025 |
| 9 | 2025 | aprovado | Integration of LLM and RAG to Enhance Process Mining for Open Library Book Loans | International Conference on Computer and Applications, ICCA 2025 - Proceedings |
| 10 | 2025 | aprovado | Providing Domain Knowledge for Process Mining with ReWOO-Based Agents | Lecture Notes in Business Information Processing |
| 11 | 2025 | aprovado | Reimagining Business Processes with Large Language Models | Proceedings - 2025 IEEE 49th Annual Computers, Software, and Applications Conference, COMPSAC 2025 |
| 12 | 2025 | indeciso | Toward Reusable Engineering Knowledge: Generalizing Processes in Digital Triplet Environments with LLMs | 11th International Conference on Leading Edge Manufacturing in 21st Century, LEM 2025 |
| 13 | 2025 | indeciso | Unlocking Sustainability Compliance: Characterizing the EU Taxonomy for Business Process Management | Lecture Notes in Computer Science (including subseries Lecture Notes in Artificial Intelligence and Lecture Notes in Bioinformatics) |
| 14 | 2025 | indeciso | Utilizing Large Language Models in Business Process Management: Applications and Challenges | Journal of Computer Science |
| 15 | 2024 | indeciso | Building Process Mining Dashboards Manually or AI-assisted with Celonis Views | CEUR Workshop Proceedings |
| 16 | 2024 | indeciso | Evaluating Large Language Models in Process Mining: Capabilities, Benchmarks, and Evaluation Strategies | Lecture Notes in Business Information Processing |
| 17 | 2024 | aprovado | IPMD: Intentional Process Model Discovery from Event Logs | Lecture Notes in Business Information Processing |
| 18 | 2024 | indeciso | Journey-to-Process Analytics: Fusing Experience with Operations Data | CEUR Workshop Proceedings |
| 19 | 2024 | aprovado | Measuring, Analyzing and Managing Process Complexity (Extended Abstract) | CEUR Workshop Proceedings |
| 20 | 2024 | indeciso | PM4Py.LLM: a Comprehensive Module for Implementing PM on LLMs | arXiv |
| 21 | 2024 | aprovado | Process Mining Techniques Utilizing ChatGPT: A Comparative Analysis with Disco Software on Call Center Log Data | International Conference on ICT and Knowledge Engineering |
| 22 | 2024 | indeciso | WISE: Unraveling Business Process Metrics with Domain Knowledge | arXiv |

Arquivo: `clusters/C03_analysis_evaluation_automation_pm4py_strategies_.csv`

---

## C04 — 18 papers

**Rótulo:** 18 papers: learning, modeling, reasoning, logic, explanations, complex

**Termos:** learning, modeling, reasoning, logic, explanations, complex

**Composição:** 11 aprovado(s) · 7 indeciso(s) · **Anos:** 2023–2026

**Representative:** Re-Thinking Process Mining in the AI-Based Agents Era

| # | ano | decisão | título | venue |
|---:|---:|:--:|---|---|
| 1 | 2026 | aprovado | A conversational tool for AI-driven feedback for UML modeling | Software and Systems Modeling |
| 2 | 2026 | aprovado | Automatic Generation of ABM Narratives Using Simulation Traces and LLM | Lecture Notes in Computer Science |
| 3 | 2026 | aprovado | Building a Process-Modeling Tool using Agentic AI: An Experience Report on PM4Py-UCM | arXiv |
| 4 | 2026 | aprovado | Evaluating LLM-Based Process Explanations Under Progressive Behavioral-Input Reduction | Lecture Notes in Business Information Processing |
| 5 | 2026 | aprovado | Evaluation of an Architecture for an LLM-Based Analytics System for Exploratory Process Mining | Lecture Notes in Computer Science |
| 6 | 2026 | aprovado | Extracting declarative constraints for process modeling from natural language descriptions with large language models | Decision Support Systems |
| 7 | 2026 | aprovado | FIDES: A Neuro-Symbolic Conversational Tool for Faithful Production Process Intelligence | Lecture Notes in Business Information Processing |
| 8 | 2026 | indeciso | M2-PALE: A Framework for Explaining Multi-Agent MCTS--Minimax Hybrids via Process Mining and LLMs | arXiv |
| 9 | 2026 | indeciso | Transparent AI Feedback via Process-Aware Modeling: An Educational Middleware Approach | 2026 2nd International Conference on Emerging and Intelligent Technologies and Systems, EITS 2026 |
| 10 | 2025 | aprovado | AI- Powered Workflow Visualization from PDF Documents through LLM- Driven Automation | IEEE International Conference on Innovate for Humanitarian: Tech Solutions for Global Challenge, ICIH 2025 |
| 11 | 2025 | indeciso | Knowledge-Driven Hallucination in Large Language Models: An Empirical Study on Process Modeling | arXiv |
| 12 | 2025 | indeciso | Leveraging LLMs to Discover Causal Dependencies: A Case Study on a University Program | Lecture Notes in Business Information Processing |
| 13 | 2025 | aprovado | LLM-Driven Knowledge Extraction in Temporal and Description Logics | Lecture Notes in Computer Science |
| 14 | 2025 | indeciso | Petri Net of Thoughts: A Structure-Enhanced Prompting Approach for Process-Aware Artificial Intelligence | Lecture Notes in Informatics (LNI), Proceedings - Series of the Gesellschaft fur Informatik (GI) |
| 15 | 2024 | aprovado | Mining Epistemic Actions of Programming Problem Solving with Chat-GPT | Proceedings of the International Conference on Educational Data Mining |
| 16 | 2024 | indeciso | Re-Thinking Process Mining in the AI-Based Agents Era | arXiv |
| 17 | 2023 | indeciso | Towards Large Language Model Architectures for Knowledge Acquisition and Strategy Synthesis | CEUR Workshop Proceedings |
| 18 | 2023 | aprovado | Why are my Pizzas late? | CEUR Workshop Proceedings |

Arquivo: `clusters/C04_learning_modeling_reasoning_logic_explanations_c.csv`

---

## C05 — 14 papers

**Rótulo:** 14 papers: extraction, textual, legal, unstructured, nature, text

**Termos:** extraction, textual, legal, unstructured, nature, text

**Composição:** 12 aprovado(s) · 2 indeciso(s) · **Anos:** 2024–2026

**Representative:** Automated Event Log Generation from Unstructured Text Using Finetuned LLMs

| # | ano | decisão | título | venue |
|---:|---:|:--:|---|---|
| 1 | 2026 | aprovado | A Local LLM Based Pipeline for Fusing Textual Error Reports and Event Logs for Process Mining | Lecture Notes in Business Information Processing |
| 2 | 2026 | indeciso | Automated Event Log Generation from Unstructured Text Using Finetuned LLMs | arXiv |
| 3 | 2026 | aprovado | From Prompt to Process: Event Log Extraction From Relational Databases Using Large Language Models | International Journal of Cooperative Information Systems |
| 4 | 2026 | aprovado | From Text to Process: Leveraging LLMs to Unveil Italian Lawmaking | Lecture Notes in Business Information Processing |
| 5 | 2026 | aprovado | Legal process mining for the analysis of public procurement workflows | Computer Law and Security Review |
| 6 | 2026 | aprovado | Process mining between the lines: Extracting object-centric event logs from textual data | Information Systems |
| 7 | 2025 | aprovado | Augmenting Public Procurement Event Logs with Large Language Models: a Legal Process Mining Approach | CEUR Workshop Proceedings |
| 8 | 2025 | aprovado | Event Log Extraction for Process Mining Using Large Language Models | Lecture Notes in Computer Science |
| 9 | 2025 | indeciso | From Words to Workflows: Extracting Object-Centric Event Logs from Textual Data | Lecture Notes in Business Information Processing |
| 10 | 2025 | aprovado | Leveraging process mining and event log enrichment in European public procurement analysis: a case study | Computer Law and Security Review |
| 11 | 2025 | aprovado | LLM-Driven Event Log Generation from Forensic Cases: A Comparative Study of ChatGPT, Claude, and Gemini | Proceedings - 2025 IEEE International Conference on Collaborative Advances in Software and Computing, CASCON 2025 |
| 12 | 2025 | aprovado | Turning Dialogues Into Event Data: Lessons From GPT-Based Recognition of Nursing Actions | Journal of Biomedical Informatics |
| 13 | 2025 | aprovado | Zero-Shot Approaches for the Extraction of Event Logs from Medical Notes | Lecture Notes in Business Information Processing |
| 14 | 2024 | aprovado | Social Network Mining from Natural Language Text and Event Logs for Compliance Deviation Detection | Lecture Notes in Computer Science (including subseries Lecture Notes in Artificial Intelligence and Lecture Notes in Bioinformatics) |

Arquivo: `clusters/C05_extraction_textual_legal_unstructured_nature_tex.csv`

---

## C06 — 12 papers

**Rótulo:** 12 papers: anomaly, anomaly detection, behavior, centric, object, object centric

**Termos:** anomaly, anomaly detection, behavior, centric, object, object centric

**Composição:** 9 aprovado(s) · 3 indeciso(s) · **Anos:** 2024–2026

**Representative:** ProM-Ex: An Explainable Framework for Anomaly Detection in Process Mining Using Large Language Models

| # | ano | decisão | título | venue |
|---:|---:|:--:|---|---|
| 1 | 2026 | aprovado | Detecting Undesired Process Behavior by Means of Retrieval Augmented Generation | Lecture Notes in Business Information Processing |
| 2 | 2026 | aprovado | Intelligent Conformance Checking Approach for Emergency Process in Coal-Power Integrated Enterprises | Proceedings of 2026 International Conference on Artificial Intelligence and Control, CAIC 2026 |
| 3 | 2026 | aprovado | MALL: A Mamba-Based Autoencoder Enhanced by an LLM for Multi-Perspective Business Process Anomaly Detection | Lecture Notes in Computer Science |
| 4 | 2026 | aprovado | PMAx: An Agentic Framework for AI-Driven Process Mining | Lecture Notes in Business Information Processing |
| 5 | 2026 | aprovado | Towards Agentic AI for Event Log Data Quality Assessment | Lecture Notes in Computer Science |
| 6 | 2025 | aprovado | Domain Knowledge-Enhanced Process Mining for Anomaly Detection in Commercial Bank Business Processes | Systems |
| 7 | 2025 | aprovado | Large Language Models in a Local Environment for Generative AI-Based Automated Event Log Processing in Process Mining Techniques | Journal of Advances in Information Technology |
| 8 | 2025 | aprovado | Leveraging GPT-4o Efficiency for Detecting Rework Anomaly in Business Processes | 2025 3rd International Conference on Foundation and Large Language Models, FLLM 2025 |
| 9 | 2024 | indeciso | CSV-PM-LLM-Parsing: Automatic Ingestion of CSV Event Logs for Process Mining using LLMs | CEUR Workshop Proceedings |
| 10 | 2024 | indeciso | Explainable Object-Centric Anomaly Detection: the Role of Domain Knowledge | CEUR Workshop Proceedings |
| 11 | 2024 | aprovado | ProM-Ex: An Explainable Framework for Anomaly Detection in Process Mining Using Large Language Models | 2024 IEEE 8th International Conference on Information and Communication Technology, CICT 2024 |
| 12 | 2024 | indeciso | xSemAD: Explainable Semantic Anomaly Detection in Event Logs Using Sequence-to-Sequence Models | Lecture Notes in Computer Science |

Arquivo: `clusters/C06_anomaly_anomaly_detection_behavior_centric_objec.csv`

---

## C07 — 8 papers

**Rótulo:** 8 papers: guidelines, checking medical, textual, normative, algorithms, traces

**Termos:** guidelines, checking medical, textual, normative, algorithms, traces

**Composição:** 7 aprovado(s) · 1 indeciso(s) · **Anos:** 2025–2026

**Representative:** LLM-Assisted Conformance Checking for Medical Processes

| # | ano | decisão | título | venue |
|---:|---:|:--:|---|---|
| 1 | 2026 | aprovado | From Discharge Letters to Process Traces with LLMs: A Human-in-the-Loop Pipeline | Studies in Health Technology and Informatics |
| 2 | 2026 | aprovado | LLM-Assisted Conformance Checking for Medical Processes | Communications in Computer and Information Science |
| 3 | 2026 | aprovado | LLM-Orchestrated Conformance Checking in Stroke Care Without Computer-Interpretable Guidelines | arXiv |
| 4 | 2026 | aprovado | Multimodal Interpretable Feedback for Phlebotomy Training: A Conformance-Oriented Prototype with Time-Aligned Video and LLM-Based Reports | Lecture Notes in Business Information Processing |
| 5 | 2026 | aprovado | Multimodal predictive process monitoring and its application to explainable clinical pathways | Information Systems |
| 6 | 2025 | aprovado | Checking Medical Process Conformance by Exploiting LLMs | Applied Sciences (Switzerland) |
| 7 | 2025 | indeciso | Exploiting LLMs for Supporting Conformance Checking on Medical Processes | Lecture Notes in Computer Science |
| 8 | 2025 | aprovado | Surgery AI: Multimodal Process Mining and Mixed Reality for Real-time Surgical Conformance Checking and Guidance | CEUR Workshop Proceedings |

Arquivo: `clusters/C07_guidelines_checking_medical_textual_normative_al.csv`

---

## C08 — 5 papers

**Rótulo:** 5 papers: python, cpn, automata, security, decision, architecture

**Termos:** python, cpn, automata, security, decision, architecture

**Composição:** 2 aprovado(s) · 3 indeciso(s) · **Anos:** 2025–2026

**Representative:** Architecting software monitors for control-flow anomaly detection through large language models and conformance checking

| # | ano | decisão | título | venue |
|---:|---:|:--:|---|---|
| 1 | 2026 | aprovado | Architecting software monitors for control-flow anomaly detection through large language models and conformance checking | Information and Software Technology |
| 2 | 2026 | indeciso | MCMAS: Causality-driven collaborative optimization in low-carbon industrial parks with large language models-empowered multi-agent systems | Journal of Manufacturing Systems |
| 3 | 2026 | indeciso | Performance Evaluation of LLMs for Generating and Enriching Application Behavioural Automata | NOMS 2026-2026 IEEE Network Operations and Management Symposium |
| 4 | 2026 | indeciso | Trace2Policy: From Expert Behavior Traces to Self-Evolving Decision Agents | arXiv |
| 5 | 2025 | aprovado | CPN-Py: A Python-Based Tool for Modeling and Analyzing Colored Petri Nets | arXiv |

Arquivo: `clusters/C08_python_cpn_automata_security_decision_architectu.csv`

---
