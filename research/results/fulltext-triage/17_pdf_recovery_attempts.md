# Tentativas de recuperação de PDF — 2026-11-22

Escopo: `C01_15`, `C02_04`, `C02_11`. Registro gerado após a autorização do usuário para corrigir mapeamentos de PDF e recodificar as linhas afetadas dos CSVs de triagem. Nenhuma tentativa usou credenciais ou fontes pagas.

## Resumo

| ID | DOI | Resultado | PDF final |
|---|---|---|---|
| C01_15 | `10.1109/cict64037.2024.10899487` | Falha | Nenhum; `NOT_FOUND`/`EXCLUDE` |
| C02_04 | `10.1007/978-3-032-02929-4_16` | Falha | Nenhum; `NOT_FOUND`/`EXCLUDE` |
| C02_11 | `10.3390/computers14110481` | Sucesso | UTS OA válido; `FOUND`/`INCLUDE` |

## Tentativas prévias registradas localmente

Fonte: `/home/lucas/research/proc-mine/research/sources/consolidated/scopus_with_pdfs.csv`  
SHA-256 do arquivo de origem: `83b290ab818d70d12935da24d73c2d960e2f6a13d3f9d8ea99546b0d306f6b6f`

| DOI | Linha | Tentativas registradas | `Download Status` | Desfecho |
|---|---:|---|---|---|
| `10.1007/978-3-032-02929-4_16` | 15 | `unpaywall`, `semantic_scholar`, `openalex`, `scihub` | `failed` | Nenhum PDF; `PDF Source=none`; `PDF Size=0` |
| `10.3390/computers14110481` | 89 | `unpaywall`, `semantic_scholar`, `openalex`, `scihub` | `failed` | Nenhum PDF no pipeline anterior; recuperado manualmente nesta sessão via UTS |
| `10.1109/cict64037.2024.10899487` | 98 | `unpaywall`, `semantic_scholar`, `openalex`, `scihub` | `failed` | Nenhum PDF; `PDF Source=none`; `PDF Size=0` |

## C02_11 — An Adaptive Multi-Agent Framework for Semantic-Aware Process Mining

DOI: `10.3390/computers14110481`

| # | Fonte | URL | Arquivo / hash | Desfecho |
|---:|---|---|---|---|
| 1 | UTS Library repository | `https://opus.lib.uts.edu.au/rest/bitstreams/985cb6d9-9b31-4fc1-9912-2e7e38cbc8f7/retrieve` | `/tmp/opencode/C02_11_uts.pdf`; SHA-256 `1f37ff4b41e69c8889765cc7761e763e0a84da91ca55863a942114eecff5c560` | **Sucesso.** `pdftotext` confirmou título, autores e DOI. Instalado em `/home/lucas/research/proc-mine/research/articles/baseline/C02/An Adaptive Multi-Agent Framework for Semantic-Aware Process Mining.pdf` com o mesmo SHA-256. |
| 2 | MDPI landing page | `https://www.mdpi.com/2073-431X/14/11/481` | Nenhum arquivo salvo; sem hash | **Falha.** `curl: (22) The requested URL returned error: 403`. |
| 3 | PDF anteriormente mapeado | arXiv `2512.19841v1` | SHA-256 `1581c96c25e5feb9df272821bc4954bc58f5c876fc106916ddb1b1ab9c61dd4a` | **Rejeitado.** Paper diferente: *A Multi-Agent Retrieval-Augmented Framework for Work-in-Progress Prediction*, de Bibalan et al. Movido para quarentena. |

Validação do PDF aceito:

- Título: `An Adaptive Multi-Agent Framework for Semantic-Aware Process Mining`.
- Autores: `Xiaohan Su`; `Bin Liang`; `Zhidong Li`; `Yifei Dong`; `Justin Wang`; `Fang Chen`.
- DOI no texto: `10.3390/computers14110481`.
- Texto reextraído: `/home/lucas/research/proc-mine/research/results/fulltext-triage/text/C02_11.txt`; SHA-256 `f586b286a599cc7724af8947a17d51f03cfe151d9c46d8beebae75cdb8978bc4`.
- Figuras: `/home/lucas/research/proc-mine/research/results/fulltext-triage/figures/C02_11/` recriado; `pdfimages -list` não listou imagens raster; evidência visual registrada como `caption-only`.

## C02_04 — Enhancing Predictive Process Monitoring on Small-Scale Event Logs Using LLMs

DOI: `10.1007/978-3-032-02929-4_16`

