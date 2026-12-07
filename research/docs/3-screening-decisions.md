# Triagem de Título/Resumo e Decisão de Inclusão (etapas 14–15)

> Documento complementar a [`2-PRISMA_next_steps.md`](2-PRISMA_next_steps.md).
> Registra **como** a triagem humana dos 200 registros foi feita, qual a escala
> de decisão, como os três arquivos finais foram gerados e como esse desfecho
> alimentou a triagem de full text.
>
> **Data:** 2026-09-28 · **N:** 200 registros · **Desfecho título/resumo:** 84 / 47 / 69 ·
> **Desfecho full text (2026-11-22):** 97 / 34

---

## 1. Por que a triagem é manual

As etapas 10 e 11 aplicam dois critérios **independentes** ao título, às
keywords e ao abstract de cada registro:

- **termos/regex** (etapa 10): interseção de dois vocabulários — Process Mining
  × LLM/IA generativa;
- **semântico** (etapa 11): similaridade de embedding contra 26 frases-tema,
  limiar 0,50.

Os dois discordam em 51 dos 200 registros (25,5%) — 50 *termos sim / semântica
não* e 1 *termos não / semântica sim*. Nenhum dos filtros pode excluir nada por
si só, porque um escore baixo de embedding não distingue "irrelevante" de
"redigido de forma incomum", e um casamento de termo não confirma relevância.
A triagem final é, portanto, humana, e usa as análises automáticas como apoio.

A etapa 13 (`s13_split_relevance_categories.py`) organiza os 200 registros em
`13_screening/`; o revisor lê cada recorte e anota a decisão.

## 2. Material de entrada

Saída da etapa 13, em `research/results/13_screening/`:

| Arquivo | n | Categoria | Por que precisa de revisão humana |
|---|---:|---|---|
| `01_both_relevant.csv` | 138 | termos ✓ semântica ✓ | ambos concordam, mas a inclusão ainda precisa de confirmação |
| `02_review_term_only.csv` | 50 | termos ✓ semântica ✗ | o embedding falhou — verificar manualmente |
| `03_review_sem_only.csv` | 1 | termos ✗ semântica ✓ | o regex falhou — verificar manualmente |
| `04_neither.csv` | 11 | termos ✗ semântica ✗ | confirmação de exclusão |
| `annotated_master.csv` | 200 | todos | acumulador com todas as colunas de análise |

O revisor preencheu a coluna de decisão em cada linha e copiou os quatro
arquivos resultantes para `research/results/14_revisados/`. Esse diretório é
**manual** — nenhum script o produz — e por isso ocupa a etapa 14 na sequência,
sem número de script.

## 3. Escala de decisão

Cada linha recebeu um valor na escala:

| Valor | Significado | Efeito |
|---:|---|---|
| `0` | **rejeitado** | fora do escopo; excluído no screening |
| `1` | **indeciso** | ainda não decidido; requer nova triagem |
| `2` | **aprovado** | triagem de título/resumo aprovada; segue para full text |

`2` é o único valor que alimenta a triagem de full text.

### 3.1 Os nomes das colunas não são uniformes

As quatro planilhas foram editadas separadamente e receberam nomes diferentes
para a **mesma** coluna:

| Arquivo em `14_revisados/` | Nome da coluna | Distribuição (0 / 1 / 2) |
|---|---|---|
| `Revisão Pareada - Aprovados.csv` | `Accepted?` | 29 / 41 / **68** |
| `Revisão Pareada - Semântico Rejeitou.csv` | `Accept?` | 30 / 5 / **15** |
| `Revisão Pareada - Rejeitados.csv` | `Rejected?` | **10** / 1 / 0 |
| `Revisão Pareada - Termos Rejeitou.csv` | `Rejected?` | 0 / 0 / **1** |

Confirmado com o revisor: **as quatro colunas usam a mesma escala 0/1/2**, e não
uma escala invertida. Dois indícios sustentam a leitura:

