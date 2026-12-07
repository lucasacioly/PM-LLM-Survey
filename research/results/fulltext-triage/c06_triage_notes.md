# Triagem de full text — C06

**Rótulo:** 12 papers: anomaly, anomaly detection, behavior, centric, object, object centric

**Status:** Concluído em 2026-11-22

**Base:** 131 registros da etapa 16; C06 possui 12 artigos neste recorte. 9 com PDF disponível foram lidos por completo; 3 sem PDF foram excluídos por decisão prévia.

## Critérios

- Full text disponível: leitura integral do `.txt` gerado por `pdftotext -layout`; decisão registrada em `Decision_Rationale`.
- Sem PDF: `EXCLUDE` com `Exclusion_Reason = Full text unavailable`; IDs sequenciais alocados após os artigos com PDF.
- Codificação RQ2: valores restritos ao vocabulário de `new.txt`; artigos fora do escopo são `EXCLUDE` com justificativa.
- Evidência visual: legendas e manifesto; PNGs extraídos com `pdfimages`, sem interpretação por visão.

## Ordem de leitura e decisões

| ID | Ordem | Decisão | Título |
|---|---:|:--:|---|
| C06_01 | 1 | INCLUDE | Detecting Undesired Process Behavior by Means of Retrieval Augmented Generation |
| C06_02 | 2 | INCLUDE | Intelligent Conformance Checking Approach for Emergency Process in Coal-Power Integrated Enterprises |
| C06_03 | 4 | INCLUDE | PMAx: An Agentic Framework for AI-Driven Process Mining |
| C06_04 | 6 | INCLUDE | Domain Knowledge-Enhanced Process Mining for Anomaly Detection in Commercial Bank Business Processes |
| C06_05 | 7 | INCLUDE | Large Language Models in a Local Environment for Generative AI-Based Automated Event Log Processing in Process Mining Techniques |
| C06_06 | 8 | INCLUDE | Leveraging GPT-4o Efficiency for Detecting Rework Anomaly in Business Processes |
| C06_07 | 9 | INCLUDE | CSV-PM-LLM-Parsing: Automatic Ingestion of CSV Event Logs for Process Mining using LLMs |
| C06_08 | 10 | INCLUDE | Explainable Object-Centric Anomaly Detection: the Role of Domain Knowledge |
| C06_09 | 12 | INCLUDE | xSemAD: Explainable Semantic Anomaly Detection in Event Logs Using Sequence-to-Sequence Models |
| C06_10 | 3 | EXCLUDE | MALL: A Mamba-Based Autoencoder Enhanced by an LLM for Multi-Perspective Business Process Anomaly Detection |
| C06_11 | 5 | EXCLUDE | Towards Agentic AI for Event Log Data Quality Assessment |
| C06_12 | 11 | EXCLUDE | ProM-Ex: An Explainable Framework for Anomaly Detection in Process Mining Using Large Language Models |

## Decisões por artigo

### C06_01 — Detecting Undesired Process Behavior by Means of Retrieval Augmented Generation

- **Decisão:** Full text confirma metodo baseado em LLM com RAG aplicado a PM (deteccao de comportamento indesejado/conformance), com comparacao controlada e demonstracao em log real; INCLUDE.
- **Notas/correções:** Full-text review 2026-11-22: texto completo e preprint arXiv:2505.22041v1 (28 Mai 2025); versao publicada LNBIP vol.564 (2026), pp.183-203, DOI 10.1007/978-3-032-02929-4_11 - ano 2026 mantido. Autores/titulo/venue do cluster conferem. Primeiro uso de RAG para deteccao de desvios em PM; usa Gemma 2 9B + Nomic Embed.
- **Tarefa PM / papel LLM:** Deteccao de comportamento indesejado de controle de fluxo em logs de eventos (padroes inserted, skipped, repeated, replaced, swapped) sem modelo de processo dedicado; conformance checking / deteccao semantica de anomalias. · LLM de proposito geral (Gemma 2 9B) interpretando cada traca e classificando/locando padroes de desvio; parser BAML impoe formato estruturado de saida.
- **Avaliação:** Precision, recall e F1 (com credito parcial por atividade/fragmento) por padrao de desvio e para tracos conformes; desvio-padrao em 3 sementes; tempo de populacao da base e inferencia.
- **RQ1:** 'we propose an approach for detecting undesired process behavior that requires neither a dedicated process model nor resource-intensive fine-tuning' (C06_01.txt l.75-77); 'we use Retrieval Augmented Generation (RAG)' (C06_01.txt l.77-78).
- **RQ3:** 'Our approach achieves a relatively high F1-score for all deviation pattern types and conforming traces across all used event logs' (C06_01.txt l.600-602); 'Training of xSemAD took 227 hours ... In contrast, our approach only required 1.30 hours' (C06_01.txt l.708-710).
- **RQ4:** 'swaps are not accurately detected by our approach, potentially because re-ordered activities are hard to detect for LLMs' (C06_01.txt l.812-813); 'the inference time of our approach per event log is relatively long, possibly decreasing practical applicability' (C06_01.txt l.827-828).
- **Localizador:** C06_01.txt l.75-90 abordagem/RAG; l.151-169 Fig.1 arquitetura; l.204-223 padroes de desvio; l.418-479 datasets; l.493-495 tamanho da base; l.521-545 metricas; l.624-647 Tabela 2 F1; l.694-700 robustez; l.708-720 tempos; l.731-759 caso BPI 2019; l.803-830 limitacoes.

