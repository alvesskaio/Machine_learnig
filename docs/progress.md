# Progresso

Log do que foi feito, projeto a projeto.

## 2026-08-16

- Pasta `docs/` criada para registrar decisões e progresso.
- Ambiente de desenvolvimento definido (ver `decisions.md`).
- Datasets iniciais já presentes em `Datasets/iris` e `Datasets/teste`.
- Projeto `uv` inicializado (`pyproject.toml`, `.venv`) com pandas, numpy, scikit-learn, matplotlib, seaborn, jupyter e ipykernel.
- `.gitignore` ajustado para não versionar `.venv/` e `Datasets/` (dados baixados do Kaggle ficam só localmente).
- Estrutura `projects/<dataset>/` criada; primeiro notebook (`projects/iris/notebook.ipynb`) rodando EDA + baseline (LogisticRegression) sobre o Iris — executado com sucesso.
- Repositório git inicializado (via `uv init`).

## 2026-08-16 (continuação) — Kaggle CLI

- Pacote `kaggle` adicionado ao projeto (`uv add kaggle`).
- Token de API salvo em `C:\Users\kaioa\.kaggle\access_token` (fora do repo, fora do git).
- Autenticação testada com `uv run kaggle datasets list -s titanic` — funcionando.
- Criado `docs/kaggle-cli.md` com referência de comandos (datasets, competitions, kernels, models) e o que a API traz/não traz de documentação dos dados.

## 2026-08-16 (continuação 2) — Padrão de pastas de dataset

- Usuário apagou `Datasets/iris` e `Datasets/teste` pra recomeçar com um padrão definido.
- Definido padrão `Datasets/<slug-kaggle>/{dataset-metadata.json, raw/, processed/}` (ver `decisions.md`) — `raw/` e `processed/` fora do git, `dataset-metadata.json` versionado como contexto.
- `.gitignore` atualizado para o novo padrão (`Datasets/*/raw/`, `Datasets/*/processed/`).
- Iris rebaixado no novo padrão (`Datasets/iris/raw/`, `Datasets/iris/dataset-metadata.json`); `projects/iris/notebook.ipynb` atualizado para o novo caminho e reexecutado com sucesso.
- `docs/kaggle-cli.md` atualizado com os dois comandos padrão de download.

## 2026-08-16 (continuação 3) — Roteiro de estudo de estatística

- Criado `docs/conceitos-estatisticos.md`: guia de estudo com conceitos de estatística descritiva, distribuição, relação entre variáveis, preparação de dados, avaliação de modelos e inferência — com checkboxes pra marcar progresso e exemplos usando o dataset Iris.
- `docs/kaggle-cli.md` também ganhou nota sobre datasets do Kaggle geralmente não terem dicionário de dados formal (checar `datasets files` antes de assumir que não existe).

## 2026-08-16 (continuação 4) — Prática de EDA no notebook do Iris

- Adicionadas células no `projects/iris/notebook.ipynb` (Nível 1-3 de `docs/conceitos-estatisticos.md`): histograma por variável, assimetria (skew), boxplot de outliers, matriz de correlação (heatmap), boxplot por espécie (categórica vs numérica).
- Notebook reexecutado do início ao fim com sucesso (4 gráficos gerados sem erro).

## 2026-08-16 (continuação 5) — README e primeiro commit

- Corrigido `docs/conceitos-estatisticos.md`: desvio padrão e variância eram tratados como o mesmo conceito, agora estão separados com explicação da relação entre os dois (variância = passo intermediário em unidade², desvio padrão = raiz da variância, na unidade original).
- Criado `README.md` com visão geral do projeto, como rodar (`uv sync`), estrutura de pastas e comando padrão de download de dataset.
- Primeiro commit feito (`88598a7`): ambiente, docs, `.gitignore`, e o projeto Iris completo (dataset-metadata.json + notebook). Dados brutos (`raw/`) e `.venv` ficam de fora, como planejado.

## 2026-08-16 (continuação 6) — Reorganização do roteiro de conceitos

- `docs/conceitos-estatisticos.md` removido e substituído por `docs/conceitos/`, com 8 arquivos numerados na ordem de um projeto de ML (extração → tratamento → descritiva → distribuição → relação entre variáveis → preparação para modelos → avaliação → inferência), mais um `README.md` de índice. Ver `docs/decisions.md` pro raciocínio da reorganização.
- Cada arquivo novo já vem com explicação completa, exemplos de código e checkboxes de progresso — inclui as seções de extração e tratamento de dados discutidas, que antes não existiam.

