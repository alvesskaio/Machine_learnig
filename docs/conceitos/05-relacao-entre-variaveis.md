# Relação entre Variáveis

O que é: depois de entender cada coluna isoladamente ([`03`](03-estatistica-descritiva.md) e [`04`](04-distribuicao.md)), o próximo passo é entender como as colunas se relacionam entre si — isso ajuda a escolher quais features usar num modelo e entender o "porquê" por trás dos dados.

## Correlação (Pearson)

Número entre -1 e 1 que mede a relação **linear** entre duas colunas numéricas.
- Perto de **+1**: quando uma sobe, a outra também sobe.
- Perto de **-1**: quando uma sobe, a outra desce.
- Perto de **0**: sem relação linear aparente.

```python
df.corr(numeric_only=True)                             # matriz de correlação
sns.heatmap(df.corr(numeric_only=True), annot=True)     # visualizar
```

- [ ] Sei gerar e ler uma matriz de correlação.

## Correlação (Spearman)

Versão que mede relação **monotônica** (não precisa ser uma linha reta, só que uma tende a subir/descer junto com a outra) — funciona melhor que Pearson quando a relação não é linear, ou quando os dados são ordinais (ex.: "ruim/médio/bom").

- [ ] Sei quando escolher Spearman em vez de Pearson.

## Correlação ≠ causalidade

Duas colunas se moverem juntas **não prova** que uma causa a outra — pode ser coincidência, ou as duas serem causadas por um terceiro fator em comum. Esse é um dos erros de raciocínio mais comuns de quem está começando em análise de dados; vale internalizar cedo, é mais uma questão de disciplina de pensamento do que de cálculo.

- [ ] Consigo dar um exemplo próprio de correlação sem causalidade.

## Categórica vs numérica

Pra comparar como uma medida numérica varia entre categorias diferentes, o gráfico mais direto é o boxplot por grupo (ex.: `PetalLengthCm` por `Species` no Iris) — mostra visualmente se os grupos se separam bem ou se misturam.

```python
sns.boxplot(data=df, x="categoria", y="numero")
```

- [ ] Sei comparar uma variável numérica entre grupos categóricos com boxplot.

## Duas variáveis categóricas

Pra ver a relação entre duas colunas categóricas, usa-se uma tabela de contingência (crosstab) — conta quantas vezes cada combinação aparece.

```python
pd.crosstab(df["coluna_a"], df["coluna_b"])
```

Pra saber se essa relação é estatisticamente significativa (não só "parece" relacionado), existe o teste qui-quadrado — conceito mais avançado, ver [`08-inferencia-estatistica.md`](08-inferencia-estatistica.md).

- [ ] Sei montar uma tabela de contingência entre duas colunas categóricas.

## Multicolinearidade

Acontece quando duas ou mais features (colunas usadas como entrada de um modelo) são muito correlacionadas entre si. Isso pode confundir alguns modelos (principalmente regressão linear) sobre qual variável realmente está explicando o resultado — os efeitos das duas "se misturam". Detectável olhando a matriz de correlação entre as próprias features (não só contra a variável alvo).

- [ ] Sei identificar multicolinearidade numa matriz de correlação.

---

Próximo passo: [`06-preparacao-para-modelos.md`](06-preparacao-para-modelos.md).
