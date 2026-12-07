# Proposta de Pesquisa e Perguntas de Pesquisa


## 1. Visão geral

- Escrever um survey sobre LLMs aplicados a Process Mining, discutindo, no final, as *open challenges*.
- Submeter para o periódico *Information Systems* ([link](https://www.sciencedirect.com/journal/information-systems)), que publica muitos artigos de process mining.
- O survey analisa a literatura e, além disso, propõe uma **agenda de pesquisa** relevante para a área.
- A seção de **"Open Challenges"** seria central — possivelmente uma das principais contribuições do artigo. Em um tema emergente como LLMs + process mining, a literatura ainda é pequena, dispersa e muito experimental. Portanto, além de organizar o que existe, o artigo precisa mostrar por que a área ainda está aberta e quais problemas científicos relevantes permanecem sem solução.

---

## 2. Fundamentação (justificativa)

A mineração de processos (PM) tradicionalmente depende de *logs* estruturados e algoritmos determinísticos para descoberta e verificação de conformidade. Recentemente, o avanço dos *Large Language Models* (LLMs) introduziu novas possibilidades para o campo, permitindo interação em linguagem natural, interpretação semântica e suporte à decisão.

Apesar dos resultados iniciais promissores, há uma tendência na literatura emergente (e no mercado) de tratar os LLMs como motores analíticos autônomos capazes de substituir as ferramentas clássicas. No entanto, o uso de LLMs de forma isolada em dados de processos introduz riscos críticos, como:

- alucinação de métricas;
- falta de rastreabilidade (ancoragem de evidências);
- problemas de privacidade.

Para que a área avance além do entusiasmo tecnológico inicial, é fundamental:

1. mapear a direção atual das pesquisas;
2. consolidar uma taxonomia das arquiteturas existentes;
3. e, mais importante, expor de forma crítica os **desafios em aberto** (*open challenges*) que impedem a adoção segura e confiável dessas tecnologias em sistemas de informação reais.

---

## 3. Objetivos

### 3.1 Objetivo geral

Apresenta os objetivos e questões que a pesquisa irá abordar:

- Analisar e organizar a literatura emergente sobre a aplicação de LLMs em Process Mining;
- Consolidar uma taxonomia das abordagens existentes (tarefas, artefatos, papéis do LLM, arquiteturas de integração);
- Mapear estratégias de avaliação, métricas e *benchmarks*;
- Expor de forma crítica os desafios em aberto e propor uma agenda de pesquisa para a área.

### 3.2 Perguntas de pesquisa (Research Questions)

| ID  | Pergunta de pesquisa |
|-----|----------------------|
| **RQ1** | Como tem evoluído a literatura sobre a aplicação de LLMs em Process Mining e quais são os principais casos de uso já documentados? |
| **RQ2** | Qual taxonomia pode ser estabelecida para mapear a área, considerando as tarefas de mineração de processos, os artefatos utilizados, os papéis exercidos pelo LLM e as arquiteturas de integração? |
| **RQ3** | Quais são as estratégias, métricas e benchmarks atualmente utilizados para avaliar a correção, utilidade e desempenho desses sistemas híbridos? |
| **RQ4** | Quais são os desafios em aberto (*open challenges*) para a confiabilidade, validação, privacidade e adoção prática de sistemas de Process Mining auxiliados por LLMs? |

### 3.3 Hipóteses

> *Pendente de definição — as hipóteses serão derivadas das perguntas de pesquisa durante o desenvolvimento do survey.*

---

## 4. Critérios de elegibilidade

Especifica os critérios de inclusão e exclusão.

### 4.1 Critérios de Inclusão (CI)

- **CI 1:** Artigos que combinem explicitamente LLMs com a área de process mining.
- **CI 2:** Trabalhos que apliquem LLMs a tarefas analíticas de processos, como descoberta de processos, conformidade, monitoramento preditivo ou geração de relatórios de processos.
- **CI 3:** Artigos publicados em veículos acadêmicos (conferências, periódicos) ou repositórios de *preprints* reconhecidos (como o arXiv).
- **CI 4:** Artigos publicados ou indexados com data entre 2022 e 2026. O marco inferior corresponde ao lançamento do ChatGPT (novembro de 2022), evento que marca a adoção prática e massiva dos LLMs; não há registros que combinem LLMs e mineração de processos anteriores a 2023, de modo que o corte em 2022 não exclui trabalhos relevantes.

### 4.2 Critérios de Exclusão (CE)

- **CE 1:** Trabalhos que utilizam Processamento de Linguagem Natural (NLP) clássico, mas que não possuem um componente de process mining ou LLMs ou IA generativa.
- **CE 2:** Artigos sobre automação de processos tradicionais ou mineração de processos que não façam uso de *foundation models* ou LLMs.
- **CE 3:** Formatos de publicação que não constituem artigos científicos completos, tais como resumos curtos, editoriais, relatórios técnicos, teses, dissertações e livros.
- **CE 4:** Artigos escritos em idiomas diferentes do inglês.
- **CE 6:** Detalhamento metodológico insuficiente para extração comparativa das informações.
- **CE 7:** Versões preliminares ou *preprints* de artigos que já possuam uma versão final aceita.

### 4.3 Aplicação dos critérios na prática (exemplo no Scopus)

- **CE1:** O uso de chaves explícitas como LLM e suas derivadas na *string* de busca cumpre este critério, de forma que removemos chaves como NLP clássica e suas derivadas, pois essas chaves recuperavam um grande volume de trabalhos anteriores ao surgimento dos LLMs, muitos dos quais sem relação com LLMs.
- **CE2:** Neste caso, o próprio uso de AND da *string* de busca entre chaves que denotam o uso de mineração de processos e chaves de LLM faz essa filtragem.
- **CE3:** Em plataformas como Scopus, nós adicionamos a filtragem por "Conference paper" e "Article" para apenas filtrar por artigos científicos completos, uma vez que representam artigos com revisão por pares. Dos artigos encontrados, estes concentram 77,5%, ficando de fora *conference reviews*, *book chapters*, *reviews* e *erratum*.
- **CE4:** Isso excluiu cerca de 1,5% dos resultados (11 de 751 registros) por apresentar artigos em idiomas diferentes do inglês, como chinês, alemão, coreano e russo.
- **CE5:** Este critério foi aplicado por meio de um filtro temporal, que recupera os trabalhos a partir de 2022, marco do lançamento do ChatGPT e da adoção prática dos LLMs. Cabe registrar que, dado o escopo da pesquisa, não há registros anteriores a 2023, distribuindo-se a base em 2023 (10), 2024 (43), 2025 (75) e 2026 (79).

---

## 6. Referências iniciais

### 6.1 Artigos sobre PM + LLMs

- <https://arxiv.org/abs/2307.02194>
- <https://link.springer.com/chapter/10.1007/978-3-031-82225-4_45>
- <https://link.springer.com/article/10.1007/s44311-025-00019-3>
- <https://arxiv.org/abs/2404.06035> ## n entrou na aplicacao das queries
- <https://arxiv.org/abs/2603.15351>

### 6.2 Artigos de process mining publicados no *Information Systems*

- **Survey de 2024 (sem LLMs)** — referência de formato, abordagem, etc.: <https://www.sciencedirect.com/science/article/abs/pii/S0306437923001199>
- <https://www.sciencedirect.com/science/article/pii/S0306437926000542>
- <https://www.sciencedirect.com/science/article/pii/S030643792600027X>
- <https://www.sciencedirect.com/science/article/pii/S0306437925001243>
- <https://www.sciencedirect.com/science/article/pii/S0306437926000177>
- <https://www.sciencedirect.com/science/article/pii/S0306437925001310>

---

## 7. Observações

- O survey de 2024 publicado no *Information Systems* (Seção 6.2) deve ser usado como referência principal de **formato e abordagem**.
- A seção "Open Challenges" deve ser tratada como contribuição central, não como apêndice.
- A taxonomia proposta em RQ2 precisa cobrir: tarefas de mineração de processos, artefatos utilizados, papéis exercidos pelo LLM e arquiteturas de integração.
