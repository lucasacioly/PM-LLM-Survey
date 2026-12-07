# Triagem de Full Text e Consolidação (etapa 17)

> Documento complementar a [`4-full-text-clustering.md`](4-full-text-clustering.md).
> Registra o desfecho da leitura integral dos PDFs disponíveis, as exclusões e
> a ligação com a extração RQ2/RQ3/RQ4.
>
> **Data:** 2026-11-22 · **N:** 131 registros · **Full text lido:** 98 ·
> **Incluídos:** 97 · **Excluídos:** 34

---

## 1. Fluxo da triagem

```text
131 registros da etapa 16
├─ 33 sem PDF → EXCLUDE (Full text unavailable)
└─ 98 com PDF lido
   ├─ 97 INCLUDE
   └─ 1 EXCLUDE (C02_01: modelo nativo de event logs, não LLM+PM)
```

A exclusão por indisponibilidade de PDF segue a decisão consolidada em
`research/results/fulltext-triage/17_unified_triage_extraction.csv`; a lista
final dos 33 registros está em `17_missing_pdfs_final.txt`. `C01_15` e `C02_04`
foram alvo de tentativas de recuperação e também foram excluídos por
`Full text unavailable` (§4). A única exclusão por escopo após leitura integral
está em `research/results/fulltext-triage/c02_triage_extraction.csv` (`C02_01`).

## 2. Resultado por cluster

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

Os 34 `EXCLUDE` somam 33 por `Full text unavailable` e 1 por escopo (`C02_01`).

## 3. Critérios aplicados

- PDF disponível: leitura integral do texto gerado por `pdftotext -layout`;
  decisão registrada em `Decision_Rationale`.
- Sem PDF: `EXCLUDE` com `Exclusion_Reason = Full text unavailable`.
- Paper com PDF fora do escopo LLM+PM: `EXCLUDE` com justificativa no campo
  `Exclusion_Reason`.
- Codificação RQ2 restrita ao vocabulário controlado de `new.txt`, ampliado em
  2026-11-22 com 14 valores (§5); conceitos sem slot continuam registrados como
  `TAXONOMY GAP:` em `Notes`.
- Evidência visual: legendas e manifesto; PNGs extraídos com `pdfimages`, sem
  interpretação por visão.

## 4. Recuperação de PDF e correções (2026-11-22)

- **`C02_11`**: o PDF antes mapeado era de outro paper (Bibalan et al.,
  arXiv:2512.19841v1). O PDF correto de Su et al., *An Adaptive Multi-Agent
  Framework for Semantic-Aware Process Mining* (Computers 14(11):481,
  DOI `10.3390/computers14110481`), foi recuperado via UTS Open Access e validado
  por título, autores e DOI. O texto foi reextraído com `pdftotext -layout` em
  `text/C02_11.txt`; o PDF não tem imagens raster incorporadas, então a evidência
  visual permanece `caption-only`. O registro permanece **INCLUDE**.
- **`C01_15`**: falha de recuperação (DOI `10.1109/cict64037.2024.10899487`;
  OpenAlex sem OA, Crossref/IEEE retornou HTTP 418 com HTML). O PDF mapeado era o
  technical report de Berti e Qafari, de outro paper. Registro
  **EXCLUDE / Full text unavailable**; PDF, texto e figuras inválidos foram para
  `research/results/fulltext-triage/quarantine/`.
- **`C02_04`**: falha de recuperação (DOI `10.1007/978-3-032-02929-4_16`;
  OpenAlex fechado, link Springer de `similarity-checking`, handle Padova HTTP
  403). O texto antigo era byte-idêntico ao de `C02_13`. Registro
  **EXCLUDE / Full text unavailable**; texto e figuras duplicados foram para
  `quarantine/`. `C02_13` permanece INCLUDE com o texto canônico.
- **`C02_07`**: título e autores corrigidos a partir do full text (El Kodssi;
  Sbai; Ait Manssour; DOI `10.1007/s44443-026-00700-y`); a versão anterior era
  uma paráfrase incorreta. Permanece INCLUDE.
- **`C03_08`**: typo corrigido no master e na folha de leitura
  (`Business ProcessManagement` → `Business Process Management`); autores
  completos recuperados do full text. Permanece INCLUDE.