### C06_02 — Intelligent Conformance Checking Approach for Emergency Process in Coal-Power Integrated Enterprises

- **Decisão:** Full text confirms a retrieval-grounded LLM is central to extracting plan elements and events that feed conformance checking; LLM applied to PM -> INCLUDE.
- **Notas/correções:** Full-text review 2026-11-22: metadados confirmados (título, ano 2026, venue CAIC 2026, autor Liu Y.; nome completo Yuezheng Liu). LLM usado para extração ancorada em evidências (RAG); token replay e alinhamento semântico são determinísticos. Sem correções de metadados necessárias.
- **Tarefa PM / papel LLM:** Conformance checking (cross-organizational deviation diagnosis); anomaly detection of six deviation patterns · Annotator (RAG evidence-bounded extraction of plan elements and events); Interpreter (polysemy/abbreviation disambiguation)
- **Avaliação:** Fitness and Precision (discovery, averaged by sector); Accuracy, Macro-F1, UNK rate, Cohen's kappa (sense disambiguation); Precision/Recall/F1 per six deviation patterns (Missing, Unexpected, Order, SLA/Time, Actor, Condition)
- **RQ1:** 'A retrieval-grounded LLM extracts tasks, actors, and inter-unit messages to compile a cross-organizational Petri net' (C06_02.txt l.15-19); 'the retrieved set defines an evidence set E that bounds the LLM context' (l.100-104).
- **RQ3:** 'higher Fitness and Precision across sectors' (l.268-270, Table 2); 'Full (Norm. + Disamb + Checks) 0.92 / 0.90' Accuracy/Macro-F1 (l.365-371, Table 3); 'Missing ... 0.94 ... Condition ... 0.82' F1 (l.382-388, Table 4).
- **RQ4:** 'performance can still be affected when plan clauses are highly implicit or when retrieval misses key evidence' (l.440-443); 'our current evaluation uses centralized processing for controlled analysis' (l.443-445).
- **Localizador:** C06_02.txt l.15-19 abstract/RAG; l.99-117 evidence-bounded extraction; l.126-134 artifact sets; l.187-218 alignment objective; l.251-263 six deviation patterns; l.268-270 Table 2; l.319-321 Table 3; l.382-388 Table 4; l.411-417 Table 5; l.440-445 limitations

### C06_03 — PMAx: An Agentic Framework for AI-Driven Process Mining

- **Decisão:** Full text apresenta framework agentico baseado em LLM aplicado a analise de PM com demonstracao em log real; INCLUDE.
- **Notas/correções:** Full-text review 2026-11-22: preprint arXiv:2603.15351v1 (16 Mar 2026) explicitamente 'submitted to EMMSAD 2026 (Tool Demonstration). This version has not undergone peer review'; versao publicada LNBIP vol.594 (2026), pp.418-427. Metadados do cluster conferem. Demo usa GPT-5.4. TAXONOMY GAP: 'static verification / sandboxed whitelisted code execution' como mecanismo de grounding (mais proximo: Code-verified; Tool-augmented).
- **Tarefa PM / papel LLM:** Mineracao de processos conversacional/exploratoria via linguagem natural: descoberta de fluxo, tempo de throughput/espera e gargalos, conformance checking, analise de variantes e geracao de relatorios. · Multi-agente: Engineer Agent gera codigo Python/PM4Py; Analyst Agent interpreta artefatos e escreve o relatorio; no conjunto atua como agente autonomo e interface NL.
- **Avaliação:** Demonstracao qualitativa: Engineer gerou codigo executavel em todos os cenarios (verificado manualmente); relatorios do Analyst checados quanto a respostas precisas e fundamentadas em dados; sem metricas quantitativas ou benchmark.
- **RQ1:** 'PMAx, an autonomous agentic framework that functions as a virtual process analyst' (C06_03.txt l.31-32); 'enabling business users to interact with process data through natural language' (C06_03.txt l.25-26).
- **RQ3:** 'In all scenarios, the Engineer Node successfully synthesized executable Python code, which we manually verified for technical correctness' (C06_03.txt l.341-343); 'they provided accurate data-grounded insights that directly addressed the imposed questions' (C06_03.txt l.343-345).
- **RQ4:** 'LLMs may hallucinate metrics or fabricate algorithmic outcomes' (C06_03.txt l.79-81); 'executing unverified generated scripts poses severe security risks' (C06_03.txt l.88-90); 'sending large, sensitive logs to external AI services raises serious data-privacy concerns' (C06_03.txt l.30-31).
- **Localizador:** C06_03.txt l.22-46 abstract; l.60 Fig.1 arquitetura; l.78-90 desafios; l.99-137 quatro pilares; l.151-155 Fig.2 interface; l.185-232 abstracao/arquitetura; l.235-277 Engineer Node; l.312-328 Analyst Node; l.330-348 demo BPI 2017; l.350-368 conclusao.