| # | Fonte | URL | Arquivo / hash | Desfecho |
|---:|---|---|---|---|
| 1 | OpenAlex | `https://api.openalex.org/works/https://doi.org/10.1007/978-3-032-02929-4_16` | `/tmp/opencode/C02_04_openalex.json`; SHA-256 `b2e710751ef3a768db2984cadf92aa21796198219c7e363dcefcf073286920b8` | **Falha.** `is_oa=false`, `oa_status=closed`, `oa_url=null`, `any_repository_has_fulltext=false`, `locations[].pdf_url=null`. |
| 2 | Crossref | `https://api.crossref.org/works/10.1007/978-3-032-02929-4_16` | `/tmp/opencode/C02_04_crossref.json`; SHA-256 `0829192719daf7da6f97c2d683ceea5a1d710df289c3b44c2307828bb6b44306` | **Falha.** Único link utilizável: `https://link.springer.com/content/pdf/10.1007/978-3-032-02929-4_16`, marcado como `similarity-checking`; não é PDF claro. |
| 3 | Handle Padova / Research Unipd | `https://hdl.handle.net/11577/3561298` | `/tmp/opencode/C02_04_handle.html`; SHA-256 `039627df116234fb27f95760e09756714ec8928c48f19a16baaa0d6e2e639dbe` | **Falha.** HTTP 403 após redirecionamento para `https://www.research.unipd.it/handle/11577/3561298`; nenhum link PDF encontrado no HTML. |
| 4 | Mapeamento anterior local | PDF/texto antigos de `C02_04` | Texto SHA-256 `90c296770c13fd4fb33536a26261fa10692c20ca7a8a1e3a397378b8dc6a2ef7` | **Rejeitado.** Conteúdo byte-idêntico a `C02_13.txt` (*Enhancing Predictive Process Monitoring Using Semantic Information*). Texto e figuras movidos para quarentena. |

Resultado: nenhum PDF válido obtido. `C02_04` ficou `PDF_Status=NOT_FOUND`, `Include_Exclude=EXCLUDE`, `Exclusion_Reason=Full text unavailable`.

## C01_15 — Leveraging LLMs for Context-Aware Process Mining and Analysis on Multi-Source Data

DOI: `10.1109/cict64037.2024.10899487`

| # | Fonte | URL | Arquivo / hash | Desfecho |
|---:|---|---|---|---|
| 1 | OpenAlex | `https://api.openalex.org/works/https://doi.org/10.1109/cict64037.2024.10899487` | `/tmp/opencode/C01_15_openalex.json`; SHA-256 `f743fc1511aa0169782accdd431bf39c47dfb713c9013ba5c1d69606c840703c` | **Falha.** `is_oa=false`, `oa_status=closed`, `oa_url=null`, `any_repository_has_fulltext=false`; apenas localização de landing page DOI. |
| 2 | Crossref | `https://api.crossref.org/works/10.1109/cict64037.2024.10899487` | `/tmp/opencode/C01_15_crossref.json`; SHA-256 `d3fe575f26dcc9782605cb10c0ae88b12e9786b15a0aaf8b3dce42da72f2bdf7` | **Falha.** Link IEEE: `http://xplorestaging.ieee.org/ielx8/10899100/10899433/10899487.pdf?arnumber=10899487`. |
| 3 | IEEE staging (via Crossref) | `https://xplorestaging.ieee.org/ielx8/10899100/10899433/10899487.pdf?arnumber=10899487` | `/tmp/opencode/C01_15_ieee.bin`; SHA-256 `f76e15634687ba67b4bfed5589310a4b7b4176b85fc4f3d908cf88415714d61f` | **Falha.** HTTP 418, `text/html`, 15410 bytes; não é PDF. |
| 4 | Mapeamento anterior local | PDF/texto antigos de `C01_15` | PDF SHA-256 `84be699dd0b5042d18e39cb5f409f301e73c4046614f1a220733a85cf9c4a55d` | **Rejeitado.** Paper diferente: *Leveraging Large Language Models (LLMs) for Process Mining (Technical Report)*, de Berti e Qafari, arXiv `2307.12701v1`. PDF, texto e figuras movidos para quarentena. |

Resultado: nenhum PDF válido obtido. `C01_15` ficou `PDF_Status=NOT_FOUND`, `Include_Exclude=EXCLUDE`, `Exclusion_Reason=Full text unavailable`.

## Arquivos em quarentena

Diretório: `/home/lucas/research/proc-mine/research/results/fulltext-triage/quarantine/`

- `C02_11_WRONG-PDF_A-Multi-Agent-Retrieval-Augmented-Framework-for-Work-in-Progress-Prediction.pdf`
- `C02_11_WRONG-TEXT_Bibalan-WiP-RAG.txt`
- `C02_11_WRONG-FIGURES_Bibalan-WiP-RAG/`
- `C02_04_DUPLICATE-OF-C02_13_Yuan-Semantic-Information.txt`
- `C02_04_DUPLICATE-OF-C02_13_figures/`
- `C01_15_WRONG-PDF_Leveraging-Large-Language-Models-LLMs-for-Process-Mining-Technical-Report.pdf`
- `C01_15_WRONG-TEXT_Berti-Qafari-Technical-Report.txt`
- `C01_15_WRONG-FIGURES_Berti-Qafari-Technical-Report/`
