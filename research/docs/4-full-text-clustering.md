# Agrupamento Semântico para a Triagem de Full Text (etapa 16)

> Documento complementar a [`2-PRISMA_next_steps.md`](2-PRISMA_next_steps.md) e a
> [`3-screening-decisions.md`](3-screening-decisions.md).
> Registra **como** os 131 registros foram agrupados por proximidade semântica,
> com que campo, por que algoritmo, e o que o agrupamento **não** resolve.
> É um artefato histórico de organização da leitura; o desfecho da triagem está
> em [`5-full-text-triage.md`](5-full-text-triage.md).
>
> **Data do agrupamento:** 2026-09-28 · **N:** 131 registros (84 aprovados +
> 47 indecisos) · **Grupos:** 8 · **Triagem:** 2026-11-22

---

## 1. Para que serve

A triagem de título/resumo (etapa 14) fechou com 84 aprovados, 47 indecisos e
69 rejeitados. Na etapa 17, os 98 PDFs disponíveis entre aprovados e indecisos
foram lidos por completo; os 33 restantes foram excluídos por ausência de PDF.

Ler 131 PDFs na ordem da planilha é caro, porque o arquivo de entrada está em
ordem alfabética de título e o mesmo tema fica pulverizado: entre os 131, os
papers de predição/monitoramento ocupam as linhas 5, 12, 13, 32, 35, 50, 61, 66
e 89. A leitura vai e volta entre assuntos sem critério. O agrupamento da etapa
16 transforma a planilha em **8 filas de leitura**: dentro de cada grupo, os
papers com a mesma tarefa de PM e o mesmo tipo de artefato ficam juntos.

O agrupamento **não é** a taxonomia do survey. Ele:

- **não exclui nada** — os 131 entram, os 69 rejeitados nem são lidos;
- **não decide elegibilidade** — nenhuma linha ganha ou perde status;
- **não é a RQ2** — os grupos são recortes de leitura, e a taxonomia sai da
  extração de dados (etapa 18), quando cada estudo tiver sido lido.

Script: `research/scripts/s16_cluster_full_text_candidates.py`
Saídas: `research/results/16_clusters/`

## 2. Material de entrada

Leitura de `15_finais/`:

| Arquivo | n | Papel no agrupamento |
|---|---:|---|
| `01_approved_full_text.csv` | 84 | triagem de full text (ler o PDF) |
| `02_undecided.csv` | 47 | segunda triagem de título/resumo |
| `03_rejected.csv` | 69 | **fora** — excluído na etapa 14 |

Os dois primeiros são concatenados em um único conjunto: o que interessa ao
agrupamento é a proximidade de conteúdo, não o desfecho da triagem. A coluna
`Screening Decision` é preservada e aparece no relatório e na folha de leitura,
para dar em cada grupo a contagem de aprovados × indecisos.

## 3. Qual campo alimenta o agrupamento

Embeddings de **`Title` + `Keywords` + `Abstract`** (131/131, 114/131 e 131/131
registros preenchidos). Quando `Abstract` estivesse vazio, o script cairia para
`Abstract from PDF` e depois `PDF Abstract`; nesta execução os 131 vieram de
`Abstract`, e a coluna de origem de cada registro fica em `Text Source`.

O que ficou **de fora**, e por quê:

| Campo | Por que não entra |
|---|---|
| `Publication Title` (venue) | metadado bibliográfico, não tema. Agruparia por conferência: 28 LNBI, 17 arXiv, 15 CEUR, 10 LNCS — 70 dos 131 (53%) em quatro venues. |
| `Reason`, `Semantic Reason`, `Process Mining Score`, `Semantic Score` | **Circular.** São derivados do mesmo texto pelas etapas 10–12. Incluí-los faria o grupo herdar o julgamento da triagem anterior em vez do conteúdo do artigo. |
| `OpenAlex Concepts` | Coluna vazia em 131/131 registros. |
| `Publication Year`, `Document Type`, `Source Databases` | Metadados de periódico e de coleta, não de conteúdo. |
| `PDF Path` / colunas `PDF *` | 38 registros têm caminho, mas **os arquivos não existem em disco** (`research/articles/baseline/` está vazio; ver "O que ainda falta" em `2-PRISMA_next_steps.md`). O agrupamento roda sobre metadados, não sobre o texto completo. |

Essa última linha é a limitação mais relevante do método: o agrupamento refleja
o que o **abstract** diz, não o que o artigo faz. Quando os PDFs forem
recuperados, o `Cluster ID` permite re-agrupar sobre o texto completo e comparar
as duas partições — a infraestrutura já está pronta para isso.

