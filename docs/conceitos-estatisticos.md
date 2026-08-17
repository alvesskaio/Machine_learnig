# Conceitos de estatística para análise de dados e ML

Guia de estudo pessoal — o que já foi explicado nas práticas, mais os conceitos que ainda faltam aprofundar. Organizado por nível, do mais básico ao mais avançado. Use os checkboxes pra marcar o que você já sente que domina.

Exemplos usam o dataset Iris (`Datasets/iris`) como referência, por já ser familiar.

## Nível 1 — Estatística descritiva (resumir os dados)

Ideia central: não dá pra entender uma tabela com centenas de linhas olhando uma por uma — estatística descritiva resume tudo em poucos números que contam a história geral.mas

- [ ] **Média** — soma todos os valores e divide pela quantidade.
- [ ] **Mediana** — ordena os valores e pega o do meio. Não é afetada por valores extremos (diferente da média).
  - Exemplo: salários `1000, 1100, 1200, 1300, 50000` → média = 10.920 (distorcida por 1 valor); mediana = 1200 (representa melhor o grupo).
- [ ] **Moda** — o valor que mais se repete. Mais útil em variáveis categóricas (ex.: espécie mais comum).
- [ ] **Mínimo / Máximo** — menor e maior valor da coluna.
- [ ] **Variância** — calcula o quanto cada valor se afasta da média, eleva essa diferença ao quadrado (pra positivos e negativos não se cancelarem) e tira a média disso. Fica na unidade **ao quadrado** da coluna original (ex.: cm²), por isso é pouco intuitiva sozinha — é mais um passo de cálculo intermediário.
- [ ] **Desvio padrão** — a **raiz quadrada da variância**. Volta pra unidade original (cm), o que permite comparar diretamente com os dados. É o que normalmente se usa/interpreta no dia a dia. Pequeno = valores próximos entre si; grande = valores espalhados.
  - Exemplo com números pequenos: valores `2, 4, 4, 4, 5, 5, 7, 9` (média 5) → diferenças da média ao quadrado somam 32 → variância = 32/8 = 4 → desvio padrão = √4 = 2.
  - Exemplo no Iris: `SepalLengthCm` tem média 5.84 e desvio padrão 0.83 — desvio pequeno perto da média, ou seja, as flores não variam muito nessa medida.
- [ ] **Quartis / IQR (intervalo interquartil)** — divide os dados ordenados em 4 partes iguais. Menos sensível a valores extremos do que o desvio padrão.
- [ ] **Outliers** — valores muito fora do padrão dos demais. Podem ser erro de medição ou casos raros reais que merecem investigação. Mais fácil de identificar visualmente (boxplot) do que só olhando números.
- [ ] **Dados faltantes (missing values)** — células vazias na tabela. Estratégias básicas: remover linha/coluna, ou imputar (preencher) com média/mediana/moda.

## Nível 2 — Formato da distribuição

- [ ] **Histograma** — gráfico de barras que mostra quantas vezes cada faixa de valor aparece. Primeira ferramenta pra "ver" os dados em vez de só ler números.
- [ ] **Distribuição normal (curva do sino)** — formato simétrico muito comum na natureza; vários métodos estatísticos assumem que os dados seguem esse formato (vale saber quando essa suposição é violada).
- [ ] **Assimetria (skewness)** — se a distribuição está "puxada" pra um lado. Distribuições muito assimétricas podem exigir transformação (ex.: log) antes de usar em certos modelos.
- [ ] **Curtose (kurtosis)** — o quão "afunilada" ou "achatada" é a distribuição comparada à normal; menos crítico no dia a dia, mas bom conhecer o termo.

## Nível 3 — Relação entre variáveis