1. em `Rejeitados.csv` — o bucket de "ambos não relevantes", cujos títulos são
   evidentemente fora do escopo (*"A chit-chat between Llama 2 and ChatGPT"*,
   *"BrickSmart"*, *"The Solution for Language-Enhanced Image New Category
   Discovery"*) — **10 das 11 linhas têm valor 0**. A leitura invertida
   (0 = aceito) implicaria que o revisor aprovou manualmente dez estudos
   claramente fora do tema;
2. em `Termos Rejeitou.csv` — o único registro em que os filtros divergem no
   sentido inverso (termos ✗, semântica ✓) — o valor é **2**, isto é, o
   revisor optou por **resgatar** o registro apesar do regex tê-lo descartado.
   É exatamente o comportamento esperado de um bucket de arbitragem.

Para deixar a decisão auditável, o mapeamento fica **declarado no código**, em
`DECISION_COLUMN_OVERRIDES`, no início de
`research/scripts/s15_aggregate_screening_decisions.py`. Se uma planilha nova
trouxer outro cabeçalho, corrige-se ali. Só quando o nome não está mapeado o
script recorre à detecção automática, e avisa no relatório.

## 4. Consolidação (etapa 15)

`research/scripts/s15_aggregate_screening_decisions.py` lê os quatro arquivos de
`14_revisados/` e escreve um CSV por desfecho em `15_finais/`:

| Saída | Desfecho | n |
|---|---|---:|
| `01_approved_full_text.csv` | `2` — aprovado | 84 |
| `02_undecided.csv` | `1` — indeciso | 47 |
| `03_rejected.csv` | `0` — rejeitado | 69 |
| `decision_report.json` | — | contagens + integridade |

Regras de comportamento que valem registrar:

- **Nenhuma linha é descartada.** A soma é sempre 200.
- **Valor ilegível nunca vira "aprovado".** Célula vazia ou fora do conjunto
  {0,1,2} vai para `02_undecided.csv` e é listada em `decision_report.json`
  (`warnings`) para correção. Falhar para o lado seguro é obrigatório: o erro
  costly aqui é um artigo excluído do estudo, não um artigo mantido.
- **A coluna original (`Accepted?`/`Accept?`/`Rejected?`) é removida** da saída
  e substituída por três colunas canônicas, iguais nos três arquivos:
  `Screening Decision`, `Screening Decision Label` e `Screening Source File`.
  Manter as três variações criaria colunas quase vazias, já que cada arquivo
  possui só a sua. Nada se perde: o valor está em `Screening Decision` e o
  cabeçalho de origem é recuperável por `Screening Source File`.
- **Ordenação**: ano de publicação decrescente (`--sort none` preserva a ordem
  original das planilhas).
- **Codificação**: UTF-8 com BOM e CRLF, para abrir direto no Excel/Sheets sem
  quebrar os acentos.

## 5. Checagem de integridade

Erro de contagem em revisão sistemática é silencioso: um registro duplicado
entre recortes ou uma linha perdida não aparece em lugar nenhum, e o número do
PRISMA sai errado sem aviso. O script reconcilia as saídas contra o
`13_screening/annotated_master.csv` — a única fonte com os 200 registros — e
reporta o resultado:

```
Integridade vs annotated_master.csv:
  ✅ master=200 · revisados=200 · casados=200
```

A comparação é feita por **título normalizado** (mesma normalização de
`pair_review_compare_csv_results.py`: sem acentos, sem pontuação, minúsculo).
Título e não DOI porque 52 dos 200 registros não têm DOI — o título está
presente em 200/200. O relatório também guarda `missing_in_review`,
`not_in_master` e `duplicated`, com até 20 títulos de exemplo cada.

A checagem foi validada com injeção de erro: removendo um registro da revisão,
o script reporta `❌ sem decisão: 1` em vez de gerar um total errado.

## 6. Resultado

| Desfecho | n | % |
|---|---:|---:|
| Aprovado p/ full text (`2`) | **84** | 42,0% |
| Indeciso (`1`) | **47** | 23,5% |
| Rejeitado (`0`) | **69** | 34,5% |
| **Total** | **200** | 100% |

O desfecho por recorte de origem:

| Origem (etapa 13) | n | 0 | 1 | 2 |
|---|---:|---:|---:|---:|
| `01_both_relevant` (ambos relevantes) | 138 | 29 | 41 | 68 |
| `02_review_term_only` (termos ✓ / semântica ✗) | 50 | 30 | 5 | 15 |
| `03_review_sem_only` (termos ✗ / semântica ✓) | 1 | 0 | 0 | 1 |
| `04_neither` (ambos ✗) | 11 | 10 | 1 | 0 |

Duas leituras úteis dessa tabela:

- **onde os dois filtros concordaram em rejeitar, quase não houve discordância**:
  dos 11 registros de `04_neither`, **10 foram rejeitados** e apenas 1 ficou
  indeciso. O veredito "irrelevante" do par automático é confiável;
- **onde os dois filtros concordaram em incluir, a triagem humana foi decisiva**:
  dos 138 registros de `01_both_relevant`, **apenas 68 foram aprovados** — 29
  rejeitados e 41 indecisos. A concordância automática não é sinônimo de
  elegibilidade: ler o abstract muda o resultado em cerca de metade dos casos;
- **o filtro semântico estava conservador demais**: dos 50 registros
  *termos ✓ / semântica ✗*, **15 voltaram como aprovados**. E o único registro
  em que o sentido da divergência era o oposto (termos ✗ / semântica ✓) foi
  resgatado com `2`. O limiar de 0,50 do embedding produz falsos negativos em
  textos de domínio específico.

## 7. Desfecho e handoff para o full text

O resultado 84/47/69 é o desfecho histórico da triagem de título/resumo. Os 47
indecisos não ficaram pendentes: entraram na etapa 16 junto com os 84
aprovados, totalizando os 131 registros organizados em 8 filas de leitura.

| Etapa | Resultado |
|---|---:|
| Título/resumo | 84 aprovados · 47 indecisos · 69 rejeitados |
| Full text disponível | 98 PDFs lidos |
| Desfecho final | 97 INCLUDE · 34 EXCLUDE |
| EXCLUDE sem PDF | 33 |
| EXCLUDE após leitura | 1 (`C02_01`, fora do escopo LLM+PM) |

O diagrama PRISMA final deve usar **97/34**, não 84/47/69. Ver
[`5-full-text-triage.md`](5-full-text-triage.md).

---

## Reprodução

```bash
# Etapa 13: recompor os recortes a partir do CSV anotado
python research/scripts/s13_split_relevance_categories.py \
    research/results/12_unified_categories.csv

# Etapa 15: consolidar as decisões humanas (valores fixos de exemplo abaixo)
python research/scripts/s15_aggregate_screening_decisions.py \
    --input-dir research/results/14_revisados \
    --out-dir   research/results/15_finais \
    --master    research/results/13_screening/annotated_master.csv
```

A etapa 14 (preenchimento da coluna de decisão) é manual e não é reproduzível
por script — é o ponto em que o julgamento do revisor entra no pipeline.