### C06_04 — Domain Knowledge-Enhanced Process Mining for Anomaly Detection in Commercial Bank Business Processes

- **Decisão:** Full text shows LLM (GPT-4.5) applied to PM artifacts for root-cause analysis and optimization recommendations -> INCLUDE.
- **Notas/correções:** Full-text review 2026-11-22: metadados confirmados (Li Y.; Ni Z.; Xiao B., Systems 2025, 13(7):545). Contribuição principal é algoritmo não-LLM (E-Heuristic Miner); LLM atua apenas como pós-processamento (GPT-4.5) para causas-raiz e otimização. TAXONOMY RESOLVED: SOP/rule-based domain-knowledge grounding (normative rules as grounding source not covered by Tax_Grounding). [adopted: Rule/SOP-grounded; Normative Rules/Declarative Constraints]
- **Tarefa PM / papel LLM:** Anomaly detection (E-Heuristic Miner with SOP-based deviations); performance/bottleneck analysis; LLM-driven root-cause analysis and process optimization recommendations · Hypothesis Generator (root causes); Report Writer (optimization suggestions); Interpreter (semantic analysis of abstracted variants/Petri nets)
- **Avaliação:** Fitness, Precision, Generalization, Simplicity (Table 6); deviation ratios activities 21.05%, paths 9.00%, cases 59.67% (Table 7); number and accuracy of anomalies against SOP-based ground truth (Table 9); LLM suggestions qualitatively validated by banking experts
- **RQ1:** 'we employed large language models (LLMs) for root cause analysis and process optimization recommendations' (C06_04.txt l.22-23); 'we transformed abstracted process information and queries relevant to process anomaly analysis into prompts and submitted them to LLMs' (l.970-974).
- **RQ3:** 'E-Heuristic Miner ... 11 (100%) ... 782 (100%)' vs One-Class SVM '2 (18.18%)' (l.926-934, Table 9); 'Fitness 0.911 / Precision 0.989' for E-Heuristic Miner (l.742-749, Table 6).
- **RQ4:** 'LLM-generated recommendations still require validation through domain experts due to potential limitations such as domain-specific knowledge gaps and context understanding' (l.1075-1084); 'the privacy of domain knowledge restricts their extensive application within LLMs' (l.1170-1172).
- **Localizador:** C06_04.txt l.96-113 contributions; l.317-429 E-Heuristic Miner; l.610-622 Figure 5 model; l.742-765 Tables 6-7; l.926-934 Table 9; l.960-976 LLM prompting; l.1022-1072 Table 12; l.1075-1097 LLM caveats; l.1162-1172 limitations

### C06_05 — Large Language Models in a Local Environment for Generative AI-Based Automated Event Log Processing in Process Mining Techniques

- **Decisão:** Full text mostra LLM local (Ollama Llama 3.1) aplicado a preparacao de logs de eventos para PM, com avaliacao em dados reais de hospital; INCLUDE.
- **Notas/correções:** Full-text review 2026-11-22: metadados do cluster conferem (Arpasat & Premchaiswadi, 2025, JIIT vol.16 no.12 pp.1734-1745). TAXONOMY RESOLVED: 'graceful degradation from AI to rule-based processing plus manual confirmation' (mais proximo: Architecture Tool-augmented/Human-in-the-loop; Grounding Code-verified) e 'data sovereignty / air-gapped on-premise processing' (mais proximo: Deployment Local/Private, Auditable/Compliant). [adopted: Privacy/Data-sovereign]
- **Tarefa PM / papel LLM:** Extracao/enriquecimento de logs de eventos - pre-processamento automatico: deteccao de formato, mapeamento semantico de colunas, padronizacao de timestamps, transformacao case-centric em event-centric e exportacao XES. · Annotator - Llama 3.1 local (via Ollama) sugere o mapeamento coluna->atributo em JSON, padroniza rotulos de atividades multilingues e trata excecoes de timestamp.
- **Avaliação:** Tempo de processamento 30,74 s / 4.194 eventos por segundo; corretude da transformacao (contagens de casos/eventos iguais, sem perda/duplicacao); conformidade XES e importacao sem erros no Disco; coerencia do modelo de processo; 3.068 variantes, duracao mediana 3,5 h e media 12 dias; validacao qualitativa por especialista.
- **RQ1:** 'a local generative AI system was developed for automated event log transformation utilizing Ollama Llama 3.1' (C06_05.txt l.35-37); 'transformed complex data formats into standard event logs, which were then imported into a process mining software, Disco' (C06_05.txt l.47-49).
- **RQ3:** 'The automated processing of the entire dataset was completed in 30.74 s, with a processing rate of 4,194 events per second' (C06_05.txt l.446-447); 'the counts for unique cases and total events matched perfectly' (C06_05.txt l.547-548).
- **RQ4:** 'A limitation of this study is that a direct performance benchmark against other data preparation tools or cloud-based AI solutions has not been established' (C06_05.txt l.629-631); 'sharing organizational data with external services poses serious security and privacy risks' (C06_05.txt l.42-44).
- **Localizador:** C06_05.txt l.16-57 abstract; l.132-175 limitacoes de IA em nuvem; l.279-296 hardware/restricoes; l.340-399 metodologia; l.411-447 datasets e desempenho; l.483-505 transformacao/Disco; l.529-559 validacao e Tabela II; l.629-631 limitacao declarada.