## 4. Por que KMeans sobre PCA(5)

O corpus é homogêneo por construção: 131 artigos que combinam LLM e process
mining. No espaço de embeddings original (384 dim, `all-MiniLM-L6-v2`) **não há
estrutura** — a similaridade de cosseno entre dois artigos qualquer fica em
torno de 0,53, e a silhueta de qualquer algoritmo fica em torno de 0,07. O
primeiro componente principal do PCA é justamente "isto é um artigo de LLM ×
process mining", e ele sozinho comanda o resto do espaço.

Nove algoritmos foram medidos nos 131 registros, a k=8:

| algoritmo | k efetivo | maior grupo | menor grupo | estabilidade (ARI, 10 seeds) |
|---|---:|---:|---:|---:|
| **KMeans sobre PCA(5)** | 8 | **28** | 5 | **0,73** |
| KMeans esferico (sem PCA) | 8 | 28 | 9 | 0,28 |
| Agglomerativo ward + PCA(5) | 8 | 32 | 6 | — |
| Agglomerativo average + cosseno | 8 | **122** | 1 | — |
| HDBScan (bruto) | 2 | 91 | 5 | — |
| HDBScan sobre PCA(5) | 2 | 119 | 5 | — |
| Spectral clustering (kNN) | 8 | 31 | 7 | — |
| GMM sobre PCA(5) | 8 | 26 | 4 | — |
| Louvain no grafo kNN | 5 | 39 | 11 | — |

Leitura da tabela:

- **A redução por PCA é o passo decisivo.** Sem ela, todo algoritmo devolve um
  bloco com ~120 artigos e um punhado de outliers — inútil como fila de leitura.
  Com PCA(5), a mesma estrutura que estava "diluída" nas 384 dimensões aparece
  como eixos ortogonais, e o KMeans os aproveita.
- **Agglomerativo com cosseno encadeia** (122 dos 131 num grupo só): o linkage
  average em espaço de alta dimensão cola os outliers uns aos outros. Com ward
  sobre PCA o resultado é aceitável, mas sem ganho sobre o KMeans.
- **HDBScan não serve aqui**: não há estrutura de densidade. Ele encontra 2
  grupos, um deles com 91 a 119 artigos — exatamente o bloco genérico que se
  queria evitar. Um algoritmo de densidade que devolve "tudo junto" está
  descrevendo o corpus, não os temas.
- **Spectral e GMM empatam com o KMeans** em qualidade e Stability, mas são mais
  lentos, mais frágeis a hiper-parâmetros (`n_neighbors`, `covariance_type`) e
  exigem k do mesmo jeito. Louvain é a única opção sem k, mas produz 5 grupos com
  um deles de 39 e depende da escolha do grafo kNN.
- **Estabilidade e balanceamento** desempataram: PCA(5)+KMeans mantém ARI 0,73
  entre seeds e nenhum grupo passa de 28 (lote de leitura confortável), enquanto
  o KMeans sem PCA oscila (ARI 0,28).

### Número de grupos (k = 8, fixo)

`k` é fixo, não escolhido por silhueta. O sweep completo (`k` de 4 a 12 × PCA de
3, 5, 8, 12 e 20, 45 combinações) está no `16_cluster_report.json`; o que ele
mostra é que **escolher k pelo maior valor de silhueta não serve para esta
tarefa**: os melhores valores são de k baixo com PCA(3) (0,3207 em k=4, com 45
artigos num grupo só) ou de k alto com grupos minúsculos. Silhueta otimiza
separação geométrica, não organização de leitura.

Vale registrar o custo dessa escolha: a configuração usada tem silhueta
**0,233**, abaixo de 0,3207 do melhor ponto do sweep. A partição escolhida é
deliberadamente *pior* em separação geométrica e melhor em uso — 8 grupos de 5 a
28 documentos, nenhum lote de 45, nenhum de 1. Quem for comparar este
agrupamento com outro método por silhueta estará comparando outra coisa.

k=8 dá lotes de 5 a 28 documentos (mediana 16) para 131 registros, e foi a
configuração em que os oito grupos saíram nomeáveis por termos representativos —
critério mais próximo do uso pretendido do que a silhueta.

## 5. Rótulo dos grupos

Sem LLM e sem taxonomia prévia (não há API de modelo configurada no ambiente).
O rótulo de cada grupo vem de dois elementos calculados no run:

1. **Termos c-TF-IDF** — TF-IDF medido *dentro* do grupo, de modo que o termo
   seja distintivo dele e não apenas frequente no corpus. Com uma stopword list
   que remove o vocabulário do survey (LLM, process, event log, domain,
   knowledge, natural…): são justamente os termos que aparecem em todos os
   documentos que não servem para nomear nenhum.
