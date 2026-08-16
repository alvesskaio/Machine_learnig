# Estatística Descritiva

O que é: depois que os dados estão extraídos ([`01`](01-extracao-de-dados.md)) e limpos ([`02`](02-tratamento-de-dados.md)), o primeiro jeito de "entender" um dataset é resumir centenas (ou milhares) de linhas em poucos números que contam a história geral. Não dá pra entender uma tabela grande olhando linha por linha.

Exemplos abaixo usam o dataset Iris (`Datasets/iris`) como referência.

## Medidas de centro — "qual é o valor típico?"

### Média

Soma todos os valores e divide pela quantidade. A conta mais conhecida.

### Mediana

Ordena todos os valores do menor pro maior e pega o do meio. **Não é afetada por valores extremos**, diferente da média.

Exemplo: salários `1000, 1100, 1200, 1300, 50000` → média = 10.920 (distorcida por 1 valor fora da curva); mediana = 1200 (representa muito melhor o grupo).

### Moda

O valor que mais se repete. Mais útil em variáveis categóricas (ex.: qual espécie aparece mais no Iris).

- [ ] Sei calcular média, mediana e moda e explicar quando usar mediana em vez de média.

## Medidas de dispersão — "os valores são parecidos ou espalhados?"

Saber só o valor típico não basta: duas turmas podem ter a mesma média de nota (7.0), mas numa todo mundo tirou entre 6.5 e 7.5, e na outra teve gente com nota 2 e gente com nota 10.

### Mínimo / Máximo

O menor e o maior valor da coluna.

### Variância

Calcula o quanto cada valor se afasta da média, eleva essa diferença **ao quadrado** (pra que diferenças positivas e negativas não se cancelem ao somar) e tira a média disso. O resultado fica na unidade **ao quadrado** da coluna original (ex.: cm²) — por isso, sozinha, é pouco intuitiva; é mais um passo de cálculo intermediário.

### Desvio padrão

A **raiz quadrada da variância**. Isso devolve o resultado pra unidade original (cm), permitindo comparar diretamente com os dados. É o que normalmente se usa/interpreta no dia a dia. Desvio pequeno = valores próximos entre si; desvio grande = valores espalhados.

**Exemplo com números pequenos:** valores `2, 4, 4, 4, 5, 5, 7, 9` (média 5):
- Diferenças da média: `-3, -1, -1, -1, 0, 0, 2, 4`
- Ao quadrado: `9, 1, 1, 1, 0, 0, 4, 16` → soma = 32
- Variância = 32 / 8 = **4**
- Desvio padrão = √4 = **2**

**Exemplo no Iris:** `SepalLengthCm` tem média 5.84 e desvio padrão 0.83 — desvio pequeno perto da média, ou seja, as flores não variam muito nessa medida.

- [ ] Sei explicar por que a variância é elevada ao quadrado e por que o desvio padrão existe (voltar pra unidade original).

### Quartis e IQR (intervalo interquartil)

Divide os dados ordenados em 4 partes iguais. O quartil 25% (Q1), por exemplo, é o valor abaixo do qual estão 25% dos dados. O IQR é a distância entre o quartil 75% (Q3) e o 25% (Q1) — mede o "miolo" dos dados, sendo menos sensível a valores extremos do que o desvio padrão.

```python
df.describe()   # já traz média, mínimo, máximo e quartis de cada coluna numérica
```

- [ ] Sei ler os quartis que aparecem no `df.describe()`.

## Outliers (detecção)

Valores muito fora do padrão dos demais. Podem ser erro de medição ou casos raros reais que merecem investigação. Mais fácil de identificar visualmente (boxplot, ver [`04-distribuicao.md`](04-distribuicao.md)) do que só olhando os números — o olho humano percebe "esse ponto está longe dos outros" muito mais rápido que ler uma tabela.

A regra mais comum pra marcar um outlier automaticamente: qualquer valor abaixo de `Q1 - 1.5 × IQR` ou acima de `Q3 + 1.5 × IQR`.

O que fazer depois de detectar é decisão de tratamento de dados — ver [`02-tratamento-de-dados.md`](02-tratamento-de-dados.md).

- [ ] Sei detectar outliers com a regra do IQR (não só "olhando o gráfico").

---

Próximo passo: [`04-distribuicao.md`](04-distribuicao.md).
