# PRISMA Workflow — Revisão Sistemática (LLM × Process Mining)

> **Escopo**: uso de LLMs / foundation models / IA generativa em **Process Mining**
> (discovery, conformance, enhancement, análise de event logs), período **2022–2026**.
> **Status (novembro/2026)**: triagem de título/resumo, triagem de full text e
> extração de dados de triagem concluídas. Foram lidos 98 PDFs dos 131
> registros: 97 estudos incluídos e 34 excluídos (33 sem PDF + 1 por escopo).
> A taxonomia RQ2, o diagrama PRISMA visual, a síntese RQ1–RQ4 e os manuscritos
> nos dois formatos (elsarticle e Elsevier CAS `cas-sc`) foram concluídos;
> restam dados de autores/afiliações e o Related Work decidido como TODO.

---

## Visão geral do fluxo

Tudo parte de **6 bases de dados** (busca manual com *advanced search* + export)
e passa por: deduplicação → triagem por tipo de documento → análise automática
de relevância → triagem humana → consolidação. Nenhum documento é excluído nas
etapas automatizadas: o pipeline apenas **soma análises** (colunas) e organiza
a revisão. A exclusão final acontece na triagem de título/resumo (etapa 14) e
na triagem de full text (etapa 17), sempre com motivo registrado.

```
  6 bases (353)
       │  deduplicação (DOI / título fuzzy)          [etapa 6]
       ▼
    204 registros
       │  remoção de 4 book chapters                 [etapa 8]
       ▼
    200 registros ──► análises automáticas de relevância (termos + semântica)
       │                    │                                    [etapas 10–12]
       │                    ▼           (nada é excluído)
       │          categorias: 138 / 50 / 1 / 11
       │                    │
       │                    ▼
       │        13_screening/ ──► REVISÃO HUMANA ──► 14_revisados/    [etapa 14]
       │                                                  │
       │                    ┌─────────────────────────────┘
       │                    ▼  (decisão 0/1/2)
        │          15_finais/  ──►  84 full text · 47 indecisos · 69 rejeitados [etapa 15]
        │                    │
        │                    ▼  (84 + 47 agrupados por proximidade semântica)
        │          16_clusters/  ──►  8 filas de leitura por tema             [etapa 16]
        │                    │
         │                    ▼  (98 PDFs disponíveis foram lidos)
          │          fulltext-triage/ ──► 97 INCLUDE · 34 EXCLUDE                [etapa 17]
          ▼
     17_unified_triage_extraction.csv  ──► 19_prisma/ (SVG/PDF/PNG)             [etapa 19]
          ▼
                                    síntese RQ1–RQ4

```

---

## Fases em detalhe (números-chave)

| Fase | Descrição | Números |
|------|-----------|---------|
| **1. Identificação** | Busca manual em 6 bases (export CSV) | **353** — Scopus 159, Web of Science 70, IEEE Xplore 51, arXiv 48, Springer Nature 16, ACM DL 9 |
| **2. Deduplicação** | Unificação por DOI exato + título fuzzy ≥90% (arXiv fundido com a versão publicada) | **−149 → 204** registros, 151 DOIs únicos |
| **3. Triagem por tipo** | Remoção de *book chapters* (não elegíveis) | **−4 → 200** registros |
| **4. Análise automática de relevância** | Dois critérios independentes, aplicados a título+keywords+abstract; **nenhuma exclusão** (colunas somadas ao CSV) | Termos: 188 ✓ / 12 ✗ · Semântica (limiar 0.50): 139 ✓ / 61 ✗ · Concordância 149/200 (74.5%) |
| **5. Full-text** | Download legal e extração de texto/imagens dos PDFs disponíveis | **98/131 (75%)** com full text lido; 33 sem PDF · coerência prévia: ok 91, parcial 56, divergente 0 |
| **6. Triagem humana (título/resumo)** | Decisão 0/1/2 sobre os 200 registros | **84** aprovados · **47** indecisos · **69** rejeitados (desfecho histórico) |
| **7. Triagem de full text** | Leitura integral dos 98 PDFs disponíveis, organizada pelas 8 filas da etapa 16 | **CONCLUÍDA**: 97 INCLUDE · 34 EXCLUDE (33 sem PDF + 1 por escopo) |
| **8. Extração de dados e síntese** | Tarefa de PM, modelo LLM, dados, método e métricas por estudo | **Extração e taxonomia RQ2 concluídas** (14 novos valores, 68 recodificações em 46 papers INCLUDE, 77 gaps remanescentes); síntese final PENDENTE |

