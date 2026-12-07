# Síntese RQ1–RQ4 — auditoria

Gerado em 2026-11-22. Escopo: **97 estudos INCLUDE**.

Fonte de verdade: `research/results/fulltext-triage/17_unified_triage_extraction.csv`. Este arquivo é gerado; não editar manualmente.

## Verificações

| Verificação | Resultado |
|---|---|
| `totals` | OK |
| `source_report` | OK |
| `cluster_counts` | OK |
| `vocab` | OK |
| `new_value_counts` | OK |
| `notes_markers` | OK |
| `exclude_evidence_empty` | OK |
| `all` | OK |

## Cobertura de campos por RQ

| RQ | Campo | Preenchidos |
|---|---|---:|
| RQ1 | `Year` | 97/97 |
| RQ1 | `Venue` | 97/97 |
| RQ1 | `PM_Task` | 97/97 |
| RQ1 | `Data_Domain` | 97/97 |
| RQ1 | `Datasets` | 96/97 |
| RQ1 | `RQ1_Evidence` | 97/97 |
| RQ1 | `Evidence_Locator` | 97/97 |
| RQ3 | `Datasets` | 96/97 |
| RQ3 | `Evaluation_Metrics` | 95/97 |
| RQ3 | `Baseline_Comparison` | 95/97 |
| RQ3 | `Tax_Evaluation` | 96/97 |
| RQ3 | `RQ3_Evidence` | 92/97 |
| RQ3 | `Evidence_Locator` | 97/97 |
| RQ3 | `Figure_Refs` | 95/97 |
| RQ4 | `Challenges_Limitations` | 97/97 |
| RQ4 | `RQ4_Evidence` | 97/97 |
| RQ4 | `Reliability_Aspects` | 97/97 |
| RQ4 | `Evidence_Locator` | 97/97 |

## Marcadores de taxonomia

- `TAXONOMY GAP:` nas notas curadas: **77**
- `TAXONOMY RESOLVED:` nas notas curadas: **104**
- A coluna `Notes` do CSV unificado mantém marcadores congelados do pré-recode e não define o estado atual.

## RQ2 — valores adotados em 2026-11-22

| Dimensão | Valor | n |
|---|---|---:|
| Task | Declarative Specification Translation | 2 |
| Task | Fairness/Bias Assessment | 1 |
| Role | Predictor/Forecaster | 4 |
| Role | Formalizer/Planner | 5 |
| Grounding | Ontology/Schema-grounded | 6 |
| Grounding | Rule/SOP-grounded | 7 |
| Deployment | Privacy/Data-sovereign | 2 |
| Deployment | Cost/Latency-constrained | 2 |
| Evaluation | Uncertainty/Confidence | 3 |
| Evaluation | Secondary Study/Position Paper | 6 |
| Architecture | NL→Declarative Specification | 6 |
| Architecture | Symbolic/Compound Orchestration | 9 |
| Artifact | Multimodal Artifacts | 7 |
| Artifact | Normative Rules/Declarative Constraints | 8 |

## Ressalvas

- C02_11: INCLUDE, PDF corrigido, gap de taxonomia ainda pendente
- C02_01: único FOUND/EXCLUDE, fora das tabelas RQ1–RQ4
- C01_15 e C02_04: EXCLUDE por full text indisponível
- C05 conserva IDs legados C05_10–C05_23

## Arquivos

- `20_rq1_evidence.csv` — 97 linhas
- `20_rq1_counts.csv` — 196 linhas
- `20_rq2_taxonomy_matrix.csv` — 97 linhas
- `20_rq2_taxonomy_counts.csv` — 70 linhas
- `20_rq3_evidence.csv` — 97 linhas
- `20_rq3_evaluation_counts.csv` — 10 linhas
- `20_rq4_evidence.csv` — 97 linhas
- `20_synthesis_report.json` — verificações, contagens e ressalvas
- `20_synthesis.md` — este resumo