## 2026-08-16 (continuação 7) — Interface Streamlit (portal único)

- Dependência `streamlit` adicionada (`uv add streamlit`).
- Criado `app.py` na raiz (portal com `st.navigation`) e `projects/iris/page.py` (primeira página: sliders pras 4 medidas, treina a mesma `LogisticRegression` do notebook e prevê a espécie).
- Testado localmente: `uv run streamlit run app.py` sobe em `localhost:8501`; predição verificada no navegador (medidas médias → previu `Iris-versicolor`).
- Ver `docs/decisions.md` pro raciocínio de usar um portal único em vez de um app por porta.

## 2026-08-16 (continuação 8) — Seções "Projetos" e "Documentação" no portal

- `app.py` atualizado pra agrupar páginas em seções (`st.navigation` com dict).
- Criado `docs/page.py`: lista os `.md` de `docs/` (e `docs/conceitos/`) num seletor e renderiza o escolhido.
- Testado localmente: menu lateral mostra as duas seções, seletor lista os 11 arquivos, markdown renderiza corretamente (checkboxes, código).
- Ver `docs/decisions.md` pro raciocínio da mudança.

## 2026-08-16 (continuação 9) — Auto-descoberta de projetos na sidebar

- `app.py` reescrito: em vez de listar projetos na mão, escaneia `projects/*/page.py` e monta a seção "Projetos" sozinho.
- Criado `projects/iris/meta.py` com `TITLE`/`ICON` do projeto (lido separado do `page.py` pra não disparar código Streamlit fora de contexto).
- Testado localmente: app recarregado no navegador sem erro, Iris aparece normalmente no menu vindo da auto-descoberta.
- Ver `docs/decisions.md` pro raciocínio (comparação com as 3 opções cogitadas).

## 2026-08-16 (continuação 10) — Cheat sheet de comandos de análise

- Criado `docs/comandos-analise.md`: referência rápida de sintaxe (pandas/numpy/sklearn/scipy) organizada nas mesmas 8 seções de `docs/conceitos/`, cada uma linkando de volta pro arquivo de conceito correspondente pra explicação do "porquê".
- `docs/conceitos/README.md` atualizado apontando pro novo arquivo.
- `scipy` adicionado ao projeto (`uv add scipy`), pra rodar os comandos de inferência estatística (t-test, ANOVA, qui-quadrado) da seção 8 de `docs/comandos-analise.md`.

## 2026-08-16 (continuação 11) — Segundo dataset: Titanic

- Baixado `yasserh/titanic-dataset` (usabilidade 1.0, CSV único) em `Datasets/titanic-dataset/raw/Titanic-Dataset.csv`, com `dataset-metadata.json` versionado, seguindo o padrão de pastas já definido.
- Criado `projects/titanic-dataset/notebook.ipynb` como esqueleto (só título + célula de extração vazia) — desta vez o usuário pediu para fazer a EDA/análise ele mesmo, com o assistente guiando passo a passo pelo roteiro de `docs/conceitos/` em vez de escrever o notebook inteiro.

## 2026-08-16 (continuação 12) — Kernel do notebook e EDA completa do Titanic (seções 1-5)

- Resolvido erro "requires the ipykernel package": o VS Code estava com o kernel apontando pro Python global (`~\.local\bin\python3.14.exe`) em vez do `.venv` do projeto, que já tinha `ipykernel` instalado via `uv`. Selecionado manualmente o interpretador `.venv\Scripts\python.exe` no seletor de kernel.
- Desta vez, a pedido explícito do usuário (após o assistente lembrar da preferência de escrever o EDA sozinho e confirmar), o assistente escreveu o notebook completo das seções 1 a 5 do roteiro (`docs/conceitos/01` a `05`): extração (shape/dtypes/head), tratamento (duplicatas, faltantes — ver `decisions.md` —, auditoria de categorias), estatística descritiva (distribuição do target, `describe()`, `value_counts`, boxplots), distribuição (histogramas + skew), relação entre variáveis (heatmap de correlação, taxa de sobrevivência por `Sex`/`Pclass`/`Embarked`).
- Notebook executado do início ao fim sem erros (`jupyter nbconvert --execute --inplace`).