### Categorias da análise de relevância (200 registros)

| | Semântica **Sim** | Semântica **Não** |
|---|---|---|
| Termos **Sim** | **138** — ambos relevantes | **50** — termos sim / semântica não |
| Termos **Não** | **1** — termos não / semântica sim | **11** — ambos não relevantes |

As quatro categorias são apenas **recortes para revisão** em
`research/results/13_screening/`; o arquivo `annotated_master.csv` guarda todos os
200 registros com todas as colunas de análise.

### Resultado da triagem humana (etapa 14)

| Desfecho | n | % | Arquivo |
|---|---:|---:|---|
| **2** — aprovado p/ full text | **84** | 42,0% | `15_finais/01_approved_full_text.csv` |
| **1** — indeciso | **47** | 23,5% | `15_finais/02_undecided.csv` |
| **0** — rejeitado | **69** | 34,5% | `15_finais/03_rejected.csv` |
| | **200** | 100% | |

Detalhes do método, da escala de decisão e da checagem de integridade em
[`3-screening-decisions.md`](3-screening-decisions.md).

---

## Como o pipeline foi executado

Fluxo de scripts (a saída de um alimenta o próximo; nada é descartado entre as
etapas de análise). Os scripts são numerados pela ordem de execução — o prefixo
`sNN_` é literal e casa com o número que abre o nome dos artefatos em
`research/results/`. O `s` de letra existe porque nomes de módulo Python não
podem começar com dígito.

| # | Script | Saída |
|---|--------|-------|
| 1 | `s01_pdf_metadata_extractor.py` | `sources/<base>/pdfs_metadata.csv` |
| 2 | `s02_consolidate_csvs.py --only-base <B>` | `sources/consolidated/<B>.csv` |
| 3 | `s03_link_manual_pdfs.py` | PDFs em `articles/baseline/` + `results/03_pdf_link_map.jsonl` |
| 4 | `s04_download_pdfs.py -i <base>.csv` (in-place, por base) | PDFs em `articles/baseline/` + `results/04_download_{checkpoint.jsonl,log.json}` |
| 5 | `s05_enrich_consolidated_csv.py` | colunas `PDF_*` + métricas por registro (in-place) |
| 6 | `s06_unify_literature_csvs.py` | `results/06_unified_literature_review.csv` — 204 registros |
| 7 | `s07_assess_pdf_coherence.py` | `results/07_unified_coherent.csv` — `PDF Coherence` + preenchimento de lacunas |
| 8 | `s08_filter_document_types.py` | `results/08_unified_filtered.csv` — 200 registros |
| 9 | `s09_enrich_abstracts.py` | `results/09_unified_enriched.csv` — colunas `* (API)` |
| 10 | `s10_evaluate_theme_relevance.py` | `results/10_unified_evaluated.csv` — score por termos |
| 11 | `s11_evaluate_semantic_relevance.py` | `results/11_unified_semantic_evaluated.csv` — score semântico |
| 12 | `s12_analyze_relevance_divergence.py` | `results/12_unified_categories.csv` — `Relevance Category` |
| 13 | `s13_split_relevance_categories.py` | `results/13_screening/` — 1 CSV acumulador + 4 recortes |
| **14** | **revisão humana** (sem script) | `results/14_revisados/` — 4 arquivos com a decisão 0/1/2 |
| 15 | `s15_aggregate_screening_decisions.py` | `results/15_finais/` — 3 arquivos finais + `decision_report.json` |
| 16 | `s16_cluster_full_text_candidates.py` | `results/16_clusters/` — 131 registros agrupados em 8 filas de leitura + `16_cluster_report.json` |
| 17 | `s17_unify_full_text_triage_csvs.py` | `results/fulltext-triage/17_unified_triage_extraction.csv` — 131 registros, 98 com full text, 97 INCLUDE / 34 EXCLUDE |
| 18 | `s18_apply_taxonomy_recode.py` | `results/fulltext-triage/17_taxonomy_recode_audit.csv` — 68 recodificações RQ2 em 46 papers INCLUDE |
| 19 | `s19_build_prisma_figure.py` | `results/19_prisma/19_prisma_flow.{svg,tex,pdf,png}` + dados/motivos auditados — PRISMA 353→204→200→131→98→97 |
| 20 | `s20_build_rq_synthesis_tables.py` | `results/20_synthesis/20_*` — tabelas auditáveis RQ1–RQ4 para 97 INCLUDE + relatório de verificações |
| 21 | — | `results/21_narrative/21_rq1_rq4_outline.md` e `21_results_discussion_draft.md` — outline e prosa Results/Discussion |
| 22 | `s22_build_manuscript_draft.py` | `results/21_narrative/21_bibliography.bib`, `21_id_to_bibkey.csv`, `21_results_discussion.tex` — bibliografia e fragmento LaTeX |
| 23 | `s23_build_full_manuscript.py` + `paper_content.py` | `manuscripts/elsevier_survey.tex`, `23_manuscript_build_report.json` e `survey/` completo — manuscritos elsarticle e Elsevier CAS gerados de uma fonte compartilhada |