2. **Título representativo** — o documento mais próximo do centróide do grupo,
   registrado em `representative_title` no relatório.

Com essa configuração, os oito grupos não compartilham nenhum termo no rótulo —
cada nome descreve o seu grupo e só ele.

## 6. Os oito grupos

| grupo | n | aprov. | indec. | anos | termos | representative |
|---|---:|---:|---:|---|---|---|
| **C01** | 28 | 17 | 11 | 2022–2027 | conversational, user, users, prompt, management, performance | *Revolutionizing Process Mining: A Novel Architecture for ChatGPT Integration…* |
| **C02** | 24 | 17 | 7 | 2024–2026 | predictive, monitoring, predictive monitoring, prediction, activity, semantic | *Enhancing next activity prediction in process mining with RAG* |
| **C03** | 22 | 9 | 13 | 2024–2026 | analysis, evaluation, automation, pm4py, strategies, performance | *Bridging the Gap Between Traditional and Object-Centric Process Mining* |
| **C04** | 18 | 11 | 7 | 2023–2026 | learning, modeling, reasoning, logic, explanations, complex | *Re-Thinking Process Mining in the AI-Based Agents Era* |
| **C05** | 14 | 12 | 2 | 2024–2026 | extraction, textual, legal, unstructured, nature, text | *Automated Event Log Generation from Unstructured Text Using Finetuned LLMs* |
| **C06** | 12 | 9 | 3 | 2024–2026 | anomaly, anomaly detection, behavior, centric, object, object centric | *ProM-Ex: An Explainable Framework for Anomaly Detection…* |
| **C07** | 8 | 7 | 1 | 2025–2026 | guidelines, checking medical, textual, normative, algorithms, traces | *LLM-Assisted Conformance Checking for Medical Processes* |
| **C08** | 5 | 2 | 3 | 2025–2026 | python, cpn, automata, security, decision, architecture | *Architecting software monitors for control-flow anomaly detection…* |

Leitura de cada grupo, pelo conteúdo dos títulos:

- **C01 (28) — interfaces conversacionais e NL.** Q&A sobre logs, Text-to-SQL,
  copilotos, prompt engineering, aplicação de LLM a BPMN e a ciclos de vida.
  É o maior grupo e o mais heterogêneo internamente: junta interface de
  usuário, geração de artefato de modelo e benchmark (PM-LLM-Benchmark,
  ProcessTBench). É aqui que a próxima rodada de extração vai precisar de mais
  sub-recortes.
- **C02 (24) — enriquecimento semântico do log e predição.** Next activity
  prediction, next timestamp, previsão de benefícios e, no mesmo fio,
  enriquecimento do log antes da predição: abstração de evento, reconhecimento
  de objeto/atividade, sensores de IoT e multimodalidade. Os dois sub-temas
  compartilham a mesma pergunta — *o LLM melhora o que o algoritmo de PM
  consegue extrair do log?* — e por isso caem juntos, embora devam virar dois
  grupos quando a extração de dados começar.
- **C03 (22) — automação e estudos de caso de domínio.** Aplicações de domínio
  (turismo, saúde, telecom, biblioteca, seguro, licitações) e ferramentas
  (PM4Py.LLM, pm4py-Celonis, CPN-Py). Mistura artigo de ferramenta, estudo de
  caso e revisão sistemática — o grupo que mais vai precisar de triagem manual
  para separar incluído de excluído. Também é onde estão **13 dos 47 indecisos**.
- **C04 (18) — modelagem, raciocínio e explicação.** Geração de modelo de
  processo, constraints declarativos, neuro-símbolico, narrativas de simulação
  (ABM), e a explicação de resultado ("Why are my Pizzas late?").
- **C05 (14) — texto não estruturado → event log.** O mais coeso e o mais
  específico: extração de logs a partir de texto, casos legais, cartas de alta,
  documentos públicos. 12 de 14 aprovados.
- **C06 (12) — detecção de anomalias e comportamento indesejado**, com
  alguma projeção de ingestão e qualidade de log (CSV-PM-LLM-Parsing, event log
  data quality) que pertence mais a C03.
- **C07 (8) — conformidade no domínio médico/saúde.** Todos os 8 combinam guideline
  normativa (ou carta de alta) com verificação de conformidade assistida por LLM.
- **C08 (5) — residual.** Petri nets coloridas, autômatos de comportamento,
  decisão, arquitetura de software. Não é um tema coeso: é o que sobrou quando os
  outros 126 foram separados. Deve ser lido por título, sem esperar um recorte
  temático.