O inventário completo das tentativas, hashes e arquivos em quarentena está em
`research/results/fulltext-triage/17_pdf_recovery_attempts.md`.

**Validação S17:** erros zero (`errors: []`); as únicas quatro entradas em
`warnings` são os `Read_Order` legados preenchidos do master para
`C05_20`–`C05_23`.

## 5. Taxonomia RQ2 adotada (etapa 18)

A decisão de 2026-11-22 incorporou **14 novos valores** ao vocabulário
controlado — dois por dimensão — e recodificou as células `Tax_*` dos CSVs por
cluster: **68 recodificações em 46 papers INCLUDE**. Os 2 registros `EXCLUDE`
(`C01_15` e `C02_04`) foram pulados na auditoria; **77 gaps permanecem** como
pendências em `Notes`. Contagens por valor entre os 97 registros INCLUDE:

| Dimensão | Valores adotados | n em INCLUDE |
|---|---|---:|
| Task | Declarative Specification Translation · Fairness/Bias Assessment | 2 · 1 |
| Role | Predictor/Forecaster · Formalizer/Planner | 4 · 5 |
| Grounding | Ontology/Schema-grounded · Rule/SOP-grounded | 6 · 7 |
| Deployment | Privacy/Data-sovereign · Cost/Latency-constrained | 2 · 2 |
| Evaluation | Uncertainty/Confidence · Secondary Study/Position Paper | 3 · 6 |
| Architecture | NL→Declarative Specification · Symbolic/Compound Orchestration | 6 · 9 |
| Artifact | Multimodal Artifacts · Normative Rules/Declarative Constraints | 7 · 8 |

O mapa explícito por `Paper_ID` está em `research/scripts/s18_apply_taxonomy_recode.py`
e cada alteração em `research/results/fulltext-triage/17_taxonomy_recode_audit.csv`.
O CSV unificado é derivado e foi regenerado a partir dos CSVs por cluster.

## 6. Síntese por RQ

- **RQ1:** casos de uso e evolução por cluster em `c0X_triage_notes.md`,
  seção `Evidências para as RQs → RQ1`.
- **RQ2:** valores observados por dimensão nas seções `RQ2 — taxonomia
  observada em C0X`; vocabulário final em `new.txt`, contagens na §5 e valores
  por estudo no CSV unificado.
- **RQ3:** métricas, baselines e benchmarks em `RQ3_Evidence` e
  `Evaluation_Metrics` do CSV unificado.
- **RQ4:** desafios de confiabilidade, validação, privacidade e adoção em
  `RQ4_Evidence` e `Challenges_Limitations`.

## 7. Artefatos

- `research/results/fulltext-triage/17_unified_triage_extraction.csv` — dataset unificado (131 linhas).
- `research/results/fulltext-triage/17_triage_validation_report.json` — relatório de validação.
- `research/results/fulltext-triage/17_triage_summary.md` — resumo gerado.
- `research/results/fulltext-triage/17_pdf_recovery_attempts.md` — recuperação de PDF, quarentena e correções.
- `research/results/fulltext-triage/17_taxonomy_recode_audit.csv` — auditoria das 68 recodificações RQ2.
- `research/results/fulltext-triage/17_missing_pdfs_final.txt` — 33 PDFs ainda ausentes.
- `research/results/fulltext-triage/c0X_triage_notes.md` — decisões e evidências por cluster.
- `research/results/fulltext-triage/text/` e `figures/` — texto e imagens extraídos.
- `research/results/19_prisma/19_prisma_flow.{svg,pdf,png}` — diagrama PRISMA visual (etapa 19).

## 8. Anomalias conhecidas

- `C02_01` é o único `FOUND,EXCLUDE`: PDF disponível, mas fora do escopo
  LLM+PM (modelo nativo de event logs para PPM).
- `C02_11` teve PDF/texto divergentes substituídos pelo PDF correto de Su et al.;
  ver §4. `C01_15` e `C02_04` foram excluídos por falta de full text.
- `C05` preserva os IDs legados `C05_10`–`C05_23`; apenas `Read_Order` vazio
  dos excluídos foi preenchido na consolidação.

## 9. Scripts de consolidação