### C06_06 — Leveraging GPT-4o Efficiency for Detecting Rework Anomaly in Business Processes

- **Decisão:** Full text evaluates GPT-4o directly on PM anomaly detection over event-log variants with prompt engineering and baselines -> INCLUDE.
- **Notas/correções:** Full-text review 2026-11-22: CORREÇÃO DE AUTORES — full text lista Mohammad Derakhshan, Paolo Ceravolo, Fatemeh Mohammadi (University of Milan); metadados do cluster traziam apenas Derakhshan M.; Mohammadi F. (omissão de Ceravolo P.). Ano/venue/título confirmados (FLLM 2025; arXiv:2502.06918v1).
- **Tarefa PM / papel LLM:** Anomaly detection (rework anomalies in event-log variants) · Annotator (classifying variants as rework/no-rework); Agent (LangGraph decision to invoke Setup function for variants)
- **Avaliação:** Precision, Recall, Accuracy, F1 (mean of 3 runs per prompt/distribution); false discovery rate (FDR); comparison with LOF, PCA, Isolation Forest, DAGMM and TVPM from Shi et al. [33]
- **RQ1:** 'we developed a GPT-4o-based tool capable of transforming event logs into a structured format and identifying reworked activities within business event logs' (C06_06.txt l.16-20); 'Large Language Models (LLMs) have emerged as a powerful layer that simplifies the interface between users and BPM systems' (l.60-62).
- **RQ3:** '97.94% accuracy with few-shot prompting for the uniform distribution' (l.27-29); 'GPT 4o - Uniform 97% / 9%' accuracy/FDR vs 'DAGMM 81% / 75%' (l.484-494, Table 4); 'zero performance' for zero-shot exponential (l.370-375, Table 3).
- **RQ4:** 'A primary limitation is the API’s token limit, which restricts the amount of data ... that can be entered in a single prompt' (l.500-509); 'performance declined under an exponential distribution' (l.436-442).
- **Localizador:** C06_06.txt l.14-32 abstract/results; l.209-231 methodology; l.234-262 dataset (Fig.1); l.265-323 LangChain workflow (Fig.2-3); l.327-352 Table 2 prompts; l.385-414 Table 3 metrics; l.484-499 Table 4 baselines; l.500-509 limitations; l.512-544 future work

### C06_07 — CSV-PM-LLM-Parsing: Automatic Ingestion of CSV Event Logs for Process Mining using LLMs

- **Decisão:** Artigo demo apresenta biblioteca Python baseada em LLM aplicada a ingestao de logs de eventos para PM; full text confirma uso de LLM para preparacao de dados de PM; INCLUDE.
- **Notas/correções:** Full-text review 2026-11-22: metadados conferem (Berti & van der Aalst, 2024, CEUR Workshop Proceedings vol.3758 pp.131-135). As palavras-chave do paper (object-centric anomaly detection etc.) destoam do conteudo real, que e parsing de CSV via LLM. TAXONOMY RESOLVED: 'energy/sustainability cost of LLM use' como desafio aberto sem slot na taxonomia (campo livre de desafios); sem gap estrutural adicional. [adopted: Cost/Latency-constrained]
- **Tarefa PM / papel LLM:** Extracao/enriquecimento de logs de eventos - ingestao automatica de CSV: identificacao de separador e caractere de aspas, selecao das colunas case ID/atividade/timestamp e deteccao do formato de timestamp. · Annotator - LLM compativel com a API OpenAI sugere parametros de parsing e papeis das colunas em JSON, sendo reexecutado com o erro de parsing ate obter saida valida.
- **Avaliação:** Experimentacao inicial qualitativa: LLMs maiores (gpt-4o, Qwen2-72B) 'execute the tasks satisfactorily'; modelo 7B menor competente mas falha em alguns casos; sem metricas quantitativas de acuracia.
- **RQ1:** 'a Python library to automatically transform unstructured event logs contained in CSV files into process mining event logs by using Large Language Models' (C06_07.txt l.11-13).
- **RQ3:** 'larger LLMs (such as gpt-4o and Qwen/Qwen2-72B-Instruct) can execute the tasks satisfactorily, while smaller LLMs ... fail on different test cases' (C06_07.txt l.189-191).
- **RQ4:** 'The proposed approach fails when the timestamp column contains values of mixed types ... a line-by-line parsing needs to be adopted, which is impractical on LLMs' (C06_07.txt l.137-139); 'The energy consumption of LLMs is concerning and poses sustainability challenges' (C06_07.txt l.39-40).
- **Localizador:** C06_07.txt l.10-42 abstract/introducao; l.58-75 Listing 1 prompt; l.78-139 tres modulos; l.142-193 instalacao e experimentos iniciais; l.171-193 datasets e resultados.

