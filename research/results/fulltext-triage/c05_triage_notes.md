# C05 Full-Text Triage - Notes

Cluster: C05 - extraction, textual, legal, unstructured, nature, text
Focus: Text-to-event-log, event log generation/enrichment from unstructured/textual data
Revisão: 2026-11-22 — full text dos 10 artigos com PDF disponível

## Reading Order (10 artigos com PDF)
1. From Prompt to Process: Event Log Extraction From Relational Databases Using Large Language Models (2026) — C05_13
2. Process mining between the lines: Extracting object-centric event logs from textual data (2026) — C05_11
3. Legal process mining for the analysis of public procurement workflows (2026) — C05_10
4. From Text to Process: Leveraging LLMs to Unveil Italian Lawmaking (2026) — C05_14
5. Event Log Extraction for Process Mining Using Large Language Models (2025) — C05_12
6. Augmenting Public Procurement Event Logs with Large Language Models: a Legal Process Mining Approach (2025) — C05_15
7. Leveraging process mining and event log enrichment in European public procurement analysis: a case study (2025) — C05_16
8. Turning Dialogues Into Event Data: Lessons From GPT-Based Recognition of Nursing Actions (2025) — C05_17
9. From Words to Workflows: Extracting Object-Centric Event Logs from Textual Data (2025) — C05_18
10. Automated Event Log Generation from Unstructured Text Using Finetuned LLMs (2026, arXiv) — C05_19

## Criteria
- Include if: explicitly combines LLMs/foundation models with PM tasks (discovery/conformance/prediction/enhancement/abstraction/log generation).
- Exclude if: no LLM component, only classical NLP, review without experiment, insufficient detail.
- Exclude if: full text unavailable (decisão registrada em 2026-11-22).

## Status
- Concluído em 2026-11-22 — revisão com full text.
- 10 INCLUDE · 4 EXCLUDE por indisponibilidade de PDF.
- Textos: `text/C05_<ID>.txt`. Imagens extraídas: `figures/C05_<ID>/`.
- Evidências visuais: apenas legendas/rótulos da camada de texto; imagens não interpretadas (status `caption-only`).

## Decisões (ordem de leitura)

1. From Prompt to Process (2026) — INCLUDE (C05_13, ordem 1)
   - Motivo: LLM (GPT family e Qwen 2.5 Coder 32B) gera SQL para extrair event logs relacionais; inclui GUI e extensão estatística de C05_12.
   - Correções: autor `van der Werf` acrescentado; removidos `GPT-4.1-nano`/`o3-mini` e a afirmação de "3 domínios" (são 4 bases: P2P sintético, ERP real, BPI2016, UWV); temperatura definida como zero.
   - Evidência: OLS sobre 468 observações; prompt custom +0,666 unidades; Qwen inconsistente em 67,9% (p.20-21).

2. Process mining between the lines (2026) — INCLUDE (C05_11, ordem 2)
   - Motivo: extração de OCEL 2.0 a partir de texto com collector+refiner e gpt-5-mini; quatro variantes heurísticas/generativas.
   - Correções: removidos domínio alemão/Bundesserver e a alegação de "8 horas de anotação"; dados reais são fire status updates da Califórnia e acórdão F.S.M. v. Spain; seis OCELs públicos.
   - Evidência: precision/recall/F1 por evento/objeto e DFG similarity ponderada (p.10-15); OCDFGs qualitativos (Fig. 9-12).

3. Legal process mining for public procurement workflows (2026) — INCLUDE (C05_10, ordem 3)
   - Motivo: GPT-4o extrai eventos/atributos legais de textos GURI e enriquece log ANAC; descoberta e PPM de duração.
   - Correções: 110.542 casos e 609.845 eventos (não 785/609.847); 2.753 eventos VARIANT; sem evidência de "Italian Ministry of Defense"; MAE/RMSE 0,198/0,262 na Tabela 4; validação manual em 100 casos.
   - Evidência: "Performance was evaluated using RMSE and MAE" (p.7); heterogeneidade textual exige validação de especialistas (p.5).