Os passos 7→8→9→10→11→12 encadeiam pelos próprios defaults: cada script lê a
saída numerada do anterior sem precisar de argumento. Passos 2–5 são executados
por base e precisam de caminho explícito.

Ferramentas avulsas, fora do fluxo, ficam em `research/scripts/utils/`:
`csv_list_columns.py`, `sort_csv.py`, `xlsx_to_csv.py` e
`pair_review_compare_csv_results.py` (esta última com caminhos obsoletos —
ver aviso no próprio arquivo).

### Decisões fixadas (resumo)

- **Sem `fetch_literature.py`**: o corpus vem estritamente das 6 bases; nenhuma
  outra fonte é injetada.
- **PDFs órfãos** (sem correspondência DOI → título → fuzzy) são descartados
  (`results/03_pdf_orphans.jsonl`).
- **Colunas `PDF_*`** são adicionadas **lado a lado**, sem sobrescrever os
  campos originais; a coerência é avaliada à parte e, se ok/parcial, **preenche
  só o que falta**.
- **Dedup de PDFs** por hash `MD5` do DOI (ou do título) — arquivos de nomes
  diferentes do mesmo paper colapsam no mesmo arquivo; DOI repetido nunca
  re-baixa (`skipped_exists`).
- **PDFs baixados apenas por acesso legal**; Sci-Hub foi tentado (CAPTCHA PoW
  resolvido), mas os DOIs da pesquisa não existem no banco → 0 PDFs.
- **Avaliações de relevância são incrementais e jamais excluem documentos**;
  a exclusão final é decisão do revisor (etapa 14).
- **Numeração de scripts e artefatos**: o número no nome indica a ordem de
  execução, e o nome do arquivo de saída carrega o número da etapa que o
  produziu. A etapa 14 não tem script — a lacuna é proposital na sequência.

---

## Estado atual e o que resta

1. **Taxonomia RQ2 — concluída em 2026-11-22** — 14 novos valores adotados em
   `new.txt`, 68 recodificações em 46 papers INCLUDE e 77 gaps mantidos como
   achado/pendência; detalhes em
   [`5-full-text-triage.md`](5-full-text-triage.md).
2. **Diagrama PRISMA visual — concluído em 2026-11-22** — figuras em
   `results/19_prisma/19_prisma_flow.{svg,pdf,png}` e contagens auditadas em
   `19_prisma_flow_data.json`; motivos das 69 exclusões em
   `19_title_abstract_exclusion_reasons.csv`.
3. **Tabelas de síntese — concluídas em 2026-11-22** — evidências RQ1/RQ3/RQ4 e
   matriz/contagens RQ2 para os 97 INCLUDE em `results/20_synthesis/`, sem
   codificação temática heurística; detalhes em
   [`5-full-text-triage.md`](5-full-text-triage.md).
4. **Síntese narrativa e escrita — concluída em 2026-11-22** — outline e prosa
   Results/Discussion em `results/21_narrative/`, com 34 `Paper_IDs` mapeados
   para bibliografia e fragmento LaTeX gerado na etapa 22.
5. **Manuscrito elsarticle completo — atualizado em 2026-11-24** —
   `research/manuscripts/elsevier_survey.tex` integra frontmatter, Introduction,
   Related Work como placeholder decidido, Research Design com PRISMA e tabelas
   auditadas, Findings em quatro seções RQ1–RQ4, Discussion, Conclusion,
   apêndices e bibliografia com 38 entradas. PDF: 27 páginas, 0 erros. O template
   `core/templates/elsevier/elsevier.tex` permanece intacto.
