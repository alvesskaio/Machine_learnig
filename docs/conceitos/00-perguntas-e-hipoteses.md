# Perguntas e Hipóteses

O que é: antes de abrir o dataset, definir 3 a 5 perguntas concretas que a análise deve responder até o fim. É o passo que vem *antes* da extração — sem ele, a EDA vira "ficar olhando os dados" sem rumo, gráfico atrás de gráfico sem saber por que aquele gráfico existe.

## Por que esse passo existe

Cada célula do notebook devia existir pra responder (ou descartar) uma pergunta. Sem uma pergunta guiando, é fácil:

- Gerar gráfico atrás de gráfico sem saber o que procurar neles.
- Nunca saber quando "já analisou o suficiente" — sempre dá pra plotar mais uma coluna.
- Confundir "explorar tudo" com "entender o problema".

Com pergunta definida, cada seção do roteiro (`01` a `08`) ganha um propósito: tratamento de dados existe pra não corromper a resposta; estatística descritiva e distribuição existem pra entender as variáveis que aparecem na pergunta; relação entre variáveis é onde a maioria das perguntas realmente se responde.

## Como formular uma boa pergunta

- **Específica, não genérica.** "O que influencia a sobrevivência?" é vago demais pra guiar uma análise. "Sexo e classe social influenciam mais a sobrevivência do que idade?" já dá uma direção clara — dá pra saber que gráfico/estatística vai responder ela.
- **Ligada ao target (quando existe um).** Se o dataset tem uma coluna que você quer prever ou explicar (ex.: `Survived`), a maioria das perguntas boas relaciona outra coluna a ela.
- **Respondível com o que existe no dataset.** "Passageiros ricos tinham seguro de vida?" não dá pra responder se não existe essa coluna — é pergunta de negócio interessante, mas fora do escopo desses dados.
- **Vale ter pelo menos uma pergunta "contra-intuitiva" ou que testa uma crença popular** (ex.: "'mulheres e crianças primeiro' realmente se confirma nos números?") — geralmente é a mais interessante de responder.

## Onde registrar

Uma célula markdown no topo do notebook, antes da seção de extração, com a lista de perguntas. Ao longo da análise, cada seção que ajuda a responder uma pergunta específica referencia ela (ex.: "essa correlação ajuda a responder a pergunta 2").

- [ ] Escrevo de 3 a 5 perguntas específicas antes de abrir o dataset pela primeira vez.
- [ ] Cada pergunta é respondível com as colunas que o dataset realmente tem.
- [ ] No fim da análise, volto nas perguntas e escrevo a resposta de cada uma (não deixo em aberto).

---

Próximo passo: [`01-extracao-de-dados.md`](01-extracao-de-dados.md).
