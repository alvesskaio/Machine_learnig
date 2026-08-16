# Comandos de análise — referência (pandas / numpy / sklearn)

Cheat sheet dos comandos mais usados num notebook pra fazer EDA (análise exploratória) e preparar dados pra modelo. Aqui é só sintaxe rápida de consulta — pra entender o **porquê** de cada um (quando usar, o que significa o resultado), ver os arquivos em [`docs/conceitos/`](conceitos/README.md), linkados em cada seção.

## Setup padrão no topo do notebook

```python
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
```

## 1. Extração — [`01-extracao-de-dados.md`](conceitos/01-extracao-de-dados.md)

| Comando | O que faz |
|---|---|
| `pd.read_csv("arquivo.csv")` | lê CSV |
| `pd.read_csv("arquivo.csv", encoding="latin-1")` | idem, se UTF-8 corromper acentos |
| `pd.read_json("arquivo.json")` | lê JSON |
| `pd.read_excel("arquivo.xlsx")` | lê Excel (exige `openpyxl`) |
| `pd.read_parquet("arquivo.parquet")` | lê Parquet |
| `pd.read_sql("SELECT * FROM tabela", con)` | lê de um banco (com `sqlite3.connect(...)`) |
| `df.shape` | (linhas, colunas) |
| `df.dtypes` | tipo de cada coluna |
| `df.head()` / `df.tail()` | primeiras / últimas linhas |

## 2. Tratamento e limpeza — [`02-tratamento-de-dados.md`](conceitos/02-tratamento-de-dados.md)

| Comando | O que faz |
|---|---|
| `df.duplicated().sum()` | conta linhas duplicadas |
| `df.drop_duplicates()` | remove duplicatas |
| `df.isna().sum()` | faltantes por coluna |
| `df.isna().mean() * 100` | % de faltantes por coluna |
| `df["col"].fillna(df["col"].median(), inplace=True)` | imputa pela mediana |
| `df.dropna(subset=["col"])` | remove linhas com falta numa coluna |
| `df.drop(columns=["col"])` | remove coluna inteira |
| `df["col"].unique()` | valores únicos (auditar categorias) |
| `df["col"].str.strip().str.lower()` | padroniza espaços/maiúsculas |
| `pd.to_datetime(df["col"])` | converte texto pra data |
| `df["col"].dt.year` / `.dt.month` | extrai ano/mês de uma data |

## 3. Estatística descritiva — [`03-estatistica-descritiva.md`](conceitos/03-estatistica-descritiva.md)

| Comando | O que faz |
|---|---|
| `df.describe()` | média, min, max, quartis (colunas numéricas) |
| `df["col"].mean()` | média |
| `df["col"].median()` | mediana |
| `df["col"].mode()` | moda |
| `df["col"].std()` | desvio padrão |
| `df["col"].var()` | variância |
| `df["col"].min()` / `.max()` | mínimo / máximo |
| `df["col"].quantile(0.25)` | quartil (Q1, Q2=mediana, Q3...) |

## 4. Distribuição — [`04-distribuicao.md`](conceitos/04-distribuicao.md)

| Comando | O que faz |
|---|---|
| `df["col"].hist(bins=15)` | histograma |
| `df["col"].skew()` | assimetria (skewness) |
| `df["col"].kurt()` | curtose |
| `df.boxplot(column="col")` | boxplot (visualizar outliers) |
| `sns.histplot(df["col"], kde=True)` | histograma + curva de densidade |

## 5. Relação entre variáveis — [`05-relacao-entre-variaveis.md`](conceitos/05-relacao-entre-variaveis.md)

| Comando | O que faz |
|---|---|
| `df.corr(numeric_only=True)` | matriz de correlação (Pearson) |
| `df.corr(method="spearman", numeric_only=True)` | correlação de Spearman |
| `sns.heatmap(df.corr(numeric_only=True), annot=True)` | visualizar matriz de correlação |
| `sns.boxplot(data=df, x="categoria", y="numero")` | numérica por categoria |
| `sns.scatterplot(data=df, x="col_a", y="col_b", hue="categoria")` | dispersão entre duas numéricas |
| `pd.crosstab(df["col_a"], df["col_b"])` | tabela de contingência (2 categóricas) |

## 6. Preparação para modelos — [`06-preparacao-para-modelos.md`](conceitos/06-preparacao-para-modelos.md)

| Comando | O que faz |
|---|---|
| `from sklearn.preprocessing import StandardScaler` | padronização (z-score) |
| `StandardScaler().fit_transform(X)` | aplica padronização |
| `from sklearn.preprocessing import MinMaxScaler` | normalização (0 a 1) |
| `MinMaxScaler().fit_transform(X)` | aplica normalização |
| `pd.get_dummies(df["categoria"])` | one-hot encoding |
| `df["categoria"].map({"baixo": 0, "alto": 1})` | label encoding manual (quando há ordem) |
| `df["col"].value_counts()` | contagem por categoria (checar desbalanceamento) |
| `from sklearn.model_selection import train_test_split` | separa treino/teste |
| `train_test_split(X, y, test_size=0.2, random_state=42)` | aplica o split |

## 7. Avaliação de modelos — [`07-avaliacao-de-modelos.md`](conceitos/07-avaliacao-de-modelos.md)

| Comando | O que faz |
|---|---|
| `from sklearn.metrics import classification_report` | precision/recall/f1 por classe |
| `classification_report(y_test, y_pred)` | imprime o relatório |
| `from sklearn.metrics import confusion_matrix` | matriz de confusão |
| `confusion_matrix(y_test, y_pred)` | gera a matriz |
| `from sklearn.metrics import mean_absolute_error, mean_squared_error, r2_score` | métricas de regressão |
| `mean_absolute_error(y_test, y_pred)` | MAE |
| `mean_squared_error(y_test, y_pred) ** 0.5` | RMSE |
| `r2_score(y_test, y_pred)` | R² |
| `from sklearn.model_selection import cross_val_score` | cross-validation |
| `cross_val_score(modelo, X, y, cv=5)` | roda 5 splits e retorna os scores |

## 8. Inferência estatística — [`08-inferencia-estatistica.md`](conceitos/08-inferencia-estatistica.md)

| Comando | O que faz |
|---|---|
| `from scipy import stats` | módulo de testes estatísticos |
| `stats.ttest_ind(grupo_a, grupo_b)` | t-test (2 grupos) → retorna estatística e p-valor |
| `stats.f_oneway(grupo_a, grupo_b, grupo_c)` | ANOVA (3+ grupos) |
| `stats.chi2_contingency(pd.crosstab(df["a"], df["b"]))` | qui-quadrado (2 categóricas) |

---

Ver também [`docs/conceitos/README.md`](conceitos/README.md) (ordem de estudo) e [`docs/kaggle-cli.md`](kaggle-cli.md) (baixar um dataset novo).
