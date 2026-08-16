# Preparação de Dados para Modelos

O que é: depois que os dados já estão limpos ([`02-tratamento-de-dados.md`](02-tratamento-de-dados.md)) e você já entendeu o comportamento deles ([`03`](03-estatistica-descritiva.md)-[`05`](05-relacao-entre-variaveis.md)), falta uma última transformação antes de alimentar um modelo de machine learning — a maioria dos algoritmos não trabalha bem (ou nem funciona) com dado "cru".

## Padronização (z-score)

Reescala os valores de uma coluna pra que fiquem com média 0 e desvio padrão 1. Importante pra modelos sensíveis à escala das variáveis (ex.: KNN, SVM, regressão logística) — sem isso, uma coluna com valores na casa de milhares (ex.: salário) domina uma coluna com valores pequenos (ex.: idade), mesmo que a segunda seja igualmente importante.

```python
from sklearn.preprocessing import StandardScaler
X_scaled = StandardScaler().fit_transform(X)
```

- [ ] Sei quando um modelo exige padronização e sei aplicá-la.

## Normalização (min-max)

Reescala os valores pra ficarem entre 0 e 1. Alternativa à padronização, mais usada quando se sabe que os dados não têm outliers extremos (já que o mínimo e o máximo definem a escala toda).

```python
from sklearn.preprocessing import MinMaxScaler
X_norm = MinMaxScaler().fit_transform(X)
```

- [ ] Sei a diferença prática entre padronização e normalização.

## Encoding de variáveis categóricas

Modelos de ML trabalham com número, não com texto — então uma coluna como `Species` (`"Iris-setosa"`, `"Iris-versicolor"`...) precisa virar número antes de entrar no modelo.

- **One-hot encoding**: cria uma coluna binária (0/1) pra cada categoria. Mais seguro quando não há ordem entre as categorias.
- **Label encoding**: atribui um número inteiro pra cada categoria (0, 1, 2...). Só faz sentido quando existe uma ordem real entre as categorias (ex.: "ruim"=0, "médio"=1, "bom"=2), senão o modelo pode interpretar uma ordem que não existe.

```python
pd.get_dummies(df["categoria"])   # one-hot encoding
```

- [ ] Sei escolher entre one-hot e label encoding dependendo se a categoria tem ordem ou não.

## Desbalanceamento de classes

Quando uma categoria da variável alvo aparece muito mais que outra (ex.: 95% dos casos são de um tipo só). Isso engana a métrica de acurácia (ver [`07-avaliacao-de-modelos.md`](07-avaliacao-de-modelos.md) — um modelo "preguiçoso" que sempre chuta a classe majoritária já acerta 95% sem aprender nada) e pode exigir técnicas específicas: reamostragem (duplicar exemplos da classe minoritária, ou reduzir exemplos da majoritária) ou dar pesos diferentes por classe durante o treino.

- [ ] Sei identificar desbalanceamento de classes e por que ele distorce a acurácia.

---

Próximo passo: [`07-avaliacao-de-modelos.md`](07-avaliacao-de-modelos.md).