6. **Manuscrito Elsevier CAS completo — concluído em 2026-11-24** — `survey/`
   contém `main.tex`, frontmatter, Introduction, Research Design, Findings,
   Discussion, Conclusion, apêndices ativos e `references.bib` com as mesmas 38
   entradas. PDF: 15 páginas, 0 erros. Abstract com 235 palavras, 5 highlights
   (69–71 caracteres) e 8 keywords.

> Os 33 registros sem PDF permanecem excluídos por indisponibilidade de full
> text; a lista final está em
> `research/results/fulltext-triage/17_missing_pdfs_final.txt`. O caso `C02_01`
> é distinto: PDF disponível, mas excluído após leitura por ser um modelo
> nativo de event logs, não um método LLM para Process Mining. As tentativas de
> recuperação de `C01_15`, `C02_04` e `C02_11` estão registradas em
> `17_pdf_recovery_attempts.md`.

---

## Material de trabalho

- **Acumulador final** (todas as análises): `research/results/13_screening/annotated_master.csv`
- **Recortes por categoria**: `research/results/13_screening/{01_both_relevant,02_review_term_only,03_review_sem_only,04_neither}.csv` + `split_report.json`
- **Decisões humanas**: `research/results/14_revisados/` (4 arquivos, coluna de decisão 0/1/2)
- **Desfechos finais**: `research/results/15_finais/{01_approved_full_text,02_undecided,03_rejected}.csv` + `decision_report.json`
- **Filas de leitura por tema**: `research/results/16_clusters/16_clustered.csv`
  (131 linhas, 9 colunas novas), `clusters/C01…C08_*.csv`,
  `16_cluster_reading_sheet.md` + `16_cluster_report.json`
  → método em [`4-full-text-clustering.md`](4-full-text-clustering.md)
- **Triagem de full text**: `research/results/fulltext-triage/`
  (`c0X_triage_extraction.csv`, `c0X_triage_notes.md`, `text/`, `figures/`)
   → consolidada em `17_unified_triage_extraction.csv` por
   `research/scripts/s17_unify_full_text_triage_csvs.py`, com validação,
   resumo, recuperação de PDF e auditoria da taxonomia nos artefatos `17_*`
   → método e resultados em [`5-full-text-triage.md`](5-full-text-triage.md)
 - **Diagrama PRISMA visual**: `research/results/19_prisma/`
   (`19_prisma_flow.svg`, `.tex`, `.pdf`, `.png`, `19_prisma_flow_data.json`,
   `19_prisma_flow.md`, `19_title_abstract_exclusion_reasons.csv`)
   → gerado por `research/scripts/s19_build_prisma_figure.py`
 - **Tabelas de síntese RQ1–RQ4**: `research/results/20_synthesis/`
   (`20_rq1_evidence.csv`, `20_rq1_counts.csv`, `20_rq2_taxonomy_matrix.csv`,
   `20_rq2_taxonomy_counts.csv`, `20_rq3_evidence.csv`,
   `20_rq3_evaluation_counts.csv`, `20_rq4_evidence.csv`,
   `20_synthesis_report.json`, `20_synthesis.md`)
   → geradas por `research/scripts/s20_build_rq_synthesis_tables.py`
  - **Rascunho de Results/Discussion**: `research/results/21_narrative/`
    (`21_rq1_rq4_outline.md`, `21_results_discussion_draft.md`,
    `21_results_discussion.tex`, `21_bibliography.bib`, `21_id_to_bibkey.csv`,
    `21_manuscript_build_report.json`)
    → prosa e artefatos LaTeX derivados das tabelas 20_*
  - **Manuscritos completos**: `research/manuscripts/`
    (`elsevier_survey.tex`, `elsevier_survey.pdf`,
    `23_manuscript_build_report.json`) e `survey/`
    (`main.tex`, `main.pdf`, capítulos, tabelas, figuras, apêndices,
    `references.bib`)
    → formatos elsarticle e Elsevier CAS gerados por `s23` a partir de
    `research/scripts/paper_content.py`, sem editar
    `core/templates/elsevier/elsevier.tex`


- **PDFs**: `research/articles/baseline/` (258 arquivos, 474 MB; 62 pertencem
  aos 200 registros finais — fontes: `pdfs_metadata` 28, baseline 18,
  vínculo manual 7, Semantic Scholar 5, Unpaywall 2, OpenAlex 2)
- **Análises automáticas por registro**: colunas `Related to Survey`, `Reason`,
  `Semantically Relevant`, `Semantic Score`, `Relevance Category`

---

## Registro de decisões