O ano 2027 em C01 vem do próprio corpus: um artigo online-first em *Expert
Systems with Applications*, com `Publication Year` = 2027 na base.

## 7. Colunas acrescentadas

Todas ao final da linha, sem alterar nenhuma das 54 colunas originais:

| coluna | conteúdo |
|---|---|
| `Rank in Cluster` | ordem de leitura dentro do grupo (ano decrescente) |
| `Cluster ID` | `C01`…`C08`, por tamanho decrescente |
| `Cluster Label` | `<n> papers: <termos c-TF-IDF>` |
| `Cluster Top Terms` | os mesmos termos, separados por `; ` |
| `Cluster Size` | documentos no grupo |
| `Nearest Neighbors` | até 3 vizinhos por similaridade de cosseno, no formato `<ano> \| <título> (<sim>)` |
| `PC1`, `PC2` | as duas primeiras coordenadas do PCA, para plotar o mapa (o projeto não tem matplotlib) |
| `Text Source` | de qual coluna veio o texto usado no embedding |

`Nearest Neighbors` é a coluna mais útil na prática: ler um paper puxa os três
mais próximos para o mesmo contexto, e a lista mostra se o recorte faz sentido
antes de gastar tempo com o PDF.

## 8. Saídas

| Arquivo | Conteúdo |
|---|---|
| `16_clustered.csv` | 131 linhas, 63 colunas (54 originais + 9 novas) |
| `clusters/C01_….csv` … `C08_….csv` | uma fila de leitura por grupo; o nome do arquivo vem dos termos do rótulo |
| `16_cluster_report.json` | parâmetros, sweep de 45 combinações, estatísticas por grupo, checagem de integridade |
| `16_cluster_reading_sheet.md` | a folha de leitura: um bloco Markdown por grupo, com a tabela de títulos, ano, decisão e venue |

Reexecutar com outro `--k` ou outro `--model` reescreve os arquivos e **apaga**
as filas do agrupamento anterior, para não deixar duas partições diferentes no
mesmo diretório.

## 9. Checagem de integridade

Mesma lógica da reconciliação da etapa 15 (chave = título normalizado, a mesma
normalização de `s15_aggregate_screening_decisions.py`):

```
entrada=131 · saída=131 · títulos distintos=131 · soma dos grupos=131
ausentes=0 · fora da entrada=0 · duplicados=0
```

Se alguma linha fosse perdida ou duplicada entre as etapas 15 e 16, o número do
PRISMA sairia errado sem ninguém perceber; a checagem impede isso. O resultado
também está em `reconciliation`, no relatório.

## 10. Lições após a triagem

- O agrupamento serviu como fila de leitura, não como taxonomia; a RQ2 saiu da
  codificação dos 98 full texts em `c0X_triage_extraction.csv`.
- **Status final (2026-11-22):** 97 INCLUDE · 34 EXCLUDE (33 sem PDF +
  `C02_01`); a taxonomia RQ2 adotou 14 novos valores em `new.txt`, com 68
  recodificações em 46 papers INCLUDE e 77 gaps remanescentes. Ver
  [`5-full-text-triage.md`](5-full-text-triage.md).
- C01, C03 e C08 eram internamente mistos; a codificação confirmou a
  necessidade de revisão artigo a artigo nesses grupos.
- A sensibilidade a pequenas mudanças de texto continua registrada: a run
  usada está no `timestamp` de `16_cluster_report.json`.
- `k=8` permanece parâmetro de leitura, não verdade substantiva; o sweep está
  no relatório.
- Resultados finais por cluster: ver `5-full-text-triage.md`.

## Reprodução

```bash
# agrupamento padrão (o que gerou os arquivos em results/16_clusters/)
python research/scripts/s16_cluster_full_text_candidates.py

# alternativas, com o sweep de comparação no relatório
python research/scripts/s16_cluster_full_text_candidates.py --k 6
python research/scripts/s16_cluster_full_text_candidates.py --model BAAI/bge-m3
python research/scripts/s16_cluster_full_text_candidates.py --only undecided
python research/scripts/s16_cluster_full_text_candidates.py --no-sweep   # mais rápido
```

Parâmetros: `--input-dir`, `--out-dir`, `--only {all,approved,undecided}`,
`--model`, `--k`, `--pca-components`, `--top-terms`, `--neighbors`, `--seed`,
`--no-sweep`, `--verbose`.

Runtime: ~40 s com GPU (13 s para codificar os 131 documentos, o resto no sweep
de 45 combinações). Depende de `sentence-transformers`, `scikit-learn`,
`pandas` e `numpy`, todos já no ambiente do projeto.
