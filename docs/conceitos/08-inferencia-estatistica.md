# Inferência Estatística

O que é: até aqui, os conceitos descrevem os dados que você tem em mãos. Inferência estatística é sobre usar esses dados pra tirar conclusões sobre algo maior que você não observou diretamente — e fazer isso com rigor, em vez de "achismo". É o nível mais avançado do roteiro, não é sempre necessário, mas bom ter no radar.

## Amostra vs população

Os dados que você tem geralmente são uma **amostra** (um pedaço) de uma **população** maior (o total que existe no mundo real). Ex.: o Iris tem 150 flores medidas, mas existem muito mais flores de cada espécie no mundo — as 150 são uma amostra. Cuidado com **viés amostral**: se a amostra não representa bem a população (ex.: só flores de um único jardim), as conclusões não generalizam.

- [ ] Sei identificar se uma amostra pode estar enviesada antes de generalizar uma conclusão.

## Intervalo de confiança

Em vez de dar um número único como resposta (ex.: "a média é 5.84"), um intervalo de confiança dá uma faixa de valores onde o "número real" (da população) provavelmente está, junto com um nível de confiança (ex.: "temos 95% de confiança que a média real está entre 5.7 e 6.0"). Reconhece que a amostra tem incerteza embutida.

- [ ] Sei explicar o que significa "95% de confiança" em termos simples.

## Teste de hipótese e p-valor

Ferramenta pra responder: "essa diferença que eu vi nos dados é real, ou pode ser só coincidência/acaso da amostra que peguei?". O **p-valor** é o número que sai desse teste — quanto menor, mais evidência de que a diferença observada não é só acaso (convenção comum: p-valor abaixo de 0.05 é considerado "estatisticamente significativo", mas isso é uma convenção, não uma lei universal).

- [ ] Sei explicar o que um p-valor baixo sugere, sem cair no erro comum de achar que ele "prova" algo com certeza absoluta.

## t-test

Teste de hipótese específico pra comparar a média de **duas** amostras (ex.: será que a altura média de duas espécies de planta é realmente diferente, ou pode ser coincidência da amostra?).

## ANOVA

Como o t-test, mas pra comparar a média de **três ou mais** grupos de uma vez (ex.: comparar `PetalLengthCm` entre as 3 espécies do Iris).

## Qui-quadrado

Testa se existe relação estatisticamente significativa entre **duas variáveis categóricas** (complementa a tabela de contingência vista em [`05-relacao-entre-variaveis.md`](05-relacao-entre-variaveis.md)).

- [ ] Sei em que situação escolher t-test vs ANOVA vs qui-quadrado.

---

Isso fecha o roteiro base (`01` a `08`). Ver `docs/progress.md` pra registrar quando cada conceito foi praticado de verdade num dataset (não só lido), e `docs/kaggle-cli.md` pro fluxo de baixar um dataset novo pra praticar.
