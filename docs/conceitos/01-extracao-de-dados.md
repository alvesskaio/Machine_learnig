# Extração de Dados

O que é: trazer o dado de onde ele está pra dentro do seu ambiente de análise (Python/Jupyter), de um jeito que dê pra confiar no que foi lido — tipos corretos, texto sem corromper, sem perder informação no caminho. É sempre o primeiro passo de qualquer projeto, antes de qualquer análise fazer sentido.

## Formatos de arquivo mais comuns

### CSV (Comma-Separated Values)

O formato mais comum no Kaggle — texto simples separado por vírgula (ou outro separador). Lido com `pd.read_csv()`.

```python
df = pd.read_csv("caminho/arquivo.csv")
```

- [ ] Sei ler um CSV com pandas.

### Banco de dados (SQL)

Alguns datasets vêm com um banco de dados de verdade em vez de (ou além de) um CSV — o Iris que baixamos, por exemplo, inclui um `database.sqlite`. Ler dados de um banco relacional é uma habilidade separada de "abrir um CSV": você escreve uma consulta (query) em SQL dizendo o que quer extrair.

```python
import sqlite3
con = sqlite3.connect("caminho/database.sqlite")
df = pd.read_sql("SELECT * FROM Iris", con)
```

- [ ] Sei conectar num banco SQLite e rodar uma query simples (`SELECT * FROM tabela`).
- [ ] Sei listar quais tabelas existem dentro de um banco (`SELECT name FROM sqlite_master WHERE type='table'`).

### Outros formatos que você vai encontrar

- **JSON** — comum em dados vindos de APIs; `pd.read_json()`.
- **Excel (.xlsx)** — `pd.read_excel()` (exige a lib `openpyxl` instalada).
- **Parquet** — formato binário mais eficiente pra datasets grandes; `pd.read_parquet()`.

- [ ] Sei que existem outros formatos além do CSV e onde procurar a função certa em pandas quando aparecer um novo.

## Encoding de texto

Arquivos de texto (CSV, JSON) são salvos numa "codificação" (encoding) que diz como transformar bytes em caracteres. A mais comum e segura por padrão é **UTF-8**. Quando o encoding é lido errado, texto com acento aparece corrompido (ex.: "São Paulo" vira "SÃ£o Paulo") — é sinal de que algo deu errado na extração, não um problema dos dados em si.

```python
df = pd.read_csv("arquivo.csv", encoding="utf-8")    # padrão
df = pd.read_csv("arquivo.csv", encoding="latin-1")  # se o UTF-8 der erro/corromper acentos
```

- [ ] Reconheço texto corrompido por encoding errado e sei tentar `latin-1` como alternativa.

## Primeira checagem depois de extrair

Assim que os dados estão numa tabela (DataFrame), antes de qualquer análise, vale confirmar que a extração funcionou direito:

```python
df.shape        # quantas linhas e colunas vieram
df.dtypes       # tipo de cada coluna
df.head()       # as primeiras linhas, pra olhar visualmente
```

Erro comum: uma coluna que deveria ser número vem como texto (`object`), porque algum valor no meio do arquivo está mal formatado (ex.: um `"N/A"` escrito no meio de uma coluna numérica). Isso é sinal de alerta pra investigar antes de seguir — geralmente esse tipo de problema é resolvido no próximo passo.

- [ ] Depois de ler qualquer dataset novo, confiro `shape`, `dtypes` e `head()` antes de seguir.

---

Próximo passo: [`02-tratamento-de-dados.md`](02-tratamento-de-dados.md).
