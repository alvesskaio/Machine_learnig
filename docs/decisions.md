# Decisões

Registro de decisões tomadas no projeto, com data e motivo.

## 2026-08-16 — Ambiente de desenvolvimento

- **Decisão:** usar VS Code + extensão Jupyter + `uv` para gerenciar venv e dependências.
- **Motivo:** `uv` e VS Code já estavam instalados; `uv` é rápido para criar ambientes isolados por projeto, e o workflow local (com git) treina melhor do que notebooks só na nuvem (Kaggle/Colab).

## 2026-08-16 — Estrutura de pastas

- **Decisão:** um `pyproject.toml`/`.venv` único na raiz (compartilhado por todos os projetos), com `Datasets/<nome>` para os dados brutos e `projects/<nome>` para o notebook/análise de cada dataset.
- **Motivo:** manter um venv só evita reinstalar as mesmas libs (pandas, sklearn etc.) a cada dataset novo, já que a prática é sempre parecida. Se algum projeto precisar de lib muito específica, dá pra adicionar sem afetar os outros — só não isola totalmente cada projeto (trade-off aceitável para prática).

## 2026-08-16 — Datasets fora do git

- **Decisão:** `Datasets/` entra no `.gitignore` (exceto a estrutura de pastas via `.gitkeep`); só o código (notebooks, scripts) é versionado.
- **Motivo:** datasets do Kaggle podem ser grandes e não fazem sentido versionar no git; o repositório fica sobre o código/análise, e os dados podem ser rebaixados quando necessário.
- **Atualizado em 2026-08-16 (mesmo dia):** ver decisão seguinte — o padrão de pastas dentro de `Datasets/<nome>` foi detalhado, mudando o que exatamente fica fora do git.

## 2026-08-16 — Padrão de pastas por dataset (raw / processed / metadata)

- **Decisão:** cada dataset segue a estrutura:
  ```
  Datasets/<slug-exato-do-kaggle>/
  ├── dataset-metadata.json   ← versionado no git (contexto/documentação)
  ├── raw/                    ← fora do git (dados originais, nunca editados manualmente)
  └── processed/              ← fora do git (versões tratadas/limpas salvas durante a prática)
  ```
  O nome da pasta usa o slug exato do Kaggle (ex.: `titanic-dataset`, não um apelido). Comandos padrão pra popular:
  ```bash
  uv run kaggle datasets download -d <owner>/<slug> -p Datasets/<slug>/raw --unzip
  uv run kaggle datasets metadata <owner>/<slug> -p Datasets/<slug>
  ```
- **Motivo:** o usuário quer praticar tratamento/limpeza de dados como parte do aprendizado, então precisa de um lugar separado pra salvar versões processadas sem sobrescrever o dado original (`raw/` intocado vs `processed/` editável). O `dataset-metadata.json` fica versionado porque é pequeno e é justamente o contexto (descrição, licença) que ajuda a entender o dataset — vale manter no histórico do projeto em vez de precisar rebaixar toda vez. Nome = slug exato do Kaggle evita ambiguidade sobre qual dataset é (vs. um apelido curto que poderia colidir ou perder a rastreabilidade com a fonte original).

## 2026-08-16 — Roteiro de conceitos: um arquivo por passo do pipeline (`docs/conceitos/`)

- **Decisão:** substituir o arquivo único `docs/conceitos-estatisticos.md` por uma pasta `docs/conceitos/` com 8 arquivos numerados, cada um cobrindo um passo de um projeto de ML, na ordem em que aparecem na prática:
  ```
  docs/conceitos/
  ├── 01-extracao-de-dados.md
  ├── 02-tratamento-de-dados.md
  ├── 03-estatistica-descritiva.md
  ├── 04-distribuicao.md
  ├── 05-relacao-entre-variaveis.md
  ├── 06-preparacao-para-modelos.md
  ├── 07-avaliacao-de-modelos.md
  └── 08-inferencia-estatistica.md
  ```
- **Motivo:** o arquivo único cresceria indefinidamente e misturava níveis de abstração — no rascunho inicial, extração/tratamento de dados (que não são conceitos de estatística) chegaram a ficar dentro de uma seção nomeada "estatística". Cogitamos separar por **área de conhecimento** (`dados/`, `estatistica/`, `machine-learning/`), mas o usuário preferiu organizar por **ordem de execução de um projeto real** — abrir a pasta já mostra o caminho a seguir (extrair → tratar → entender → preparar → avaliar → inferir), o que serve melhor ao objetivo de ter um roteiro de apoio pra seguir durante a prática, não só uma referência por assunto.

## 2026-08-16 — Interface local com Streamlit: portal único multipágina

