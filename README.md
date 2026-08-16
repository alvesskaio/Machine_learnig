# Machine Learning — Prática com Datasets do Kaggle

Repositório pessoal de estudo: praticar machine learning ponta a ponta (EDA → tratamento de dados → modelo → avaliação) usando datasets reais do Kaggle, um projeto por dataset.

## Como rodar

Ambiente gerenciado com [`uv`](https://docs.astral.sh/uv/).

```bash
uv sync                     # instala as dependências (cria .venv automaticamente)
uv run jupyter lab          # abre o Jupyter, ou use a extensão Jupyter no VS Code
uv run streamlit run app.py # abre o portal com a interface de cada projeto (localhost:8501)
```

## Estrutura

```
Datasets/<slug-kaggle>/
├── dataset-metadata.json   # contexto do dataset (versionado)
├── raw/                    # dados originais baixados do Kaggle (fora do git)
└── processed/              # versões tratadas durante a prática (fora do git)

projects/<slug-kaggle>/
├── notebook.ipynb          # EDA + modelo daquele dataset
├── page.py                 # interface Streamlit daquele projeto
└── meta.py                 # TITLE/ICON usados no menu (ex.: TITLE = "Iris", ICON = "🌸")

app.py                      # portal: descobre projects/*/page.py sozinho, sem precisar editar

docs/
├── decisions.md         # decisões tomadas e o porquê
├── progress.md          # log cronológico do que foi feito
├── kaggle-cli.md         # referência de comandos da CLI do Kaggle
└── conceitos/            # roteiro de estudo, um arquivo por passo de um projeto de ML
    ├── 01-extracao-de-dados.md
    ├── 02-tratamento-de-dados.md
    ├── 03-estatistica-descritiva.md
    ├── 04-distribuicao.md
    ├── 05-relacao-entre-variaveis.md
    ├── 06-preparacao-para-modelos.md
    ├── 07-avaliacao-de-modelos.md
    └── 08-inferencia-estatistica.md
```

## Baixar um dataset novo

```bash
uv run kaggle datasets download -d <owner>/<slug> -p Datasets/<slug>/raw --unzip
uv run kaggle datasets metadata <owner>/<slug> -p Datasets/<slug>
```

Ver `docs/kaggle-cli.md` para mais comandos e `docs/decisions.md` para o raciocínio por trás desse padrão.
