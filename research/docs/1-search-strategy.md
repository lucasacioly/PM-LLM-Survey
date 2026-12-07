# Estratégia de Busca Detalhada para a Revisão Sistemática

## String de Busca Principal (Conceitual)


(process mining OR process discovery OR conformance checking)
AND
(large language model OR LLM OR ChatGPT OR GPT OR GPT-5 OR GPT-4 OR GPT-3 OR foundation model)
---

## Restrições Gerais e Filtros

- **Período de publicação:** 2022 a 2026 (PUBYEAR > 2021 AND PUBYEAR < 2027).
- **Idioma:** Inglês.
- **Campos:** título, resumo e palavras-chave (TITLE-ABS-KEY).
- **Tipos de documento (Formatos aceitos):** 
  - Artigo de Periódico (*Journal Article / Article*)
  - Artigo de Conferência / Anais (*Conference Paper / Proceedings*)

---

## Queries Detalhadas por Base de Dados

### Scopus
*Acessar: [Advanced Search](https://www.scopus.com/pages/search/publications?type=advanced)*

TITLE-ABS-KEY (("process mining" OR "process discovery" OR "conformance checking")
AND ("large language model" OR "LLM" OR "ChatGPT" OR "GPT" OR "GPT-5" OR "GPT-4" OR "GPT-3" OR "foundation model"))
AND PUBYEAR > 2021 AND PUBYEAR < 2027 AND (DOCTYPE(cp) OR DOCTYPE(ar)) AND LANGUAGE(english)

### Web of Science
*Acessar: https://www.webofscience.com/wos/woscc/advanced-search*

TS=(
  ("process mining" OR "process discovery" OR "conformance checking")
  AND
("large language model" OR "llm" OR "chatgpt" OR "gpt" OR "gpt-5" OR "gpt-4" OR "gpt-3" OR "foundation model")
)
AND PY=(2022-2026)
AND DT=(Article OR Proceedings Paper)
AND LA=(English)

### IEEE Xplore
*Acessar: https://ieeexplore.ieee.org/search/advanced/command*

(("All Metadata":"process mining" OR "All Metadata":"process discovery" OR "All Metadata":"conformance checking")
AND
("All Metadata":"large language model" OR "All Metadata":"llm" OR "All Metadata":"chatgpt" OR "All Metadata":"gpt" OR "All Metadata":"gpt-5" OR "All Metadata":"gpt-4" OR "All Metadata":"gpt-3" OR "All Metadata":"foundation model"))

Filtros adicionais na interface:

* Year: 2022 – 2026

* Content Type: Journals, Conferences

* Language: English

### ACM Digital Library
*Acessar: https://dl.acm.org/search/advanced*

(Abstract:("process mining" OR "process discovery" OR "conformance checking") OR Title:("process mining" OR "process discovery" OR "conformance checking") OR Keyword:("process mining" OR "process discovery" OR "conformance checking"))
AND
(Abstract:("large language model" OR llm OR chatgpt OR gpt OR "gpt-5" OR "gpt-4" OR "gpt-3" OR "foundation model") OR Title:("large language model" OR llm OR chatgpt OR gpt OR "gpt-5" OR "gpt-4" OR "gpt-3" OR "foundation model") OR Keyword:("large language model" OR llm OR chatgpt OR gpt OR "gpt-5" OR "gpt-4" OR "gpt-3" OR "foundation model"))

Filtros adicionais na interface:

* Search Within: The ACM Full-Text Collection

* Publication Date: From: Jan/2022 to Dec/2026

* Content Type: Research-Article, Proceeding

*Limitação:* o ACM não oferece filtro de idioma.

### Springer Nature Link 
*Acessar: https://link.springer.com/advanced-search*

("process mining" OR "process discovery" OR "conformance checking") AND ("large language model" OR "llm" OR "chatgpt" OR "gpt" OR "gpt-5" OR "gpt-4" OR "gpt-3" OR "foundation model")

Filtros adicionais na interface:

* Date Published: Custom dates -> Start year: 2022 / End year: 2026

* Content Type: Article, Conference Paper

* Language: English

*Limitação:* o Springer não oferece busca restrita a título/resumo/palavras-chave — a busca ocorre sobre o texto completo.

### arXiv
*Acessar: https://arxiv.org/search/advanced*

(ti:"process mining" OR ti:"process discovery" OR ti:"conformance checking" OR abs:"process mining" OR abs:"process discovery" OR abs:"conformance checking")
AND
(ti:"large language model" OR ti:"LLM" OR ti:"ChatGPT" OR ti:"GPT" OR ti:"GPT-5" OR ti:"GPT-4" OR ti:"GPT-3" OR ti:"foundation model" OR abs:"large language model" OR abs:"LLM" OR abs:"ChatGPT" OR abs:"GPT" OR abs:"GPT-5" OR abs:"GPT-4" OR abs:"GPT-3" OR abs:"foundation model")

Filtros adicionais na interface:

* Termos de busca no resumo ou título (foi feita a união entre `ti:` e `abs:` para equivaler ao TITLE-ABS-KEY)
* Date Range: **Submitted date**: From: 2022-01-01 To: 2026-12-31

*Limitações:* o arXiv não oferece campo de palavras-chave nem filtros de idioma ou tipo de documento — todos os documentos são preprints.


## Primeira rodada sugerida

- Período: 2022–2026.
- Idioma: inglês.
- Foco: estudos aplicados a Process Mining com uso explícito de LLMs, com interseção presente no título, resumo ou palavras-chave.