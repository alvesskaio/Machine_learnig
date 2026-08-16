# Tratamento e Limpeza de Dados

O que é: depois que o dado já está numa tabela (extração feita — ver [`01-extracao-de-dados.md`](01-extracao-de-dados.md)), esse é o passo de verificar e corrigir problemas antes de confiar nele pra qualquer análise ou modelo. Na prática, é a etapa que mais consome tempo num projeto real — dado do mundo real quase nunca vem limpo (diferente do Iris, que é um caso raro de dataset já perfeito, sem duplicata, sem falta, sem inconsistência).

## Duplicatas

Linhas repetidas por engano (ex.: o mesmo registro baixado/inserido duas vezes) distorcem qualquer estatística e podem enviesar o treino de um modelo — a linha duplicada "pesa" duas vezes na conta.

```python
df.duplicated().sum()      # quantas linhas duplicadas existem
df = df.drop_duplicates()  # remove as duplicatas
```

- [ ] Sei checar e remover duplicatas.

## Valores faltantes (missing values)

Células vazias na tabela (aparecem como `NaN` em pandas). Primeiro passo é sempre medir o tamanho do problema:

```python
df.isna().sum()          # quantos faltantes por coluna
df.isna().mean() * 100   # em porcentagem
```

Depois de medir, decidir a estratégia:

- **Remover a linha** — se só uma pequena parte das linhas tem falta, e a coluna é importante.
- **Remover a coluna inteira** — se a maioria dos valores dela está faltando (a coluna vira mais ruído que informação).
- **Imputar (preencher)** — substituir o vazio por um valor plausível: média ou mediana (numéricas), moda (categóricas). Mediana costuma ser mais segura que média quando a coluna tem outliers.
- **Estratégias mais avançadas** — estimar o valor faltante com base em outras colunas (ex.: KNN Imputer). Vale saber que existe; aprofundar quando for necessário.

```python
df["coluna"].fillna(df["coluna"].median(), inplace=True)
```

- [ ] Sei medir % de faltantes por coluna e escolher entre remover/imputar com justificativa.

## Inconsistência de texto/categorias

A mesma informação escrita de formas diferentes vira, pro modelo, categorias diferentes — mesmo sendo a mesma coisa pra um humano. Exemplo: `"SP"`, `"São Paulo"`, `"sao paulo"`, `" São Paulo "` (com espaço sobrando) seriam 4 categorias distintas se não tratadas.

```python
df["cidade"].unique()                                 # ver todos os valores únicos, pra detectar o problema
df["cidade"] = df["cidade"].str.strip().str.lower()   # padroniza espaços e maiúsculas/minúsculas
```

- [ ] Sei usar `.unique()` pra auditar uma coluna categórica antes de confiar nela.

## Outliers (tratamento)

A *detecção* de outliers (valores muito fora do padrão) é um conceito de estatística descritiva (ver [`03-estatistica-descritiva.md`](03-estatistica-descritiva.md), geralmente via boxplot). Aqui entra a decisão do que fazer depois de detectar:

- **Investigar** — é erro de digitação/medição, ou um caso real raro?
- **Remover** — se for claramente erro.
- **Limitar (capping / winsorizing)** — em vez de remover, "cortar" o valor num teto/piso razoável.
- **Manter** — se for um dado real e importante pro problema (ex.: fraude, doença rara — às vezes o outlier É o que você quer detectar).

- [ ] Sei justificar a decisão tomada sobre um outlier (não decido no automático).

## Conversão e parsing de tipos

Depois de extrair, é comum uma coluna vir num tipo "errado" pro que ela representa — mais comum com datas, que costumam chegar como texto puro.

```python
df["data"] = pd.to_datetime(df["data"])
df["ano"] = df["data"].dt.year   # já dá pra criar colunas novas a partir da data
df["mes"] = df["data"].dt.month
```

Criar colunas novas derivadas de uma já existente (como `ano`/`mes` a partir de `data`) já é um primeiro passo de **feature engineering** — vale saber que esse nome existe; é uma habilidade que se aprofunda bastante conforme você pratica mais.

- [ ] Sei converter uma coluna de texto pra data e extrair componentes dela (ano/mês/dia).

---

Depois de limpo, os dados ainda passam por mais uma transformação antes de ir pro modelo — ver [`06-preparacao-para-modelos.md`](06-preparacao-para-modelos.md). Os próximos arquivos (`03` a `05`) são sobre **entender** os dados já limpos, não sobre alterá-los.

Próximo passo: [`03-estatistica-descritiva.md`](03-estatistica-descritiva.md).
