# Decisões

Registro de decisões tomadas no projeto, com data e motivo.

## 2026-08-16 — Ambiente de desenvolvimento

- **Decisão:** usar VS Code + extensão Jupyter + `uv` para gerenciar venv e dependências.
- **Motivo:** `uv` e VS Code já estavam instalados; `uv` é rápido para criar ambientes isolados por projeto, e o workflow local (com git) treina melhor do que notebooks só na nuvem (Kaggle/Colab).

## 2026-08-16 — Estrutura de pastas

- **Decisão:** um `pyproject.toml`/`.venv` único na raiz (compartilhado por todos os projetos), com `Datasets/<nome>` para os dados brutos e `projects/<nome>` para o notebook/análise de cada dataset.
- **Motivo:** manter um venv só evita reinstalar as mesmas libs (pandas, sklearn etc.) a cada dataset novo, já que a prática é sempre parecida. Se algum projeto precisar de lib muito específica, dá pra adicionar sem afetar os outros — só não isola totalmente cada projeto (trade-off aceitável para prática).

## 2026-08-16 — Datasets fora do git

- **Decisão:** `Datasets/` entra no `.gitignore` (exceto a estrutura de pastas via `.gitkeep`); só o código (notebooks, scripts) é versionado.
- **Motivo:** datasets do Kaggle podem ser grandes e não fazem sentido versionar no git; o repositório fica sobre o código/análise, e os dados podem ser rebaixados quando necessário.
- **Atualizado em 2026-08-16 (mesmo dia):** ver decisão seguinte — o padrão de pastas dentro de `Datasets/<nome>` foi detalhado, mudando o que exatamente fica fora do git.

## 2026-08-16 — Padrão de pastas por dataset (raw / processed / metadata)

- **Decisão:** cada dataset segue a estrutura:
  ```
  Datasets/<slug-exato-do-kaggle>/
  ├── dataset-metadata.json   ← versionado no git (contexto/documentação)
  ├── raw/                    ← fora do git (dados originais, nunca editados manualmente)
  └── processed/              ← fora do git (versões tratadas/limpas salvas durante a prática)
  ```
  O nome da pasta usa o slug exato do Kaggle (ex.: `titanic-dataset`, não um apelido). Comandos padrão pra popular:
  ```bash
  uv run kaggle datasets download -d <owner>/<slug> -p Datasets/<slug>/raw --unzip
  uv run kaggle datasets metadata <owner>/<slug> -p Datasets/<slug>
  ```
- **Motivo:** o usuário quer praticar tratamento/limpeza de dados como parte do aprendizado, então precisa de um lugar separado pra salvar versões processadas sem sobrescrever o dado original (`raw/` intocado vs `processed/` editável). O `dataset-metadata.json` fica versionado porque é pequeno e é justamente o contexto (descrição, licença) que ajuda a entender o dataset — vale manter no histórico do projeto em vez de precisar rebaixar toda vez. Nome = slug exato do Kaggle evita ambiguidade sobre qual dataset é (vs. um apelido curto que poderia colidir ou perder a rastreabilidade com a fonte original).

## 2026-08-16 — Roteiro de conceitos: um arquivo por passo do pipeline (`docs/conceitos/`)

- **Decisão:** substituir o arquivo único `docs/conceitos-estatisticos.md` por uma pasta `docs/conceitos/` com 8 arquivos numerados, cada um cobrindo um passo de um projeto de ML, na ordem em que aparecem na prática:
  ```
  docs/conceitos/
  ├── 01-extracao-de-dados.md
  ├── 02-tratamento-de-dados.md
  ├── 03-estatistica-descritiva.md
  ├── 04-distribuicao.md
  ├── 05-relacao-entre-variaveis.md
  ├── 06-preparacao-para-modelos.md
  ├── 07-avaliacao-de-modelos.md
  └── 08-inferencia-estatistica.md
  ```
- **Motivo:** o arquivo único cresceria indefinidamente e misturava níveis de abstração — no rascunho inicial, extração/tratamento de dados (que não são conceitos de estatística) chegaram a ficar dentro de uma seção nomeada "estatística". Cogitamos separar por **área de conhecimento** (`dados/`, `estatistica/`, `machine-learning/`), mas o usuário preferiu organizar por **ordem de execução de um projeto real** — abrir a pasta já mostra o caminho a seguir (extrair → tratar → entender → preparar → avaliar → inferir), o que serve melhor ao objetivo de ter um roteiro de apoio pra seguir durante a prática, não só uma referência por assunto.