- [ ] **Correlação (Pearson)** — número entre -1 e 1 que mede relação *linear* entre duas colunas numéricas. Perto de +1: sobem juntas. Perto de -1: uma sobe, outra desce. Perto de 0: sem relação aparente.
- [ ] **Correlação (Spearman)** — versão que mede relação *monotônica* (não precisa ser uma linha reta) ou funciona bem com dados ordinais.
- [ ] **Correlação ≠ causalidade** — duas colunas se moverem juntas não prova que uma causa a outra. Erro clássico de iniciante, importante internalizar cedo.
- [ ] **Categórica vs numérica** — comparar grupos com boxplot (ex.: `PetalLengthCm` por `Species` no Iris).
- [ ] **Duas variáveis categóricas** — tabela de contingência (crosstab); teste qui-quadrado pra saber se a relação é estatisticamente significativa (nível mais avançado, ver Nível 5).
- [ ] **Multicolinearidade** — quando duas ou mais features são muito correlacionadas entre si; pode confundir alguns modelos (ex.: regressão linear) sobre qual variável realmente importa.

## Nível 4 — Preparar dados para modelos

- [ ] **Padronização (z-score)** — reescala os valores pra terem média 0 e desvio padrão 1. Importante pra modelos sensíveis à escala (ex.: KNN, SVM, regressão logística).
- [ ] **Normalização (min-max)** — reescala os valores pra ficarem entre 0 e 1.
- [ ] **Encoding de variáveis categóricas** — transformar texto (ex.: "Iris-setosa") em número pro modelo entender. Formas comuns: one-hot encoding, label encoding.
- [ ] **Desbalanceamento de classes** — quando uma categoria aparece muito mais que outra (ex.: 95% dos casos são de um tipo só). Isso engana a métrica de acurácia (ver Nível 5) e pode exigir técnicas específicas (reamostragem, pesos por classe).

## Nível 5 — Avaliar modelos

### Classificação

- [ ] **Acurácia** — % de acertos no total. Engana quando as classes são desbalanceadas (um modelo "preguiçoso" que sempre chuta a classe majoritária pode ter acurácia alta sem aprender nada).
- [ ] **Precision** — de tudo que o modelo disse "é a classe X", quantos % realmente eram.
- [ ] **Recall** — de tudo que realmente era a classe X, quantos % o modelo conseguiu identificar.
- [ ] **F1-score** — combina precision e recall em um só número (útil quando os dois importam).
- [ ] **Matriz de confusão** — tabela mostrando acertos e erros por classe, ajuda a ver *onde* o modelo erra, não só quanto.
- [ ] **Curva ROC / AUC** — mede a capacidade do modelo separar classes em diferentes limiares de decisão (mais avançado, útil em classificação binária).

### Regressão

- [ ] **MAE (erro absoluto médio)** — média do quanto o modelo erra, em valor absoluto.
- [ ] **RMSE (raiz do erro quadrático médio)** — parecido com MAE, mas penaliza mais erros grandes.
- [ ] **R²** — o quanto o modelo explica a variação dos dados (0 a 1, quanto maior melhor).

### Generalização

- [ ] **Overfitting / underfitting** — modelo decorou o treino mas erra em dados novos (overfitting) vs modelo simples demais que erra em tudo (underfitting).
- [ ] **Viés vs variância (bias-variance tradeoff)** — a tensão por trás do overfitting/underfitting: modelo simples tem mais viés, modelo complexo tem mais variância.
- [ ] **Cross-validation** — testar o modelo em vários pedaços diferentes dos dados (não só um único split treino/teste) pra ter mais confiança no resultado.

## Nível 6 — Inferência estatística (mais avançado)

- [ ] **Amostra vs população** — os dados que você tem geralmente são uma amostra, não o mundo todo; cuidado com viés amostral (amostra que não representa bem a população real).
- [ ] **Intervalo de confiança** — faixa de valores onde o "número real" provavelmente está, com um nível de confiança (ex.: 95%).
- [ ] **Teste de hipótese e p-valor** — ferramenta pra responder "essa diferença que vi nos dados é real ou pode ser só acaso?".
- [ ] **t-test** — compara a média de duas amostras.
- [ ] **ANOVA** — compara a média de três ou mais grupos.
- [ ] **Qui-quadrado** — testa relação entre duas variáveis categóricas.

---

## Como estudar isso na prática

Teoria isolada gruda pouco — o plano é sempre aplicar cada conceito num dataset real, na ordem dos níveis, começando pelo Nível 1 em cada dataset novo antes de treinar qualquer modelo. Ver `docs/kaggle-cli.md` pro fluxo de baixar dataset novo, e `docs/progress.md` pra registrar quando um conceito novo foi praticado de verdade (não só lido).