## 2026-08-17 (continuação 3) — Seções 6-7: preparação, treino e avaliação de modelos

- A pedido do usuário, o notebook ganhou as seções `6` (preparação) e `7` (treino/avaliação) do roteiro, com explicação em português simples em cada célula (markdown antes de cada bloco de código, sem jargão sem contexto) — pedido explícito do usuário após achar a explicação anterior confusa.
- Encoding: colunas com ordem natural (`MH_10`, `MH_20`, `MHDVMHI`, `AGEGR_10`, `PCSIZMIZ`, os itens `BH_60*`/`BH_55*`/`PBH_55L`) usadas como número direto; colunas sem ordem (`DEM_10`, `PPROV`, `PIIDFLAG`, `PIMMST`, `PVISMIN`) e duas que pareciam ordinais mas tinham categoria "escape" (`PLM_30` "Not working", `PLM_40` "Too soon to tell") tratadas com one-hot (`pd.get_dummies`, `drop_first=True`) — 27 colunas viraram 42 features após o one-hot. `indice_preocupacao` excluída do X por já ser a média dos itens `BH_55*`/`PBH_55L`, que entram individualmente (evita duplicar peso da mesma informação).
- Split treino/teste 80/20 estratificado (`stratify=y`, por causa do desbalanceamento 71/29); `StandardScaler` ajustado só no treino (evita vazamento no pré-processamento) e aplicado só nas colunas ordinais, usado só na Regressão Logística (Random Forest não precisa).
- Dois modelos treinados com `class_weight="balanced"` (Regressão Logística e Random Forest, 200 árvores), ambos com AUC ~0.89-0.90; validação cruzada de 5 dobras confirmou (AUC médio 0.896, desvio padrão 0.003). Recall alto pra "Met cut-point" (82% na logística) às custas de precision menor (62%) — trade-off esperado do `class_weight="balanced"`.
- Features mais fortes nos dois modelos: `MHDVMHI` (saúde mental percebida) e `MH_20` (estresse percebido) na frente, seguidas de `MH_10` (mudança desde a pandemia); no Random Forest, `BH_55K` (estresse familiar por confinamento) aparece como a 4ª mais importante, validando a decisão de manter os itens de preocupação individuais em vez de só o índice agregado. `PIIDFLAG` (identidade indígena) apareceu entre os coeficientes mais fortes da Regressão Logística — achado sinalizado com ressalva ética no notebook, não uma conclusão a usar sem contexto qualitativo.
- Seção "Conclusões" adicionada ao fim do notebook, respondendo as 5 perguntas norteadoras da seção 0 com base nos resultados reais.
- Notebook executado do início ao fim sem erros (`jupyter nbconvert --execute --inplace`).

## 2026-08-17 — Terceiro dataset: COVID-19 e saúde mental no Canadá

- Trazido dataset PUMF da Statistics Canada (survey ICC-MH 2020, "Impacts of COVID-19 on Canadians – Monitoring Health Effects") de `~/Downloads/covid_canada/` pra `Datasets/covid19-mental-health-canada/`, reorganizando a estrutura solta em pastas pra seguir o padrão do repo: `raw/iccmh2020rccsm_p.csv` (o CSV), `docs/` com codebooks, guias e questionários (PDFs) e os textos de licença/citação, e um `README.md` novo (não é dataset do Kaggle, então não tem `dataset-metadata.json` — o README documenta fonte, licença e onde achar o dicionário de variáveis).
- Criado `projects/covid19-mental-health-canada/notebook.ipynb` como esqueleto (título + seção "0. Perguntas norteadoras" vazia + célula de extração), seguindo o mesmo padrão do Titanic — usuário faz a EDA, assistente só monta a infra.

## 2026-08-17 (continuação) — EDA completa do COVID-19/saúde mental (seções 1-5) e definição do objetivo