- **Decisão:** usar [Streamlit](https://streamlit.io/) para dar uma interface aos projetos, com um único `app.py` na raiz que registra uma página por projeto via `st.navigation`/`st.Page`. Cada projeto guarda sua própria página em `projects/<slug>/page.py`, ao lado do `notebook.ipynb`. Sobe tudo com um comando só: `uv run streamlit run app.py`.
  ```
  app.py                       # portal: st.navigation() lista as páginas de cada projeto
  projects/<slug>/
  ├── notebook.ipynb           # EDA + modelo (exploração)
  └── page.py                  # interface Streamlit desse projeto (registrada no app.py)
  ```
- **Motivo:** o objetivo da pasta é ser um laboratório com vários projetos (um por dataset do Kaggle). A alternativa era um `app.py` independente por projeto, cada um numa porta (`streamlit run projects/<slug>/app.py --server.port ...`) — funciona, mas exige lembrar qual porta é de qual projeto e não tem navegação entre eles. Com o portal único, um comando só sobe tudo e o menu lateral do Streamlit lista os projetos automaticamente; o custo é manter `app.py` atualizado (uma linha nova) toda vez que um projeto ganha interface. Validado localmente: `uv add streamlit`, `app.py` + `projects/iris/page.py` criados, servidor testado em `localhost:8501` com predição funcionando (sliders → `LogisticRegression` já treinado no notebook → espécie prevista).

## 2026-08-16 — Portal com seções "Projetos" e "Documentação"

- **Decisão:** o `app.py` passa a agrupar as páginas em seções usando `st.navigation({"Projetos": [...], "Documentação": [...]})` em vez de uma lista única. A seção "Documentação" tem uma única página (`docs/page.py`) que lista todo `docs/**/*.md` (inclusive `docs/conceitos/`) num `st.selectbox` e renderiza o markdown escolhido — não é uma página por arquivo.
- **Motivo:** com só o Iris no menu não dava pra perceber que era um laboratório com múltiplas frentes; separar em seções deixa claro que existem "coisas que eu construí" (projetos) e "coisas que eu documentei" (decisões, progresso, roteiro de conceitos). Optamos por 1 página genérica que lê os `.md` dinamicamente em vez de 1 página por arquivo porque `docs/` já cresce com frequência (novos arquivos em `conceitos/`, novos registros em `decisions.md`/`progress.md`) — a lista no seletor se atualiza sozinha, sem precisar tocar em `app.py` a cada novo doc. Validado localmente: seção aparece no menu, seletor lista os 11 arquivos de `docs/` corretamente, markdown (incluindo checkboxes e blocos de código) renderiza certo.

## 2026-08-16 — Tratamento de faltantes no Titanic

- **Decisão:** `Cabin` removida (≈77% faltante); `Age` imputada com a mediana (≈20% faltante, mediana é mais robusta a outliers que a média); linhas com `Embarked` faltante (2 linhas) removidas.
- **Motivo:** volume de faltante de `Cabin` torna a coluna mais ruído que sinal; `Age` tem faltante relevante mas a coluna importa pra análise, então imputar (não descartar) preserva as linhas; `Embarked` tem faltante irrisório, então remover as poucas linhas não distorce o dataset.

## 2026-08-16 — EDA guiada por perguntas (passo 0 do roteiro)

- **Decisão:** todo dataset novo começa com uma seção "0. Perguntas norteadoras" no notebook (3-5 perguntas específicas, ligadas ao target quando existe), escrita **antes** da extração dos dados. Formalizado como `docs/conceitos/00-perguntas-e-hipoteses.md`, primeiro passo do roteiro.
- **Motivo:** o usuário notou que, sem uma pergunta guiando, a EDA vira "ficar olhando os dados" sem rumo — gráfico atrás de gráfico sem saber o porquê. Definir as perguntas antes dá propósito a cada seção seguinte (tratamento existe pra não corromper a resposta; relação entre variáveis é onde a maioria das perguntas se responde) e dá um critério claro de "quando parei de analisar" (quando todas as perguntas foram respondidas).

## 2026-08-17 — Dataset externo (não-Kaggle) sem `dataset-metadata.json`

- **Decisão:** o dataset ICC-MH 2020 (Statistics Canada) veio como pasta solta em `~/Downloads`, não do Kaggle. Ao trazer pra `Datasets/covid19-mental-health-canada/`, mantido o padrão `raw/` pro CSV, mas em vez de `dataset-metadata.json` (formato específico do Kaggle) foi criado um `README.md` documentando fonte, licença e apontando pra pasta `docs/` com codebooks/guias/questionários originais.
- **Motivo:** `dataset-metadata.json` é gerado pelo Kaggle CLI e não existe fora dele; forçar esse formato pra uma fonte diferente (StatCan) seria inventar dado. Um `README.md` cobre a mesma necessidade (saber de onde veio, sob qual licença, como interpretar) de forma que se aplica a qualquer fonte, não só Kaggle.

## 2026-08-17 — Tratamento de faltantes codificados por sentinela (COVID-19/saúde mental)

- **Decisão:** o dataset não usa células vazias pra "não respondeu" — cada coluna tem seu próprio código-sentinela (`9`, `99` ou `09`), documentado no codebook. Antes de qualquer análise, um dicionário `coluna → código` (montado a partir do codebook) converte esses sentinelas em `NaN` de verdade via `.replace()`. Como o maior faltante isolado é ~1.35% (`ANXDVGAD`/`ANXDVGAC`/`ANXDVSEV`), a decisão foi remover as linhas com faltante em qualquer uma das colunas centrais da análise (`dropna` num subconjunto de colunas), em vez de imputar coluna a coluna — 45.989 → 44.623 linhas (~3% descartado).
- **Motivo:** com sentinela específico por coluna (e não um `NaN` genérico do pandas), tratar sem consultar o codebook geraria estatística errada silenciosamente (ex.: `9` sendo contado como resposta válida "Extremely"/"Nearly every day"). Como todo faltante individual é pequeno, imputar traria complexidade (que valor imputar pra uma escala Likert?) sem ganho real — remover as linhas é mais simples e ainda preserva 97% dos dados.

## 2026-08-17 — Preparação e treino do primeiro modelo (COVID-19/saúde mental)

- **Decisão:** encoding diferenciado por tipo de coluna — colunas com código já ordenado (`AGEGR_10`, `PCSIZMIZ`, `MH_10`, `MH_20`, `MHDVMHI`, itens `BH_60*`/`BH_55*`/`PBH_55L`) entram como número direto; colunas sem ordem real (`DEM_10`, `PPROV`, `PIIDFLAG`, `PIMMST`, `PVISMIN`) e duas colunas com categoria "escape" que quebra a ordem (`PLM_30` tem "Not working", `PLM_40` tem "Too soon to tell") entram via one-hot encoding. `indice_preocupacao` (criada na seção 2) foi deixada de fora das features do modelo. Dois modelos treinados como baseline — Regressão Logística e Random Forest —, ambos com `class_weight="balanced"` e split treino/teste estratificado (80/20).
- **Motivo:** usar o código numérico bruto numa coluna sem ordem real (ex.: província) faria o modelo enxergar uma relação de "maior/menor" que não existe; por isso o one-hot nessas colunas, mesmo custando mais features (27 → 42 após o encoding). `PLM_30`/`PLM_40` pareciam escalas ordenadas mas tinham uma categoria que não é "nem mais nem menos" que as outras — forçar ordinal ali distorceria a distância entre categorias. `indice_preocupacao` foi excluída do X porque é uma combinação linear exata dos itens `BH_55*`/`PBH_55L`, que já entram individualmente — incluir os dois só duplicaria peso da mesma informação (multicolinearidade perfeita), sem ganho, e ainda arriscando confundir a leitura de coeficientes/importâncias. `class_weight="balanced"` porque o alvo é desbalanceado (71% / 29%): sem isso, um modelo poderia aprender a sempre prever a classe majoritária e ainda parecer bom em acurácia. Dois modelos (não um só) pra comparar um baseline simples/interpretável com um mais flexível, e cross-validation de 5 dobras pra confirmar que o resultado (AUC ~0.89-0.90) não foi sorte de um split específico.

## 2026-08-16 — Auto-descoberta de projetos na sidebar

- **Decisão:** `app.py` não lista mais os projetos na mão. Ele escaneia `projects/*/page.py` e monta a seção "Projetos" automaticamente; cada pasta de projeto ganha um `meta.py` com `TITLE`/`ICON` (ex.: `projects/iris/meta.py`), lido via `exec()` isolado num dict (sem importar o `page.py`, que dispara código Streamlit ao ser executado). Criar um projeto novo = criar a pasta com `page.py` + `meta.py`; zero edição em `app.py`.
- **Motivo:** avaliamos 3 caminhos — (A) auto-descoberta pura usando o nome da pasta como título, (B) auto-descoberta + metadados no `page.py`, (C) um arquivo de registro central (`projects/registry.py`) listando cada projeto manualmente. Escolhemos uma variação do (B): metadados ficam num `meta.py` separado do `page.py` (não dentro dele) porque `st.Page` executa o `page.py` inteiro sempre que a página é aberta — se `app.py` importasse o `page.py` só pra ler `TITLE`/`ICON`, ele rodaria a interface toda (carregar dados, treinar modelo, chamadas `st.*`) fora do contexto de uma página ativa, o que quebra. Um `meta.py` minúsculo ao lado resolve isso sem esse custo. Ficou mais alinhado ao objetivo de laboratório com muitos projetos do que o registro central (C), que ainda exigiria edição manual a cada projeto novo, só que centralizada. Validado localmente: `app.py` reescrito, `projects/iris/meta.py` criado, app recarregado no navegador sem erro e com o Iris aparecendo normalmente no menu.

## 2026-08-17 — Variável-alvo definida: `ANXDVGAC` (COVID-19/saúde mental)

- **Decisão:** entre as três variáveis de ansiedade disponíveis (`ANXDVGAD` escore contínuo 0-21, `ANXDVSEV` severidade em 5 níveis, `ANXDVGAC` cut-point binário), o usuário definiu `ANXDVGAC` como alvo do modelo — problema de **classificação binária** ("Met cut-point" vs "Did not meet cut-point"), não regressão nem classificação multiclasse.
- **Motivo:** `ANXDVGAC` é o corte clínico já validado (GAD-7 ≥ 10) usado na literatura de triagem de ansiedade, então prever essa variável tem interpretação prática direta ("a pessoa provavelmente precisa de atenção clínica?"), diferente de prever o escore exato (`ANXDVGAD`) ou uma faixa de severidade (`ANXDVSEV`), que são mais difíceis de avaliar/agir sobre. `ANXDVGAD`/`ANXDVSEV` continuam usadas na EDA como contexto, mas não são o alvo do modelo (seções `06`-`08` do roteiro).

## 2026-08-17 — Seleção de colunas em função do alvo (COVID-19/saúde mental)

- **Decisão:** com `ANXDVGAC` como alvo, o notebook foi refeito removendo 15 das 43 colunas originais antes de qualquer tratamento, em 3 grupos:
  1. **Vazamento de dado:** `ANXDVGAD`, `ANXDVSEV` e os 7 itens `MH_15A`-`G` (a soma recodificada desses 7 itens é o próprio `ANXDVGAD`, do qual `ANXDVGAC` é derivado por corte ≥10). Usá-los como feature seria prever o alvo a partir dele mesmo.
  2. **Redundância:** `MH_05` (idêntica a `MHDVMHI`, só invertida), `PAGEGR` (faixa etária mais granular, mesma fonte de `AGEGR_10`) e `PRURURB` (binário rural/urbano, contido em `PCSIZMIZ`, mais granular). Mantida sempre a versão mais granular/limpa, exceto faixa etária — aí ficamos com a mais grossa (`AGEGR_10`, 6 categorias) porque já mostrou tendência monotônica clara com o alvo numa EDA anterior, e fragmentar em 10 categorias (`PAGEGR`) não trazia ganho evidente.
  3. **Administrativas:** `PUMFID` (id de linha), `VERDATE` (constante) e `PUMFFACT` (peso amostral — ajuste estatístico do desenho da pesquisa, não um atributo real de uma pessoa; não faz sentido como feature de um modelo que precisaria "perguntar" isso a alguém novo).
  - As 28 colunas restantes (target incluso) seguem candidatas a feature. Um índice agregado (`indice_preocupacao`, média dos 12 itens `BH_55*`/`PBH_55L`) foi criado como feature derivada, mantendo os itens originais também.
  - Faltantes (códigos-sentinela) tratados só nas 28 colunas restantes — não faz sentido gastar esforço tratando coluna que já foi descartada. `dropna()` sobre todas elas (sem coluna específica) removeu 45.989 → 42.879 linhas (~6,8%, um pouco mais que antes da seleção porque agora entram no crivo os itens `BH_55*`/`PLM_30`/`PIIDFLAG`/`PIMMST`/`PVISMIN`, que não estavam no subconjunto anterior).
- **Motivo:** manter colunas de vazamento infla artificialmente a performance do modelo sem generalizar (o modelo "decoraria" a fórmula do alvo em vez de aprender um padrão real); manter redundância aumenta multicolinearidade sem ganho de informação; manter colunas administrativas é ruído puro. `PIIDFLAG`/`PVISMIN`/`PIMMST` (atributos sensíveis) foram mantidas para a EDA — entender disparidades é informação relevante — mas com ressalva registrada no notebook de que usá-las como feature de um modelo real pede cuidado ético; a decisão final sobre incluí-las fica pra seção `06`. Correlação (point-biserial) do alvo com as 4 variáveis numéricas/ordinais restantes ficou moderada e consistente: `MH_20` (estresse) 0.46, `MHDVMHI` (saúde mental percebida) -0.48, `MH_10` (mudança vs. antes da pandemia) 0.43, `indice_preocupacao` 0.41 — nenhuma isoladamente decide o alvo, reforçando que o problema pede um modelo com várias features, não uma regra simples de um único corte.