### C06_08 — Explainable Object-Centric Anomaly Detection: the Role of Domain Knowledge

- **Decisão:** Full text uses LLMs (GPT-4-Turbo) as domain-knowledge providers over OCEL feature abstractions for explainable anomaly detection -> INCLUDE.
- **Notas/correções:** Full-text review 2026-11-22: metadados confirmados (Berti A.; Jessen U.; van der Aalst W.M.P.; Fahland D., CEUR Workshop Proceedings 3758, 2024, pp.162-168). TAXONOMY GAP: LLM-as-domain-knowledge-provider role (strangeness scoring / lifecycle interpretation) not covered by Tax_Role.
- **Tarefa PM / papel LLM:** Explainable object-centric anomaly detection (OCEL feature/object-level anomalies) · Interpreter (domain-knowledge provider: strangeness scoring of feature values and object lifecycle assessment); Annotator
- **Avaliação:** Qualitative case study: anomaly scores from Isolation Forest and LOF; correlation of feature values with anomaly scores (AF3); LLM outputs rated qualitatively (mixed: useful AF1 insights; AF2 limited by context window; hallucinations/non-determinism)
- **RQ1:** 'Two of the proposed methodologies rely on the provision of domain knowledge, which can also be provided by Large Language Models (LLMs)' (C06_08.txt l.19-21); 'we propose the usage of LLMs as domain knowledge providers given the large amount of process knowledge in their training datasets' (l.317-321).
- **RQ3:** 'Applying LLMs to textual abstractions from our object-centric event log produced mixed results' (l.300-301); 'Inconsistencies across different sessions were noted ... Hallucinations and irrelevant outputs ... also occurred' (l.304-307); 'for some of the use cases, LLMs provided excellent support' (l.327-329).
- **RQ4:** 'The context window of the LLM ... restricted the inclusion of objects’ lifecycles containing many events' (l.302-304); 'Some problems, such as hallucinations and non-determinism, emerged in using LLMs as domain knowledge providers' (l.326-328).
- **Localizador:** C06_08.txt l.48-50 AF1-AF3; l.107-145 Listings 1-2 GPT-4 outputs; l.149-182 method descriptions; l.183-221 Tables 1-2; l.224-294 case study setup/results; l.291-307 LLM limitations; l.310-329 conclusion

### C06_09 — xSemAD: Explainable Semantic Anomaly Detection in Event Logs Using Sequence-to-Sequence Models

- **Decisão:** Full text aplica um modelo de linguagem pre-treinado fine-tuned (FLAN-T5) a deteccao semantica de anomalias em PM, com explicacoes em nivel de restricao e extensa avaliacao comparativa; INCLUDE.
- **Notas/correções:** Full-text review 2026-11-22: metadados conferem (Busch, Kampik, Leopold; 2024; LNCS 14940 pp.309-327). Relevancia LLM: usa modelo de linguagem pre-treinado fine-tuned FLAN-T5-small (o proprio artigo lista 'large language model' nas palavras-chave), e nao um LLM conversacional - limítrofe, mas dentro do escopo LLM+PM. Este artigo e a fonte do baseline xSemAD usado em C06_01. TAXONOMY RESOLVED: 'semantic anomaly detection (distincao raridade vs. indesejabilidade)' e 'constraint-level explainability / restricoes DECLARE como artefato' - valores mais proximos: Anomaly Detection e Process Models/Auditable. [adopted: Rule/SOP-grounded; Normative Rules/Declarative Constraints]
- **Tarefa PM / papel LLM:** Deteccao semantica de anomalias em logs de eventos nos niveis de traco, evento e restricao; geracao de restricoes DECLARE a partir de repositorio de modelos (descoberta declarativa) para explicar comportamento indesejado. · Hypothesis Generator - modelo seq2seq FLAN-T5 fine-tuned (events2constraints) gera restricoes declarativas candidatas a partir de rotulos de atividades; a restricao violada anota a anomalia.
- **Avaliação:** Precision, recall e F1 das restricoes geradas vs. ground truth (EvF e 11 tipos especificos); calibracao do limiar teta; tempo de treino 13.620,1 min (~227 h) e inferencia 3,60 s; robustez em rotulos nunca vistos.
- **RQ1:** 'we propose a novel semantic anomaly detection technique that builds on a sequence-to-sequence (seq2seq) model' (C06_09.txt l.63-64); 'go beyond pure identification and provides extended explanations' (C06_09.txt l.25-26).
- **RQ3:** 'xSemAD significantly outperforms the other methods, achieving the highest precision (0.63), recall (0.78), and F1 scores (0.67)' (C06_09.txt l.526-528); 'xSemAD requires a significantly longer training time of 13620.1 minutes (approximately 227 hours)' (C06_09.txt l.638-640).
- **RQ4:** 'One potential limitation is the dependency on the quality and comprehensiveness of the process model repository used for fine-tuning' (C06_09.txt l.729-731); 'the computational cost associated with training the model' (C06_09.txt l.733-734).
- **Localizador:** C06_09.txt l.18-35 abstract; l.62-75 abordagem; l.148-190 fase de treino; l.253-324 fase de deteccao; l.337-371 dataset SAP-SAM; l.390-409 baselines; l.468-476 metricas; l.486-582 resultados/Tabela 1; l.583-631 teste com rotulos nao vistos/Tabela 2; l.632-646 tempo de computacao/Tabela 3; l.658-668 caso BPI 2020/Tabela 4; l.729-751 limitacoes.