4. From Text to Process: Italian Lawmaking (2026) — INCLUDE (C05_14, ordem 4)
   - Motivo: Gemini 2.5 Flash/1.5 Pro extrai eventos de textos legislativos; 5.208 leis; descoberta com Disco.
   - Correções: acrescentada comparação interna Senado vs Câmara; conformance checking registrado como trabalho futuro; observada contradição no texto entre resolução de minutos e granularidade em dias.
   - Evidência: leis ordinárias 9,6 meses vs conversões de decreto 54 dias (p.11); cada evento ligado ao chunk original (p.7).

5. Event Log Extraction for PM Using LLMs (2025) — INCLUDE (C05_12, ordem 5)
   - Motivo: versão de conferência precursora de C05_13; NL→SQL com PMC1-3.
   - Correções: quatro modelos OpenAI (3.5-turbo, 4, 4-turbo, 4o); sem baseline rule-based; temperatura zero; BPI2016 é contact center, não P2P.
   - Evidência: 84 casos executados 3 vezes; melhor resultado 68,3% (172/252 execuções) (p.9-16).

6. Augmenting Public Procurement Event Logs (2025; publicado 2026-03-02) — INCLUDE (C05_15, ordem 6)
   - Motivo: GPT-4o extrai evento "Administrative decision" de avisos TED; validação por dois especialistas jurídicos.
   - Correções: 3.505 documentos com datas; 2.959 entradas brutas → 1.015 após limpeza; sem baseline externo; texto oscila entre "five main events" e "6 events".
   - Evidência: 71,9% correto e ~10% erro em 121 entradas avaliadas (p.5-6).

7. Leveraging PM and Event Log Enrichment in European Procurement (2025) — INCLUDE (C05_16, ordem 7)
   - Motivo: GPT-4 extrai BID-OPENING em 5 idiomas; 99.637 casos TED; descoberta/análise de variantes com Disco.
   - Correções: ano corrigido para 2025; comparação com regex é narrativa, não experimento numérico; erros ocasionais de API e ~4h de extração manual registrados.
   - Evidência: rótulos manuais por idioma; média/mediana/DP de duração (p.5-7).

8. Turning Dialogues Into Event Data (2025) — INCLUDE (C05_17, ordem 8)
   - Motivo: GPT-4o/4o-mini classifica conversas de enfermagem em NIC e gera logs; descoberta com Disco; revisão por 3 especialistas.
   - Correções: contradição interna entre Tabela 2 (gpt-4o-mini) e limitação declarada ("only GPT-4o"); acordo entre especialistas é contagem descritiva, sem kappa; transcrições são confidenciais (código/resultados no GitHub).
   - Evidência: 3.861 snippets em 3 execuções, 3.271 idênticos (p.3-4); privacidade e estabilidade de prompt após atualizações (p.7-9).

9. From Words to Workflows (2025) — INCLUDE (C05_18, ordem 9) [re-triado de indeciso]
   - Motivo: extração de OCEL 2.0 a partir de texto com gpt-4o-mini; quatro variantes; GEN-HEU melhor.
   - Correções: LLM também gera os textos sintéticos de avaliação; file-search/RAG e até 5 iterações; operação não supervisionada.
   - Evidência: P/R/F1 em seis OCELs públicos com ground truth (p.5-6).