| Data | Decisão |
|------|---------|
| 2026-07-28 | Estratégia semi-automatizada: busca manual por base (advanced search) + export CSV, em vez de APIs |
| 2026-09-07 | PDFs obtidos apenas por acesso legal (Unpaywall/OpenAlex/Semantic Scholar/manual); Sci-Hub só se o conteúdo existir |
| 2026-09-07 | `fetch_literature.py` descontinuado; corpus = exclusivamente as 6 bases consolidadas |
| 2026-09-07 | arXiv fundido por fuzzy com a versão publicada; sem DOI (30) ficam sem keywords/enrichment |
| 2026-09-07 | Colunas `PDF_*` lado a lado (sem sobrescrever originais); coerência avaliada à parte |
| 2026-09-07 | Avaliações de relevância incrementais (saída→entrada) e **sem exclusão**; `s13_split_relevance_categories.py` só organiza a revisão em `13_screening/` |
| 2026-09-28 | **Triagem humana concluída** nos 200 registros: 84 aprovados p/ full text, 47 indecisos, 69 rejeitados. Registrada em `14_revisados/` e consolidada por `s15_aggregate_screening_decisions.py` em `15_finais/`. Reconciliação com `annotated_master.csv`: 200/200 casados, 0 divergências |
| 2026-09-28 | As 4 planilhas revisadas usaram nomes de coluna diferentes (`Accepted?`, `Accept?`, `Rejected?`) para a **mesma** escala 0/1/2; o mapeamento ficou explícito em `DECISION_COLUMN_OVERRIDES` |
| 2026-09-28 | Scripts e artefatos renumerados pela ordem de execução: prefixo `sNN_` nos scripts (letra obrigatória — módulo Python não pode começar com dígito) e `NN_` nos arquivos de `results/` |
| 2026-09-28 | A etapa 14 (revisão humana) entra na numeração sem script; `s15` passa a 15 e `14_revisados/` marca a lacuna |
| 2026-09-28 | Etapa 8 é o caminho crítico (204→200) e não um beco sem saída; `s09` consome `08_unified_filtered.csv`. Defaults encadeados 07→08→09→10→11→12 |
| 2026-09-28 | **Etapa 16**: 84 aprovados + 47 indecisos agrupados por proximidade semântica (title+keywords+abstract, `all-MiniLM-L6-v2` → PCA(5) → KMeans k=8) em 8 filas de leitura. Nenhum registro excluído, nenhuma decisão alterada: é organização de leitura, não taxonomia |
| 2026-09-28 | `k=8` fixo em vez de escolhido por silhueta — o sweep de 45 combinações mostra que a silhueta premia `k` baixo com um grupo de 45 e `k` alto com grupos minúsculos, nenhum dos dois útil como fila de leitura. O sweep completo fica no relatório |
| 2026-09-28 | No agrupamento, ficam de fora `Publication Title` (metadado de conferência, agruparia por venue), os scores e motivos das etapas 10–12 (derivados do mesmo texto — seria circular) e `OpenAlex Concepts` (coluna vazia). Reconciliação de título normalizado 131/131, igual à da etapa 15 |
| 2026-09-28 | `s04` agora exige `-i` explícito: o default anterior apontava para a saída da etapa 9, tornando a cadeia circular. Na prática roda por base, in-place |
| 2026-11-22 | **Etapa 17**: triagem de full text concluída para os 131 registros; 98 PDFs lidos, 97 INCLUDE e 34 EXCLUDE (33 sem PDF + `C02_01`). `s17_unify_full_text_triage_csvs.py` consolida os 8 CSVs e reconcilia com `16_clustered.csv`; `errors: []` e apenas 4 warnings (`Read_Order` legados de C05) |
| 2026-11-22 | **Recuperação de PDF**: `C02_11` passou a usar o PDF correto de Su et al. (DOI `10.3390/computers14110481`) via UTS OA, com texto reextraído e decisão mantida em INCLUDE; `C01_15` e `C02_04` falharam na recuperação, foram excluídos por `Full text unavailable` e tiveram arquivos inválidos/duplicados movidos para `quarantine/`. Correções de título/autores em `C02_07` e do typo em `C03_08` |
| 2026-11-22 | **Etapa 18 — taxonomia RQ2**: 14 novos valores adotados (2 por dimensão), 68 recodificações em 46 papers INCLUDE, 2 registros EXCLUDE pulados e 77 gaps remanescentes; auditoria em `17_taxonomy_recode_audit.csv` |
| 2026-11-22 | **Etapa 19 — diagrama PRISMA visual**: apenas em `research/results/19_prisma/`, sem tocar `core/templates/`. Números auditados: 353 identificados, 149 duplicados, 204 após dedup, 4 book chapters, 200 triados, 69 exclusões por título/resumo (23 sem PM, 4 sem LLM, 16 LLM como objeto, 26 outro escopo), 131 buscados, 33 sem PDF, 98 avaliados, 1 excluído, 97 incluídos |
| 2026-11-22 | **Etapa 20 — tabelas de síntese RQ1–RQ4**: escopo restrito aos 97 INCLUDE; nenhuma codificação temática heurística. `s20_build_rq_synthesis_tables.py` valida totais, clusters, vocabulário, 14 novos valores, 77/104 marcadores das notas curadas e ausência de evidência RQ em EXCLUDE; artefatos em `research/results/20_synthesis/` |
| 2026-11-22 | **Etapas 21–22 — prosa e bibliografia**: outline e rascunho Results/Discussion derivados apenas das tabelas 20_*; `s22_build_manuscript_draft.py` mapeia 34 `Paper_IDs` (30 INCLUDE, 4 EXCLUDE citados só no fluxo/limitações), gera chaves `<surname><year><titleword>`, 23 DOIs e fragmento LaTeX com 50 citações e 4 tabelas; compilação validada com `article`+`natbib` e stub de `booktabs` |
| 2026-11-22 | **Etapa 23 — manuscrito Elsevier completo**: `s23_build_full_manuscript.py` gera `research/manuscripts/elsevier_survey.tex` sem tocar o template; título/abstract/highlights/keywords redigidos, autores e declarações em TODO, Related Work adiado por decisão, PRISMA e fragmento 22 integrados, agenda convertida para tabela LaTeX; validação externa com `article`+`natbib`+`plainnat` e stub de `booktabs` passou com 20 páginas e 0 erros |
| 2026-11-22 | **Build Elsevier real**: corrigidos `\ead` (sem `\textbf`) e `\graphicspath` no gerador; pacotes `elsarticle`, `elsarticle-harv.bst`, `booktabs`, `pdftexcmds`, `infwarerr` e `etoolbox` instalados em `~/texmf` a partir de `.deb` do Ubuntu, sem sudo. `pdflatex`→`bibtex`→`pdflatex`×2 gerou `elsevier_survey.pdf` com 21 páginas, 0 erros e 0 citações/referências/labels indefinidos |
| 2026-11-24 | **Formatos duplos com fonte compartilhada**: `s23` passou a gerar elsarticle e Elsevier CAS a partir de `research/scripts/paper_content.py`. Introduction atual foi replicada no CAS; Review Method virou Research Design no modelo do survey; Findings ficaram com quatro seções semânticas RQ1–RQ4; Related Work permanece TODO; bibliografia unificada com 38 entradas; tabela de seleção preservou colunas com `--` nas células sem evidência; apêndices do CAS ativados |
| 2026-11-24 | **Build Elsevier CAS**: classe `cas-sc.cls` e dependências (`makecell`, `xstring`, `footmisc`, `stfloats`, `multirow`, `xcolor`, `moreverb`, `wrapfig`, `longtable`) instaladas em `~/texmf` via CTAN, sem sudo. O diagrama PRISMA no CAS passou a incluir `19_prisma_flow.pdf`, eliminando a dependência de TikZ. `pdflatex`→`bibtex`→`pdflatex`×2 gerou `survey/main.pdf` com 14 páginas, 0 erros e 0 citações/referências/labels indefinidos |
| 2026-11-24 | **Rebuild elsarticle final**: `elsevier_survey.pdf` regerado com 25 páginas, 0 erros e 0 citações/referências/labels indefinidos; `23_manuscript_build_report.json` passou a registrar status/páginas reais dos dois formatos |
| 2026-11-24 | **Revisão de redação em both formats**: [1] (`yeshchenko2024survey`) movido para a frase sobre a abertura típica de surveys da revista; RQ2–RQ4 reescritas na redação fornecida e replicadas na introdução; 3.1 ganhou o objetivo do survey; 3.3 ganhou definições de LLM/foundation model e regras IC2/EC6; 3.4 ganhou os blocos Screening, Full-text retrieval and assessment, Results e Amendments to the protocol com os números auditados |
| 2026-11-24 | **Rebuild após revisão de redação**: elsarticle com 27 páginas e CAS com 15 páginas, ambos com 0 erros e 0 citações/referências/labels indefinidos |
