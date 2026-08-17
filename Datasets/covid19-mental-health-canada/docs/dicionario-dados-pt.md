# Dicionário de Dados (PT) — ICC-MH 2020

Tradução/resumo em português do codebook oficial (`codebooks/ICCMH2020_PUMF_Cdbk.pdf`), pra consulta rápida sem precisar abrir o PDF em inglês toda hora. **Em caso de dúvida ou divergência, o PDF original é a fonte de verdade** — isso aqui é um guia de apoio, não substitui o codebook.

Total de respondentes: **45.989**. Coluna "Faltante" mostra o código usado pra "não respondeu" (`—` quando a coluna não tem faltante documentado — todas as frequências somam o total).

## Identificadores

| Coluna | Descrição | Faltante |
|---|---|---|
| `PUMFID` | Identificador do arquivo de microdados (não é PII, é só um índice de linha) | — |
| `VERDATE` | Data de criação do arquivo (constante: `10/06/2020` em todas as linhas — não carrega informação, pode ser ignorada na análise) | — |

## Saúde mental (MH)

### `MH_05` — Saúde mental percebida
**Pergunta:** "Em geral, como você descreveria sua saúde mental?"
| Código | Categoria |
|---|---|
| 1 | Excelente |
| 2 | Muito boa |
| 3 | Boa |
| 4 | Regular |
| 5 | Ruim |
| 9 | Não informado (faltante) |

Versão recodificada como escala 0-4 (maior = melhor saúde mental percebida): **`MHDVMHI`** (0=Ruim ... 4=Excelente, `9`=não informado).

### `MH_10` — Saúde mental comparada a antes do distanciamento físico
**Pergunta:** "Comparado a antes do início do distanciamento físico, como está sua saúde mental agora?"
| Código | Categoria |
|---|---|
| 1 | Muito melhor agora |
| 2 | Um pouco melhor agora |
| 3 | Igual |
| 4 | Um pouco pior agora |
| 5 | Muito pior agora |
| 9 | Não informado (faltante) |

### `MH_15A` a `MH_15G` — Itens da escala de ansiedade (GAD-7)
**Pergunta-base:** "Nas últimas 2 semanas, com que frequência você foi incomodado(a) pelos seguintes problemas?"

| Coluna | Item (em português) |
|---|---|
| `MH_15A` | Sentir-se nervoso(a), ansioso(a) ou no limite |
| `MH_15B` | Não conseguir parar ou controlar a preocupação |
| `MH_15C` | Se preocupar demais com coisas diferentes |
| `MH_15D` | Dificuldade para relaxar |
| `MH_15E` | Ficar tão inquieto(a) que é difícil ficar parado(a) |
| `MH_15F` | Ficar facilmente irritado(a) ou aborrecido(a) |
| `MH_15G` | Sentir medo, como se algo terrível fosse acontecer |

Escala de resposta (igual para os 7 itens):
| Código | Categoria |
|---|---|
| 1 | Nunca |
| 2 | Vários dias |
| 3 | Mais da metade dos dias |
| 4 | Quase todos os dias |
| 9 | Não informado (faltante) |

Esses 7 itens juntos formam o escore **GAD-7** (Generalized Anxiety Disorder), somados nas variáveis derivadas abaixo — normalmente não é preciso usar `MH_15A`-`G` direto, e sim os derivados:

- **`ANXDVGAD`** — Escore de severidade de ansiedade (soma dos 7 itens, escala `00`-`21`; quanto maior, mais severa a ansiedade). Faltante: `99`.
- **`ANXDVGAC`** — Ponto de corte clínico do GAD-7 (score ≥ 10 = "bateu o corte"). `1`=Bateu o corte, `2`=Não bateu o corte, `9`=não informado.
- **`ANXDVSEV`** — Severidade categorizada a partir do `ANXDVGAD`: `0`=Sem sintomas, `1`=Sintomas mínimos, `2`=Sintomas leves, `3`=Sintomas moderados, `4`=Sintomas severos, `9`=não informado.

### `MH_20` — Estresse percebido na vida
**Pergunta:** "Pensando na quantidade de estresse na sua vida, como você descreveria a maioria dos seus dias?"
| Código | Categoria |
|---|---|
| 1 | Nada estressante |
| 2 | Pouco estressante |
| 3 | Um pouco estressante |
| 4 | Bastante estressante |
| 5 | Extremamente estressante |
| 9 | Não informado (faltante) |

## Comportamentos e impactos na saúde (BH)

### `BH_60A` a `BH_60C` — Frequência de atividades na última semana
**Pergunta-base:** "Na última semana, com que frequência você fez cada uma das seguintes atividades?"

| Coluna | Atividade |
|---|---|
| `BH_60A` | Foi ao mercado ou farmácia |
| `BH_60B` | Usou serviço de entrega de mercado/farmácia |
| `BH_60C` | Usou serviço de entrega de comida pronta |

Escala:
| Código | Categoria |
|---|---|
| 1 | Diariamente ou mais |
| 2 | 4 ou 5 vezes |
| 3 | 1 a 3 vezes |
| 4 | Nunca |
| 9 | Não informado (faltante) |

### `BH_55A` a `BH_55K` e `PBH_55L` — Preocupação com impactos da COVID-19
**Pergunta-base:** "O quão preocupado(a) você está com cada um dos seguintes impactos da COVID-19?"