10. Automated Event Log Generation from Unstructured Text Using Finetuned LLMs (2026, arXiv) — INCLUDE (C05_19, ordem 10) [re-triado de indeciso]
   - Motivo: LoRA rank 16 em Llama3.1-8B, Ministral-8B e Qwen2.5-7B para texto→XES; avaliação em nível de traço e de modelo de processo.
   - Correções: PDF disponível — `PDF_Status = FOUND`; removidas todas as anotações "sem PDF local"; preprint com "Manuscript submitted to ACM" e DOI placeholder; métricas reais (Levenshtein, Kendall's Tau, fitness/precision/F1, hallucination rate); scripts e amostras disponíveis.
   - Evidência: 60 textos sintéticos avaliados por 2 anotadores com Cohen's kappa (p.6); sobreajuste à distribuição sintética e saída restrita a XES (p.11-12).

## Excluídos por indisponibilidade de full text
- C05_20 — A Local LLM Based Pipeline for Fusing Textual Error Reports and Event Logs for Process Mining (`pdf_inventory.csv:94`).
- C05_21 — LLM-Driven Event Log Generation from Forensic Cases: A Comparative Study of ChatGPT, Claude, and Gemini (`pdf_inventory.csv:96`).
- C05_22 — Zero-Shot Approaches for the Extraction of Event Logs from Medical Notes (`pdf_inventory.csv:98`).
- C05_23 — Social Network Mining from Natural Language Text and Event Logs for Compliance Deviation Detection (`pdf_inventory.csv:99`).

Todos: `EXCLUDE` — `Full text unavailable`, decisão de 2026-11-22.

## Evidências para as RQs (full text)

### RQ1 — evolução e casos de uso
- 2024-2025: extração de logs a partir de bancos relacionais via NL→SQL (C05_12) e de texto não estruturado para OCEL (C05_18).
- 2025-2026: deslocamento para enriquecimento de logs em domínios regulados — licitações italianas/europeias (C05_10, C05_15, C05_16), texto legislativo (C05_14) e conversas clínicas (C05_17).
- 2026: fine-tuning aparece como nova via — "none of the contributions... have used SFT of LLMs for downstream PM tasks" (C05_19, p.3).
- Citações-chave: "applicability of LLMs in assisting the event log extraction" (C05_12, p.4); "constructing structured event logs from unstructured legal texts" (C05_14, p.4).

### RQ2 — taxonomia observada em C05
| Dimensão | Valores observados em C05 |
|---|---|
| Task | Log Extraction/Enrichment (todos), Discovery, Performance, Prediction, Conformance |
| Role | Annotator dominante; Interpreter; Query Generator / Code Generator em C05_12/C05_13 |
| Grounding | Artifact-grounded (todos), Human-verified (C05_10, C05_14-17, C05_19), Code-verified (C05_11-13), Self-correcting (C05_11), Auditable (rastreabilidade) |
| Deployment | Prototype (todos), Cloud/API, Open-source (C05_11, C05_17, C05_18, C05_19), Local/Private (C05_19), High-stakes (C05_10, C05_15-17), Auditable/Compliant (C05_16) |
| Evaluation | Benchmark, Case Study, Expert Review, PM Metrics, Text Quality, Examples |
| Architecture | Prompt-only, NL→SQL, Abstraction-based, Tool-augmented, RAG (C05_18), Human-in-the-loop, Fine-tuning (C05_19) |
| Artifact | Event Logs, OCEL, Metadata, Variants, DFGs, Process Models, Visualizations |

- Ajustes aplicados em `new.txt`: `Log Extraction/Enrichment` em Task; `Fine-tuning` em Architecture; `Hman-in-the-loop` → `Human-in-the-loop`.
- Regra para `Auditable`: usar em Grounding quando há rastreabilidade ao artefato/texto original; usar `Auditable/Compliant` em Deployment apenas em contexto regulatório — evitar dupla contagem.

### RQ3 — avaliação, métricas e benchmarks
- Benchmarks/datasets: BPI2016, UWV, P2P sintético e ERP real (C05_12/13); seis OCELs públicos (C05_11/18); ANAC/GURI e TED (C05_10/15/16); Normattiva (C05_14); 27 visitas de enfermagem (C05_17); Road Traffic Fine Management e Sepsis (C05_19).
- Métricas: PMC1-3 com precision/recall/F1 (C05_12/13); F1 por evento/objeto e DFG similarity (C05_11); MAE/RMSE (C05_10); 71,9% de acerto com revisão de especialistas (C05_15); durações média/mediana/DP (C05_16); consistência entre execuções e escala de 5 pontos (C05_17); Levenshtein, Kendall's Tau, fitness/precision/F1 e taxas de alucinação (C05_19).
- Lacunas: C05_14 não reporta precisão/recall/F1 da extração; C05_15 ainda não calcula agreement entre anotadores; C05_17 usa contagens descritivas, sem kappa; C05_18 e C05_19 dependem fortemente de dados sintéticos.

### RQ4 — desafios em aberto
- Não-determinismo e necessidade de verificação: C05_12/13 recomendam dupla-checagem por especialista; C05_15 exige revisão humana; C05_16 registra erros ocasionais de API.
- Fragilidade de prompt/esquema: recalibração ao trocar de LLM (C05_13); limites de prompt (C05_12/13, C05_14); ANSI/SQL injection e análise de privacidade de esquemas (C05_13).
- Privacidade e contexto sensível: transcrições de enfermagem (C05_17); documentos legais e decisões administrativas (C05_10, C05_14-16).
- Qualidade de dados e sintético→real: ruído em fire updates e acórdãos (C05_11); texto sintético pode não refletir problemas reais (C05_18); sobreajuste à distribuição sintética e saída apenas XES, sem OCEL (C05_19).
- Escala e adoção: dependência de API/custo (C05_11), ~4h de extração manual (C05_16), dataset não público (C05_14), POC limitado a autoridades regionais (C05_15).

## Manifesto de figuras (C05)
Legend extraídas da camada de texto; PNGs em `figures/C05_<ID>/`. Todas as figuras estão com `Figure_Evidence_Status = caption-only` — não houve interpretação visual das imagens.

- C05_10: Fig.2 p.5 pipeline; Fig.3 p.6 refinamento de prompt; Fig.4 p.7 PPM; Fig.6 p.8 descoberta; Fig.7 p.9 durações; Fig.8 p.10 limiares; Tabela 4 p.9.
- C05_11: Fig.2-4 p.5-6 abordagem/variantes/framework; Fig.5 p.8 extrator heurístico; Fig.6 p.10 extrator generativo; Fig.7 p.13 F1; Fig.8 p.15 DFG similarity; Fig.9-12 p.17-18 OCDFGs.
- C05_12: Fig.1 p.5 visão geral; Fig.2-5 p.12-15 F1 por base; Tabelas 1-4.
- C05_13: Fig.1 p.5 visão geral; Fig.2-9 p.12-20 F1 por base/modelo; Fig.10-12 p.24-25 GUI; Fig.13 p.26 modelos descobertos; Tabelas 1-5.
- C05_14: Fig.1 p.6 pipeline; Fig.2 p.8 processo exemplo; Fig.3 p.10 frequências; Fig.4 p.12 mapas Disco; Fig.5 p.13 mapas por câmara; Tabelas 1-5.
- C05_15: Fig.1 l.136 framework; Fig.2 l.321 diagramas com novo evento (paginação ausente no `.txt`).
- C05_16: Fig.1 p.4 etapas; Fig.2 p.4 exemplos de texto; Fig.3 p.6 refinamento de prompt; Fig.4 p.6 trecho de log; Fig.5 p.7 descoberta; Fig.6 p.8 duração mediana; Fig.7 p.8 processo enriquecido; Fig.8-9 p.9 ANAC; Tabela 1 p.7.
- C05_17: Tabela 2 p.3 estágios; Tabela 4 p.4 avaliação; Fig.1-3 p.5-7 execuções por prompt; Fig.4 p.8 modelo descoberto.
- C05_18: Fig.1 p.3 extração; Fig.2 p.5 avaliação; Fig.3 p.6 F1 global.
- C05_19: Fig.1 p.2 pipeline; Tabela 1 p.3 comparação de métodos; Fig.4 p.8 traços bem formados; Fig.5 p.8 variantes; Fig.6 p.9 métricas de traço; Fig.7 p.11 qualidade do modelo; Fig.8 p.12 F1 held-out; Tabelas 3-5.

Figuras com maior probabilidade de conter evidência não textual: C05_11 Fig.9-12 (OCDFGs), C05_14 Fig.4-5 (mapas Disco), C05_16 Fig.5-9 (descoberta/variantes), C05_17 Fig.4 (modelo), C05_19 Fig.7-8 (qualidade de modelo). Essas devem ser priorizadas se houver revisão por agente com visão.
