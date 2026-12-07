# Resumo da triagem de full text — 2026-11-22

Fonte de verdade: `17_unified_triage_extraction.csv`.

| Cluster | Registros | Full text lido | INCLUDE | EXCLUDE |
|---|---:|---:|---:|---:|
| C01 | 28 | 22 | 22 | 6 |
| C02 | 24 | 20 | 19 | 5 |
| C03 | 22 | 14 | 14 | 8 |
| C04 | 18 | 13 | 13 | 5 |
| C05 | 14 | 10 | 10 | 4 |
| C06 | 12 | 9 | 9 | 3 |
| C07 | 8 | 6 | 6 | 2 |
| C08 | 5 | 4 | 4 | 1 |
| **Total** | **131** | **98** | **97** | **34** |

## Fluxo PRISMA da triagem de full text

```text
131 registros da etapa 16
├─ 33 sem PDF → EXCLUDE (Full text unavailable)
└─ 98 com PDF lido
   ├─ 97 INCLUDE
   └─ 1 EXCLUDE (C02_01: modelo nativo de event logs, não LLM+PM)
```

C05 preserva os IDs legados `C05_10`–`C05_23`; os `Read_Order` vazios dos excluídos foram preenchidos com o `Rank in Cluster` do master.
