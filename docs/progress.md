# Progresso

Log do que foi feito, projeto a projeto.

## 2026-08-16

- Pasta `docs/` criada para registrar decisões e progresso.
- Ambiente de desenvolvimento definido (ver `decisions.md`).
- Datasets iniciais já presentes em `Datasets/iris` e `Datasets/teste`.
- Projeto `uv` inicializado (`pyproject.toml`, `.venv`) com pandas, numpy, scikit-learn, matplotlib, seaborn, jupyter e ipykernel.
- `.gitignore` ajustado para não versionar `.venv/` e `Datasets/` (dados baixados do Kaggle ficam só localmente).
- Estrutura `projects/<dataset>/` criada; primeiro notebook (`projects/iris/notebook.ipynb`) rodando EDA + baseline (LogisticRegression) sobre o Iris — executado com sucesso.
- Repositório git inicializado (via `uv init`).

## 2026-08-16 (continuação) — Kaggle CLI

- Pacote `kaggle` adicionado ao projeto (`uv add kaggle`).
- Token de API salvo em `C:\Users\kaioa\.kaggle\access_token` (fora do repo, fora do git).
- Autenticação testada com `uv run kaggle datasets list -s titanic` — funcionando.
- Criado `docs/kaggle-cli.md` com referência de comandos (datasets, competitions, kernels, models) e o que a API traz/não traz de documentação dos dados.

## 2026-08-16 (continuação 2) — Padrão de pastas de dataset

- Usuário apagou `Datasets/iris` e `Datasets/teste` pra recomeçar com um padrão definido.
- Definido padrão `Datasets/<slug-kaggle>/{dataset-metadata.json, raw/, processed/}` (ver `decisions.md`) — `raw/` e `processed/` fora do git, `dataset-metadata.json` versionado como contexto.
- `.gitignore` atualizado para o novo padrão (`Datasets/*/raw/`, `Datasets/*/processed/`).
- Iris rebaixado no novo padrão (`Datasets/iris/raw/`, `Datasets/iris/dataset-metadata.json`); `projects/iris/notebook.ipynb` atualizado para o novo caminho e reexecutado com sucesso.
- `docs/kaggle-cli.md` atualizado com os dois comandos padrão de download.

## 2026-08-16 (continuação 3) — Roteiro de estudo de estatística

- Criado `docs/conceitos-estatisticos.md`: guia de estudo com conceitos de estatística descritiva, distribuição, relação entre variáveis, preparação de dados, avaliação de modelos e inferência — com checkboxes pra marcar progresso e exemplos usando o dataset Iris.
- `docs/kaggle-cli.md` também ganhou nota sobre datasets do Kaggle geralmente não terem dicionário de dados formal (checar `datasets files` antes de assumir que não existe).

## 2026-08-16 (continuação 4) — Prática de EDA no notebook do Iris

- Adicionadas células no `projects/iris/notebook.ipynb` (Nível 1-3 de `docs/conceitos-estatisticos.md`): histograma por variável, assimetria (skew), boxplot de outliers, matriz de correlação (heatmap), boxplot por espécie (categórica vs numérica).
- Notebook reexecutado do início ao fim com sucesso (4 gráficos gerados sem erro).