## Excluídos por indisponibilidade de full text

| ID | Ordem | Título | Motivo |
|---|---:|---|---|
| C06_10 | 3 | MALL: A Mamba-Based Autoencoder Enhanced by an LLM for Multi-Perspective Business Process Anomaly Detection | Full text unavailable |
| C06_11 | 5 | Towards Agentic AI for Event Log Data Quality Assessment | Full text unavailable |
| C06_12 | 11 | ProM-Ex: An Explainable Framework for Anomaly Detection in Process Mining Using Large Language Models | Full text unavailable |

## Evidências para as RQs

### RQ1 — casos de uso documentados

- **C06_01:** 'we propose an approach for detecting undesired process behavior that requires neither a dedicated process model nor resource-intensive fine-tuning' (C06_01.txt l.75-77); 'we use Retrieval Augmented Generation (RAG)' (C06_01.txt l.77-78).
- **C06_02:** 'A retrieval-grounded LLM extracts tasks, actors, and inter-unit messages to compile a cross-organizational Petri net' (C06_02.txt l.15-19); 'the retrieved set defines an evidence set E that bounds the LLM context' (l.100-104).
- **C06_03:** 'PMAx, an autonomous agentic framework that functions as a virtual process analyst' (C06_03.txt l.31-32); 'enabling business users to interact with process data through natural language' (C06_03.txt l.25-26).
- **C06_04:** 'we employed large language models (LLMs) for root cause analysis and process optimization recommendations' (C06_04.txt l.22-23); 'we transformed abstracted process information and queries relevant to process anomaly analysis into prompts and submitted them to LLMs' (l.970-974).
- **C06_05:** 'a local generative AI system was developed for automated event log transformation utilizing Ollama Llama 3.1' (C06_05.txt l.35-37); 'transformed complex data formats into standard event logs, which were then imported into a process mining software, Disco' (C06_05.txt l.47-49).
- **C06_06:** 'we developed a GPT-4o-based tool capable of transforming event logs into a structured format and identifying reworked activities within business event logs' (C06_06.txt l.16-20); 'Large Language Models (LLMs) have emerged as a powerful layer that simplifies the interface between users and BPM systems' (l.60-62).
- **C06_07:** 'a Python library to automatically transform unstructured event logs contained in CSV files into process mining event logs by using Large Language Models' (C06_07.txt l.11-13).
- **C06_08:** 'Two of the proposed methodologies rely on the provision of domain knowledge, which can also be provided by Large Language Models (LLMs)' (C06_08.txt l.19-21); 'we propose the usage of LLMs as domain knowledge providers given the large amount of process knowledge in their training datasets' (l.317-321).
- **C06_09:** 'we propose a novel semantic anomaly detection technique that builds on a sequence-to-sequence (seq2seq) model' (C06_09.txt l.63-64); 'go beyond pure identification and provides extended explanations' (C06_09.txt l.25-26).

### RQ2 — taxonomia observada em C06

