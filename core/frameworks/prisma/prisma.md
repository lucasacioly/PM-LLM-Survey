# Protocolo inicial de revisão sistemática orientado por PRISMA

## 1. Tema e objetivo

Tema: uso de Large Language Models (LLMs) para tarefas de Process Mining.

Objetivo geral:

Identificar, organizar e sintetizar a literatura que aplica LLMs a problemas de Process Mining, com foco em tarefas, arquiteturas, estratégias de avaliação e desafios abertos.

## 2. Perguntas de pesquisa

1. Quais tarefas de Process Mining têm sido abordadas com LLMs?
2. Quais arquiteturas, modelos e estratégias de integração entre LLMs e dados de processo foram propostas?
3. Como os estudos avaliam desempenho, robustez e aplicabilidade prática?
4. Quais lacunas e desafios abertos permanecem para a área?

## 3. Escopo da revisão

- Escopo temporal: estudos publicados a partir de 2020, considerando a emergência recente de LLMs.
- Idioma: inglês.
- Tipo de estudo: artigos revisados por pares, artigos de conferência, preprints relevantes e estudos aplicados com foco explícito em Process Mining + LLMs.

## 4. Critérios de elegibilidade

### Inclusão
- Estudos que aplicam LLMs, foundation models ou modelos generativos a tarefas de Process Mining.
- Estudos que abordam descoberta, conformidade, melhoria, predição, recomendação, abstração de eventos ou interpretação de logs.
- Trabalhos com foco explícito em dados de processo, logs de eventos, BPM ou workflows.

### Exclusão
- Trabalhos que discutem LLMs sem aplicação direta a Process Mining.
- Artigos sobre BPM tradicional sem uso de LLMs.
- Estudos puramente teóricos sem proposta metodológica ou experimental.
- Trabalhos em idiomas diferentes de inglês.

## 5. Fontes de informação

As buscas devem ser conduzidas nas seguintes bases e repositórios:
- Scopus
- Web of Science
- IEEE Xplore
- ACM Digital Library
- SpringerLink
- ScienceDirect
- arXiv

Além disso, deve ser realizada busca manual por referências relevantes e snowballing (referências e citações).

## 6. Estratégia de busca

### String de busca base

(process mining OR process discovery OR conformance checking OR process enhancement OR event log)
AND
(large language model OR large language models OR LLM OR foundation model OR generative AI OR GPT OR BERT)

### Versão mais ampla para bases indexadas

("process mining" OR "process discovery" OR "conformance checking" OR "process enhancement" OR "event log")
AND
("large language model" OR "large language models" OR llm OR "foundation model" OR "generative ai" OR gpt OR bert)

### Versão para bases como Scopus/Web of Science

TITLE-ABS-KEY(
  ("process mining" OR "process discovery" OR "conformance checking" OR "process enhancement" OR "event log")
  AND
  ("large language model" OR "large language models" OR llm OR "foundation model" OR "generative ai" OR gpt OR bert)
)

## 7. Processo de seleção

1. Coleta inicial dos registros em cada base.
2. Remoção de duplicatas.
3. Triagem por título e resumo.
4. Leitura completa dos estudos elegíveis.
5. Extração de dados e síntese.

Recomenda-se usar dois revisores independentes para triagem e extração, com resolução de divergências por consenso.

## 8. Campos de extração

- Título, autores, ano, venue
- Tipo de estudo
- Tarefa de Process Mining abordada
- Modelo/arquitetura LLM usada
- Fonte de dados/processo
- Estratégia de avaliação
- Métricas empregadas
- Dataset ou benchmark
- Limitações e desafios reportados

## 9. Síntese esperada

A revisão deverá categorizar os estudos em:
- tarefas de Process Mining atendidas por LLMs;
- padrões arquiteturais e pipelines de integração;
- estratégias de avaliação;
- lacunas metodológicas e open challenges.

## 10. PRISMA flow (modelo preliminar)

- Registros identificados: a preencher
- Registros removidos por duplicidade: a preencher
- Registros triados: a preencher
- Artigos avaliados em texto completo: a preencher
- Estudos incluídos: a preencher
- Motivos de exclusão: a preencher