```bash
python research/scripts/s17_unify_full_text_triage_csvs.py --check-only
python research/scripts/s17_unify_full_text_triage_csvs.py
python research/scripts/s18_apply_taxonomy_recode.py --check-only
python research/scripts/s18_apply_taxonomy_recode.py
python research/scripts/s19_build_prisma_figure.py --check-only
python research/scripts/s19_build_prisma_figure.py
python research/scripts/s20_build_rq_synthesis_tables.py --check-only
python research/scripts/s20_build_rq_synthesis_tables.py
python research/scripts/s22_build_manuscript_draft.py
python research/scripts/s23_build_full_manuscript.py
```

`paper_content.py` é o módulo de conteúdo compartilhado usado por `s23` para
gerar elsarticle e Elsevier CAS sem divergência de texto.

O `s17` reconcilia os 8 CSVs com `research/results/16_clusters/16_clustered.csv`,
valida esquema de 36 colunas, IDs, `PDF_Status`, `Include_Exclude`, justificativas de
exclusão, vocabulário RQ2 extraído de `new.txt`, presença de texto/figuras e
contagens esperadas (131 / 98 / 33 / 97 / 34). A saída usa 39 colunas: as 36 originais mais
`Source_Triage_File`, `Source_Row` e `Reconciliation_Note`. O `s18` aplica o mapa
explícito de recodificações e grava a auditoria; o CSV unificado é derivado e
deve ser regenerado depois. O `s19` valida as identidades do fluxo PRISMA e gera
SVG, TeX/PDF, PNG, JSON de contagens e CSV com os motivos das 69 exclusões. O
`s20` gera tabelas auditáveis de síntese por RQ para os 97 INCLUDE, validando
totais, clusters, vocabulário RQ2, os 14 novos valores, os marcadores curados
(77 gaps / 104 resolved) e a ausência de evidência RQ em registros EXCLUDE. O
`s22` transforma o rascunho narrativo em fragmento LaTeX, substitui `Paper_IDs`
por `\citep{}` e gera bibliografia e mapeamento determinístico ID→chave. O `s23`
integra esse fragmento em `research/manuscripts/elsevier_survey.tex` e em
`survey/`, converte a tabela de agenda de Markdown para LaTeX, reconstrói o
Research Design com PRISMA e tabelas auditadas, e registra validações em
`23_manuscript_build_report.json`.

## 10. Diagrama PRISMA visual (etapa 19)

![PRISMA 2020 flow](../results/19_prisma/19_prisma_flow.png)

Fluxo auditado: **353** registros identificados em 6 bases → **204** após
remoção de **149** duplicados → **200** após remoção de **4** book chapters →
**69** exclusões por título/resumo → **131** buscados para full text (84
aprovados + 47 indecisos) → **33** sem PDF → **98** avaliados → **1** excluído
por escopo (`C02_01`) → **97** incluídos. As 69 exclusões por título/resumo
foram classificadas em: **23** sem componente PM, **4** sem componente
LLM/generativo, **16** com LLM como objeto de estudo e **26** fora de escopo por
outros motivos (duplicatas/preprints, estudos secundários, tipo de documento
não elegível etc.). Artefatos completos em
`research/results/19_prisma/`; os rótulos do diagrama estão em inglês para uso
direto no manuscrito.

## 11. Tabelas de síntese por RQ (etapa 20)

O `s20_build_rq_synthesis_tables.py` produz, em `research/results/20_synthesis/`:

- `20_rq1_evidence.csv` e `20_rq1_counts.csv` — evidências e agregados por ano,
  cluster e tarefa PM declarada (97 linhas de evidência).
- `20_rq2_taxonomy_matrix.csv` e `20_rq2_taxonomy_counts.csv` — matriz por estudo
  e contagens longas das 7 dimensões, com `Paper_IDs`, `Is_New` e proporção
  sobre 97 INCLUDE.
- `20_rq3_evidence.csv` e `20_rq3_evaluation_counts.csv` — evidência de
  avaliação e contagens controladas de `Tax_Evaluation`.
- `20_rq4_evidence.csv` — desafios, evidências e aspectos de confiabilidade.
- `20_synthesis_report.json` e `20_synthesis.md` — verificações, cobertura de
  campos, ressalvas e índice dos artefatos.

