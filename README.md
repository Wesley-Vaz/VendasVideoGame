# Análise de vendas de videogames

## Integrantes

- Nome do(a) integrante 1
- Nome do(a) integrante 2

## Tema e objetivo

Este projeto analisa as vendas de videogames por plataforma, gênero, região, ano de lançamento e publicadora.

O objetivo é explorar os dados, identificar padrões de vendas e apresentar os resultados em gráficos e em um dashboard interativo.

## Dataset e fonte

Foi utilizado o dataset **Video Game Sales**, disponível no [Kaggle](https://www.kaggle.com/datasets/gregorut/videogamesales).

O arquivo tratado usado pelo dashboard é `vgsales_tratado.csv`. Os valores das colunas de vendas são expressos em milhões de cópias.

## Pergunta principal

Como as vendas dos jogos registrados no dataset variam entre plataformas, gêneros, regiões e anos?

## Tratamento dos dados

Os dados foram carregados e preparados com Pandas. Foram inspecionadas as dimensões, as colunas, os tipos de dados, os valores ausentes e os registros duplicados.

O tratamento incluiu a remoção de registros com valores ausentes, a conversão do ano de lançamento para número inteiro e a substituição de alguns códigos de plataforma por nomes mais legíveis.

## Análises e visualizações

As análises com Plotly exploram, entre outros aspectos:

- Vendas globais acumuladas por plataforma e gênero.
- Vendas dos jogos líderes em cada região.
- Vendas globais por ano de lançamento.
- Publicadoras com maiores vendas acumuladas.

Os gráficos são acompanhados por interpretações dos padrões observados.

## Dashboard

O dashboard foi desenvolvido com Streamlit e contém gráficos Plotly e filtros interativos por gênero, plataforma, período de lançamento e nome do jogo. Os resultados apresentados são atualizados conforme os filtros selecionados.

## Como executar localmente

Com Python instalado, abra o terminal na pasta do projeto e execute:

```bash
python -m venv .venv
```

No PowerShell, ative o ambiente virtual:

```powershell
.\.venv\Scripts\Activate.ps1
```

Instale as dependências:

```bash
python -m pip install -r requirements.txt
```

Inicie o dashboard:

```bash
python -m streamlit run dashboard.py
```

Mantenha `dashboard.py`, `vgsales_tratado.csv` e `requirements.txt` na estrutura de pastas indicada no repositório.

## Dashboard publicado

[Abra o dashboard publicado no Streamlit](https://vendasvideogame.streamlit.app/)

## Limitações

Os resultados descrevem os jogos presentes no dataset e não necessariamente representam todas as vendas ou todos os jogos do mercado de videogames.