| Coluna | Impacto |
|---|---|
| `BH_55A` | Minha própria saúde |
| `BH_55B` | Saúde de um membro da casa |
| `BH_55C` | Saúde de pessoas vulneráveis |
| `BH_55D` | Saúde da população canadense |
| `BH_55E` | Saúde da população mundial |
| `BH_55F` | Sobrecarga do sistema de saúde |
| `BH_55G` | Desordem civil |
| `BH_55H` | Manter laços sociais |
| `BH_55I` | Capacidade de cooperação/apoio mútuo durante a crise |
| `BH_55J` | Capacidade de cooperação/apoio mútuo depois da crise |
| `BH_55K` | Estresse familiar por causa do confinamento |
| `PBH_55L` | Violência doméstica |

Escala:
| Código | Categoria |
|---|---|
| 1 | Nada preocupado(a) |
| 2 | Um pouco preocupado(a) |
| 3 | Muito preocupado(a) |
| 4 | Extremamente preocupado(a) |
| 9 | Não informado (faltante) |

## Demografia

### `DEM_10` — Gênero
**Pergunta:** "Qual é o seu gênero?"
| Código | Categoria |
|---|---|
| 1 | Masculino |
| 2 | Feminino |

Sem faltante — nota do codebook: valores imputados a partir do sexo declarado; quem respondeu "Outro" foi realocado aleatoriamente para Masculino/Feminino só para fins de ponderação estatística (limitação do desenho da pesquisa, não uma escolha nossa).

### `AGEGR_10` — Faixa etária (intervalos de 10 anos)
| Código | Faixa |
|---|---|
| 01 | 15 a 24 anos |
| 02 | 25 a 34 anos |
| 03 | 35 a 44 anos |
| 04 | 45 a 54 anos |
| 05 | 55 a 64 anos |
| 06 | 65 anos ou mais |

### `PAGEGR` — Faixa etária (mais granular)
| Código | Faixa | Código | Faixa |
|---|---|---|---|
| 01 | 15-24 | 06 | 45-49 |
| 02 | 25-29 | 07 | 50-54 |
| 03 | 30-34 | 08 | 55-59 |
| 04 | 35-39 | 09 | 60-64 |
| 05 | 40-44 | 10 | 65+ |

### `PPROV` — Província de residência
| Código | Província |
|---|---|
| 10 | Newfoundland and Labrador |
| 11 | Prince Edward Island |
| 12 | Nova Scotia |
| 13 | New Brunswick |
| 24 | Quebec |
| 35 | Ontario |
| 46 | Manitoba |
| 47 | Saskatchewan |
| 48 | Alberta |
| 59 | British Columbia |
| 63 | Territórios (Yukon, NWT, Nunavut, agrupados) |

### `PRURURB` — Indicador rural/urbano
`1`=Rural, `2`=Urbano, `9`=Não informado.

### `PCSIZMIZ` — Tamanho da comunidade / zona de influência metropolitana
| Código | Categoria |
|---|---|
| 01 | 1.500.000 + habitantes |
| 02 | 500.000 - 1.499.999 |
| 03 | 100.000 - 499.999 |
| 04 | 10.000 - 99.999 |
| 05 | Fora de área metropolitana (não-CMA/CA) |
| 09 | Não informado (faltante) |

### `PIIDFLAG` — Identidade indígena
`1`=Identidade indígena, `2`=Identidade não-indígena, `9`=Não informado.

### `PIMMST` — Status de imigração
`1`=Não-imigrante, `2`=Imigrante, `9`=Não informado.

### `PVISMIN` — Minoria visível
`1`=Minoria visível, `2`=Não é minoria visível, `9`=Não informado.

## Mercado de trabalho (LM)

### `PLM_30` — Risco de perda de renda do trabalho principal
**Pergunta-base:** "Eu posso perder meu emprego principal ou minha renda principal de trabalho autônomo nas próximas 4 semanas" (escala de concordância)
| Código | Categoria |
|---|---|
| 01 | Concordo totalmente |
| 02 | Concordo |
| 03 | Não concordo nem discordo |
| 04 | Discordo |
| 05 | Discordo totalmente |
| 06 | Não está trabalhando em emprego/negócio |
| 99 | Não informado (faltante) |

### `PLM_40` — Impacto da COVID-19 em obrigações financeiras/necessidades essenciais
| Código | Categoria |
|---|---|
| 1 | Impacto grande |
| 2 | Impacto moderado |
| 3 | Impacto pequeno |
| 4 | Nenhum impacto |
| 5 | Cedo demais para saber |
| 9 | Não informado (faltante) |

## Peso amostral

### `PUMFFACT` — Fator de ponderação
Fator numérico contínuo pra rebalancear a amostra contra os totais populacionais reais (a amostra é *crowdsource*, adesão espontânea — não é proporcional à população real; ver ressalva abaixo). Útil se for calcular estatísticas que devem representar a população canadense; para EDA exploratória e para o modelo preditivo (ver `docs/decisions.md`), não é usado diretamente.

---

## Ressalva importante: *crowdsource file*

Esta é uma pesquisa online por **adesão espontânea** (quem viu o convite e quis responder), não uma amostra probabilística — por isso a amostra observada é bem enviesada (ex.: ~75% mulheres, ver `docs/progress.md`). Estatísticas descritas aqui valem para a amostra coletada; generalizar para "a população canadense" sem usar o peso `PUMFFACT` (e mesmo assim, com cautela) não é estatisticamente válido.
