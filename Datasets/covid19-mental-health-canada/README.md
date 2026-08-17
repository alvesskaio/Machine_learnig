# Impacts of COVID-19 on Canadians – Monitoring Health Effects (ICC-MH), 2020

PUMF (Public Use Microdata File) da Statistics Canada — pesquisa em inglês/francês (ICC-MH / RCC-SM) sobre os efeitos da COVID-19 na saúde mental dos canadenses em 2020.

- **Fonte:** Statistics Canada, survey ICC-MH 2020.
- **Licença:** [Open Licence Agreement da Statistics Canada](https://www.statcan.gc.ca/eng/reference/licence) — ver `docs/Read me_OpenLicence_Lisez-moi_LicenceOuverte.txt`.
- **Arquivo principal:** `raw/iccmh2020rccsm_p.csv` — ~46 mil linhas, colunas codificadas (ex.: `MH_05`, `BH_60A`, `ANXDVGAD`, `DEM_10`).
- **Documentação:** as colunas são códigos numéricos, não legíveis diretamente — **usar o codebook antes de interpretar qualquer coluna**:
  - `docs/dicionario-dados-pt.md` — **dicionário de dados traduzido/resumido em português**, ponto de partida rápido pra consulta.
  - `docs/codebooks/` — dicionário de variáveis/códigos original, fonte de verdade (EN: `ICCMH2020_PUMF_Cdbk*.pdf`; FR: `RCCSM2020_FMGD_LvCds*.pdf`).
  - `docs/guides/` — guia de uso do usuário (metodologia, amostragem, ponderação — atenção à coluna de peso amostral `PUMFFACT`).
  - `docs/questionnaires/` — questionário original aplicado na pesquisa.

Estrutura espelha o padrão do repo (`raw/` com o dado bruto), com `docs/` adicional por não ser um dataset do Kaggle (sem `dataset-metadata.json`).