- Usuário definiu o objetivo do projeto: prever o nível de ansiedade dos canadenses (escala GAD-7: `ANXDVGAD`/`ANXDVSEV`/`ANXDVGAC`). A pedido explícito do usuário (confirmado via pergunta do assistente lembrando a preferência de escrever a EDA sozinho), o assistente escreveu o notebook completo das seções 1 a 5, e preencheu a seção 0 (perguntas) com base no objetivo informado.
- Lido o codebook completo (`docs/codebooks/ICCMH2020_PUMF_Cdbk.pdf`, 43 variáveis) pra mapear cada coluna/código antes de tratar os dados — diferença chave em relação ao Titanic: aqui não há `NaN`, "não respondeu" vem como código-sentinela por coluna (`9`, `99` ou `09`, documentado no codebook).
- Tratamento: 0 duplicatas; códigos-sentinela convertidos pra `NaN` (maior faltante é ~1.35% em `ANXDVGAD`/`ANXDVGAC`/`ANXDVSEV`); linhas com faltante nas colunas centrais da análise removidas (45.989 → 44.623 linhas, ~3% descartado); códigos numéricos convertidos em rótulos legíveis (`genero`, `provincia`, `faixa_etaria`, `impacto_financeiro`, `severidade_ansiedade`, `cutpoint_ansiedade`) — ver decisão em `decisions.md`.
- Descritiva/distribuição/relação: 29.2% da amostra bate o cut-point clínico de ansiedade (GAD-7 ≥ 10); amostra enviesada pra mulheres (~75%, esperado num *crowdsource file*). Sinal forte encontrado pra seções seguintes do roteiro (preparação/modelo): cut-point de ansiedade cai de 44.3% (15-24 anos) pra 12.3% (65+) e sobe de 19.5% (sem impacto financeiro) pra 52.8% (impacto financeiro maior) — `impacto_financeiro` e `faixa_etaria` despontam como features fortes.
- Notebook executado do início ao fim sem erros (`jupyter nbconvert --execute --inplace`).
- Criado `Datasets/covid19-mental-health-canada/docs/dicionario-dados-pt.md`: tradução/resumo em português das 43 variáveis do codebook (conceito, pergunta original e categorias de resposta traduzidas), pra consulta rápida sem abrir o PDF em inglês — deixa claro que o PDF original continua sendo a fonte de verdade em caso de dúvida. `README.md` do dataset atualizado apontando pro dicionário.
- Usuário definiu a variável-alvo final do modelo: `ANXDVGAC` (cut-point clínico de ansiedade, binário) — não `ANXDVGAD` (escore contínuo) nem `ANXDVSEV` (severidade em 5 níveis). Notebook (introdução, seção 0 e seção 3) e `decisions.md` atualizados pra refletir isso; problema passa a ser classificação binária pras próximas seções (`06`-`08`).

## 2026-08-17 (continuação 2) — Notebook refeito com seleção de colunas em função do alvo

- A pedido do usuário, o notebook foi refeito olhando pra `ANXDVGAC` como alvo desde a seção 2 (tratamento), com uma nova subseção "Seleção de colunas" que remove 15 das 43 colunas originais: vazamento de dado (`ANXDVGAD`, `ANXDVSEV`, os 7 itens `MH_15A`-`G` que compõem o escore), redundância (`MH_05`≡`MHDVMHI`, `PAGEGR`⊂`AGEGR_10`, `PRURURB`⊂`PCSIZMIZ`) e colunas administrativas (`PUMFID`, `VERDATE`, `PUMFFACT`) — raciocínio completo registrado em `decisions.md` e diretamente no notebook (célula markdown antes da seleção).
- Criada feature derivada `indice_preocupacao` (média dos 12 itens de preocupação com a COVID-19, `BH_55*`/`PBH_55L`), mantendo os itens originais também.
- Faltantes tratados só nas 28 colunas restantes; `dropna()` sem `subset` (mais simples já que a tabela só tem colunas relevantes) removeu 45.989 → 42.879 linhas (~6,8%).
- Seções 3-5 reescritas girando em torno do alvo: distribuição de `cutpoint_ansiedade`, correlação (point-biserial) do alvo 0/1 com as 4 variáveis numéricas/ordinais restantes (`MH_20` 0.46, `MHDVMHI` -0.48, `MH_10` 0.43, `indice_preocupacao` 0.41 — todas moderadas, nenhuma isolada decide o alvo), proporção que bate o cut-point por categoria (gênero, faixa etária, impacto financeiro, tamanho de comunidade, indígena/imigrante/minoria visível) e ranking de quais dos 12 itens de preocupação mais separam quem bate o cut-point (destaque: `BH_55K` "estresse familiar por confinamento", diferença de 0.76 pontos).
- Notebook executado do início ao fim sem erros (`jupyter nbconvert --execute --inplace`).