| Dimensão | Valores observados |
|---|---|
| Task | Anomaly Detection, Conformance, Discovery, Log Extraction/Enrichment, Performance, Querying, Recommendation, Reporting |
| Role | Agent, Annotator, Code Generator, Hypothesis Generator, Interface, Interpreter, Report Writer |
| Grounding | Artifact-grounded, Auditable, Code-verified, Human-verified, Rule/SOP-grounded, Self-correcting |
| Deployment | Auditable/Compliant, Cloud/API, Cost/Latency-constrained, Enterprise, High-stakes, Local/Private, Open-source, Privacy/Data-sovereign, Prototype |
| Evaluation | Benchmark, Case Study, Examples, Expert Review, PM Metrics |
| Architecture | Abstraction-based, Fine-tuning, Human-in-the-loop, Multi-agent, NL→Code, Prompt-only, RAG, Tool-augmented |
| Artifact | DFGs, Event Logs, Metadata, Normative Rules/Declarative Constraints, OCEL, Process Models, Reports, Variants, Visualizations |

**Gaps de vocabulário sinalizados:**

- TAXONOMY RESOLVED: 'energy/sustainability cost of LLM use' como desafio aberto sem slot na taxonomia (campo livre de desafios) [adopted: Cost/Latency-constrained]
- TAXONOMY RESOLVED: 'graceful degradation from AI to rule-based processing plus manual confirmation' (mais proximo: Architecture Tool-augmented/Human-in-the-loop [adopted: Privacy/Data-sovereign]
- TAXONOMY RESOLVED: 'semantic anomaly detection (distincao raridade vs. indesejabilidade)' e 'constraint-level explainability / restricoes DECLARE como artefato' - valores mais proximos: Anomaly Detection e Process Models/Auditable. [adopted: Rule/SOP-grounded; Normative Rules/Declarative Constraints]
- 'static verification / sandboxed whitelisted code execution' como mecanismo de grounding (mais proximo: Code-verified
- LLM-as-domain-knowledge-provider role (strangeness scoring / lifecycle interpretation) not covered by Tax_Role.
- TAXONOMY RESOLVED: SOP/rule-based domain-knowledge grounding (normative rules as grounding source not covered by Tax_Grounding). [adopted: Rule/SOP-grounded; Normative Rules/Declarative Constraints]

### RQ3 — avaliação, métricas e benchmarks

- **C06_01:** 'Our approach achieves a relatively high F1-score for all deviation pattern types and conforming traces across all used event logs' (C06_01.txt l.600-602); 'Training of xSemAD took 227 hours ... In contrast, our approach only required 1.30 hours' (C06_01.txt l.708-710).
- **C06_02:** 'higher Fitness and Precision across sectors' (l.268-270, Table 2); 'Full (Norm. + Disamb + Checks) 0.92 / 0.90' Accuracy/Macro-F1 (l.365-371, Table 3); 'Missing ... 0.94 ... Condition ... 0.82' F1 (l.382-388, Table 4).
- **C06_03:** 'In all scenarios, the Engineer Node successfully synthesized executable Python code, which we manually verified for technical correctness' (C06_03.txt l.341-343); 'they provided accurate data-grounded insights that directly addressed the imposed questions' (C06_03.txt l.343-345).
- **C06_04:** 'E-Heuristic Miner ... 11 (100%) ... 782 (100%)' vs One-Class SVM '2 (18.18%)' (l.926-934, Table 9); 'Fitness 0.911 / Precision 0.989' for E-Heuristic Miner (l.742-749, Table 6).
- **C06_05:** 'The automated processing of the entire dataset was completed in 30.74 s, with a processing rate of 4,194 events per second' (C06_05.txt l.446-447); 'the counts for unique cases and total events matched perfectly' (C06_05.txt l.547-548).
- **C06_06:** '97.94% accuracy with few-shot prompting for the uniform distribution' (l.27-29); 'GPT 4o - Uniform 97% / 9%' accuracy/FDR vs 'DAGMM 81% / 75%' (l.484-494, Table 4); 'zero performance' for zero-shot exponential (l.370-375, Table 3).
- **C06_07:** 'larger LLMs (such as gpt-4o and Qwen/Qwen2-72B-Instruct) can execute the tasks satisfactorily, while smaller LLMs ... fail on different test cases' (C06_07.txt l.189-191).
- **C06_08:** 'Applying LLMs to textual abstractions from our object-centric event log produced mixed results' (l.300-301); 'Inconsistencies across different sessions were noted ... Hallucinations and irrelevant outputs ... also occurred' (l.304-307); 'for some of the use cases, LLMs provided excellent support' (l.327-329).
- **C06_09:** 'xSemAD significantly outperforms the other methods, achieving the highest precision (0.63), recall (0.78), and F1 scores (0.67)' (C06_09.txt l.526-528); 'xSemAD requires a significantly longer training time of 13620.1 minutes (approximately 227 hours)' (C06_09.txt l.638-640).

### RQ4 — desafios em aberto

- **C06_01:** 'swaps are not accurately detected by our approach, potentially because re-ordered activities are hard to detect for LLMs' (C06_01.txt l.812-813); 'the inference time of our approach per event log is relatively long, possibly decreasing practical applicability' (C06_01.txt l.827-828).
- **C06_02:** 'performance can still be affected when plan clauses are highly implicit or when retrieval misses key evidence' (l.440-443); 'our current evaluation uses centralized processing for controlled analysis' (l.443-445).
- **C06_03:** 'LLMs may hallucinate metrics or fabricate algorithmic outcomes' (C06_03.txt l.79-81); 'executing unverified generated scripts poses severe security risks' (C06_03.txt l.88-90); 'sending large, sensitive logs to external AI services raises serious data-privacy concerns' (C06_03.txt l.30-31).
- **C06_04:** 'LLM-generated recommendations still require validation through domain experts due to potential limitations such as domain-specific knowledge gaps and context understanding' (l.1075-1084); 'the privacy of domain knowledge restricts their extensive application within LLMs' (l.1170-1172).
- **C06_05:** 'A limitation of this study is that a direct performance benchmark against other data preparation tools or cloud-based AI solutions has not been established' (C06_05.txt l.629-631); 'sharing organizational data with external services poses serious security and privacy risks' (C06_05.txt l.42-44).
- **C06_06:** 'A primary limitation is the API’s token limit, which restricts the amount of data ... that can be entered in a single prompt' (l.500-509); 'performance declined under an exponential distribution' (l.436-442).
- **C06_07:** 'The proposed approach fails when the timestamp column contains values of mixed types ... a line-by-line parsing needs to be adopted, which is impractical on LLMs' (C06_07.txt l.137-139); 'The energy consumption of LLMs is concerning and poses sustainability challenges' (C06_07.txt l.39-40).
- **C06_08:** 'The context window of the LLM ... restricted the inclusion of objects’ lifecycles containing many events' (l.302-304); 'Some problems, such as hallucinations and non-determinism, emerged in using LLMs as domain knowledge providers' (l.326-328).
- **C06_09:** 'One potential limitation is the dependency on the quality and comprehensiveness of the process model repository used for fine-tuning' (C06_09.txt l.729-731); 'the computational cost associated with training the model' (C06_09.txt l.733-734).

## Manifesto de figuras (C06)

- Diretório: `figures/C06_<ID>/` com PNGs extraídos por `pdfimages -png`.
- Status padrão: `caption-only`; nenhuma figura foi interpretada por visão.

| ID | Figuras/Tabelas | Status |
|---|---|:--:|
| C06_01 | Fig.1 p.4 visao geral offline/online; Fig.2 p.6-7 template de prompt; Fig.3 p.7 saida parseada; Table 1 p.8 estatisticas dos logs; Table 2 p.12 precision/recall/F1; Table 3 p.13 desvio-padrao; Table 4 p.14 tempos; Table 5 p.15 tracos BPI 2019. | caption-only |
| C06_02 | Fig.1 p.2 three-stage pipeline (plan->Petri net; EOL->event log; conformance/diagnosis); Fig.2 p.5 heatmap of per-category F1; Tables 1-5 p.5-6 dataset/discovery/disambiguation/deviation/sample report | caption-only |
| C06_03 | Fig.1 p.2 visao da arquitetura; Fig.2(a) p.4 sintese de codigo em tempo real; Fig.2(b) p.4 trecho do relatorio gerado; Listing 1 p.6-7 regras de API do Engineer. | caption-only |
| C06_04 | Fig.1 p.3 evolution of discovery algorithms; Fig.2 p.9 SOP of account-opening process; Fig.5 p.12 E-Heuristic Miner model with deviation paths; Fig.6 p.14 personnel factors; Tables 6-9 p.13-18 quality/deviation/baselines; Table 12 p.21 GPT-4.5 suggestions | caption-only |
| C06_05 | Fig.1 p.2 framework de PM; Fig.2 p.2 formato de registro de evento; Fig.3 p.4 arquitetura do pipeline; Fig.9 p.8 estatisticas experimentais; Figs.13-14 p.10 padroes de frequencia/tempo do Fuzzy Miner; Table I p.4 exemplo XES; Table II p.9 validacao de integridade. | caption-only |
| C06_06 | Fig.1 p.5 anomaly distributions (normal, uniform, exponential); Fig.2 p.7 anomaly detection workflow; Fig.3 p.9 LangGraph state graph; Tables 2-4 p.7-11 prompts/performance/baselines | caption-only |
| C06_08 | Fig.1 p.1 outline (AF1/AF2 marked DK); Fig.2 p.9 maintenance contracts vs invoices interaction; Listings 1-2 p.2 GPT-4 anomalies; Tables 1-2 p.3 anomaly scores / feature correlations | caption-only |
| C06_09 | Fig.1 p.2 tracos anomalos de emprestimo; Fig.2 p.4 visao geral do xSemAD; Fig.3 p.10 precision/recall/F1 por teta; Table 1 p.12 comparacao de desempenho; Table 2 p.13 resultados em dados nao vistos; Table 3 p.13 tempos de treino/inferencia; Table 4 p.14 anomalias BPI 2020. | caption-only |
