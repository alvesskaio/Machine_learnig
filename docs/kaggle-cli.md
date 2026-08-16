# Kaggle CLI — referência

Guia de uso da ferramenta `kaggle` (instalada via `uv add kaggle`, rodar sempre com `uv run kaggle ...`).

## Setup (já feito neste projeto)

- Pacote instalado no `pyproject.toml` do projeto.
- Token de API salvo em `C:\Users\kaioa\.kaggle\access_token` (fora do repo — nunca versionar).
- Gerar/revogar token em: kaggle.com → avatar → Settings → seção API.

## Comandos por área

### Datasets (`kaggle datasets` / `d`) — o mais usado

| Comando | O que faz |
|---|---|
| `datasets list -s <termo>` | busca datasets por palavra-chave |
| `datasets files <owner>/<slug>` | lista arquivos do dataset (nome, tamanho, data) — **não** traz colunas |
| `datasets download -d <owner>/<slug> -p Datasets/<nome> --unzip` | baixa e descompacta |
| `datasets metadata <owner>/<slug> -p <pasta>` | baixa `dataset-metadata.json` com título, descrição, licença, keywords |

### Padrão para baixar um dataset novo neste projeto

Ver decisão em `decisions.md` ("Padrão de pastas por dataset"). Sempre os dois comandos, usando o slug exato do Kaggle como nome de pasta:

```bash
uv run kaggle datasets download -d <owner>/<slug> -p Datasets/<slug>/raw --unzip
uv run kaggle datasets metadata <owner>/<slug> -p Datasets/<slug>
```

Isso gera:
```
Datasets/<slug>/
├── dataset-metadata.json   (versionado — contexto do dataset)
├── raw/                    (fora do git — dados originais)
└── processed/              (fora do git — criar quando for salvar dado tratado)
```

### Competitions (`kaggle competitions` / `c`)

| Comando | O que faz |
|---|---|
| `competitions list` | lista competições |
| `competitions download -c <nome>` | baixa dados de treino/teste |
| `competitions leaderboard <nome> -s` | leaderboard público |
| `competitions submit -c <nome> -f <arquivo> -m "msg"` | envia predição |

### Kernels (`kaggle kernels` / `k`) — notebooks públicos de outras pessoas

| Comando | O que faz |
|---|---|
| `kernels list -s <termo>` | busca notebooks publicados sobre um tema/dataset |
| `kernels pull <owner>/<kernel>` | baixa o código do notebook |
| `kernels output <owner>/<kernel>` | baixa arquivos de saída (modelos, gráficos) |

### Outros

- `models` — Kaggle Models (modelos pré-treinados, tipo Hugging Face Hub).
- `forums` — discussões da comunidade sobre um dataset/competição.
- `quota` — cota semanal de GPU/TPU.
- `config view/set` — configurações padrão da CLI.

## A API traz documentação dos dados?

**Sim, mas é texto livre, não estruturado.** Testado com o dataset `uciml/iris`:

```bash
uv run kaggle datasets metadata uciml/iris -p Datasets/iris
```

Retorna (`dataset-metadata.json`):
- `description` — texto "About this dataset" escrito pelo autor (varia muito de qualidade entre datasets; o do Iris cita o paper original e lista as colunas).
- `subtitle`, `title`, `keywords`, `licenses`.
- `usabilityRating`, `totalViews`, `totalVotes` — sinal de qualidade/popularidade.

**O que a API não traz:**
- Dicionário de colunas estruturado (tipo, descrição por campo) — isso só existe visualmente no site (aba "Column" ao abrir um CSV lá), não é exposto via API/CLI.
- `datasets files` só dá nome/tamanho/data do arquivo, nada sobre conteúdo.

### Dicionário de dados nem sempre existe

A maioria dos datasets do Kaggle **não tem** um dicionário de dados formal — não existe campo obrigatório nem padronizado pra isso na plataforma. O que pode (ou não) existir:

- A `description` explicando as colunas em texto livre (caso "sortudo", como o Iris).
- Um **arquivo extra dentro do próprio dataset** (ex.: `data_description.txt`, `column_dictionary.csv`) — alguns autores mais cuidadosos incluem isso, mas não é padrão nem garantido.
- Nada — só nomes de coluna crus, exigindo inferir pelo nome/valores ou por notebooks públicos.

Por isso, sempre vale checar os arquivos baixados (`datasets files <owner>/<slug>`) antes de assumir que não tem dicionário — às vezes ele veio junto e passa despercebido.

## Fluxo recomendado pra cada dataset novo

1. `datasets metadata` → ler a descrição oficial.
2. `datasets files <owner>/<slug>` → checar se não veio algum arquivo de descrição/dicionário junto dos dados (nem sempre óbvio pelo nome).
3. Baixar e rodar `df.info()` / `df.describe()` / `df.head()` você mesmo pra entender as colunas de fato.
4. Se algo não fizer sentido, `kernels list -s <termo>` → notebooks públicos mais votados costumam explicar melhor que a descrição oficial.
5. `forums` como último recurso, se ainda tiver dúvida.