Escopo: **apenas 97 INCLUDE**. Não houve codificação temática heurística em
RQ3/RQ4; a síntese narrativa permanece como próximo passo. Os 34 EXCLUDE ficam
fora das tabelas por decisão explícita. O relatório registra que `C02_11` segue
INCLUDE com gap pendente, que `C02_01` é o único `FOUND,EXCLUDE`, e que a coluna
`Notes` do CSV unificado conserva marcadores congelados do pré-recode.

## 12. Rascunho narrativo e bibliografia (etapas 21–22)

`research/results/21_narrative/` contém:

- `21_rq1_rq4_outline.md` — outline manuscript-ready com alegações, números,
  âncoras de evidência e ressalvas por RQ.
- `21_results_discussion_draft.md` — prosa em inglês para Results, Discussion,
  research agenda e Threats to Validity; marcadores `[Cxx_yy]` preservam a
  procedência até a conversão.
- `21_bibliography.bib` — 34 entradas `@Misc` geradas a partir de
  `17_unified_triage_extraction.csv`, com DOI de `12_unified_categories.csv` e
  identificadores alternativos (arXiv/Scopus/CEUR) das notas curadas.
- `21_id_to_bibkey.csv` — auditoria ID→chave com decisão INCLUDE/EXCLUDE,
  autores, ano, título, venue, DOI e identificador estável.
- `21_results_discussion.tex` — fragmento LaTeX com `\citep{}`, 4 tabelas e
  seções alinhadas ao template Elsevier sem tocá-lo.
- `21_manuscript_build_report.json` — 34 entradas (30 INCLUDE, 4 EXCLUDE),
  23 DOIs, 50 citações e 4 tabelas.

Chaves BibTeX seguem `<surname><year><titleword>`; não houve colisões. A
compilação de sintaxe foi validada primeiro com `article` + `natbib` e stub de
`booktabs`, e depois com `elsarticle` real após instalação dos pacotes na árvore
TeX do usuário. Nenhuma edição foi feita em `core/templates/`.

## 13. Manuscritos completos (etapa 23)

`research/scripts/s23_build_full_manuscript.py` gera os dois formatos a partir
de `research/scripts/paper_content.py`. O artefato elsarticle é
`research/manuscripts/elsevier_survey.tex`; o artefato Elsevier CAS é
`survey/main.tex` com capítulos, tabelas, figuras, apêndices e
`survey/references.bib`. Ambos contêm título em inglês, abstract de 235
palavras, 5 highlights (69–71 caracteres), 8 keywords, Introduction replicada,
Related Work como TODO por decisão explícita, Research Design no modelo do
survey com PRISMA e tabelas auditadas, Findings em quatro seções semânticas
RQ1–RQ4, Discussion, Conclusion, apêndices de exclusões/IDs C05, declarações em
TODO e bibliografia unificada com 38 entradas.

`23_manuscript_build_report.json` registra 38 chaves `\citep{}` todas presentes
na bibliografia, nenhuma pipe table residual, 14 mapeamentos C05 e compilações
reais: elsarticle com 27 páginas e CAS (`cas-sc`) com 15 páginas, ambos com 0
erros e 0 citações/referências/labels indefinidos. Para reproduzir:

```bash
cd research/manuscripts && pdflatex -interaction=nonstopmode -halt-on-error elsevier_survey.tex && bibtex elsevier_survey && pdflatex -interaction=nonstopmode -halt-on-error elsevier_survey.tex && pdflatex -interaction=nonstopmode -halt-on-error elsevier_survey.tex
cd survey && pdflatex -interaction=nonstopmode -halt-on-error main.tex && bibtex main && pdflatex -interaction=nonstopmode -halt-on-error main.tex && pdflatex -interaction=nonstopmode -halt-on-error main.tex
```

Os arquivos `elsarticle`, `elsarticle-harv.bst`, `booktabs`, `pdftexcmds`,
`infwarerr` e `etoolbox` foram copiados dos `.deb` do Ubuntu 22.04 para
`~/texmf`, sem `sudo`. A classe `cas-sc.cls` e suas dependências
(`makecell`, `xstring`, `footmisc`, `stfloats`, `multirow`, `xcolor`,
`moreverb`, `wrapfig`, `longtable`) foram instaladas em `~/texmf` a partir do
CTAN, também sem `sudo`.
