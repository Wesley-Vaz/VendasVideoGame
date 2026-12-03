import pandas as pd
import plotly.express as px
import streamlit as st

st.set_page_config(page_title="Vendas de Videogames", page_icon="🎮", layout="wide")


def mostrar_grafico(fig):
    """Aplica um visual consistente e exibe o gráfico no Streamlit."""
    fig.update_layout(template="plotly_white", margin=dict(t=60, b=40))
    st.plotly_chart(fig, width="stretch")


st.title("🎮 Vendas de videogames")
st.caption("Explore as vendas por plataforma, gênero, região e ano.")

with st.expander("Sobre o projeto e o dataset"):
    st.markdown("""
    **Fonte:** [Video Game Sales no Kaggle](https://www.kaggle.com/datasets/gregorut/videogamesales)

    Este projeto explora padrões de vendas de videogames por plataforma,
    gênero, região, ano de lançamento e publicadora. Os valores de vendas
    são expressos em milhões de cópias.

    **Pergunta principal:** Como as vendas dos jogos registrados nesta base
    variam entre essas categorias?
    """)

    st.markdown("""
    **Variáveis principais:**
    - `Name`: nome do jogo.
    - `Platform`: plataforma.
    - `Year`: ano de lançamento.
    - `Genre`: gênero.
    - `Publisher`: publicadora.
    - `NA_Sales`, `EU_Sales`, `JP_Sales`, `Other_Sales`: vendas por região.
    - `Global_Sales`: vendas globais.
    """)


df = pd.read_csv("vgsales_tratado.csv")

# Filtros do dashboard
st.sidebar.header("Filtros")

lista_generos = sorted(df["Genre"].dropna().unique())
generos_escolhidos = st.sidebar.multiselect(
    "Gêneros", options=lista_generos, default=lista_generos
)

lista_plataformas = sorted(df["Platform"].dropna().unique())
plataformas_escolhidas = st.sidebar.multiselect(
    "Plataformas", options=lista_plataformas, default=lista_plataformas
)

ano_min = int(df["Year"].min())
ano_max = int(df["Year"].max())

anos_escolhidos = st.sidebar.slider(
    "Intervalo de anos", min_value=ano_min, max_value=ano_max, value=(ano_min, ano_max)
)

nome_jogo = st.sidebar.text_input("Buscar jogo pelo nome").strip()

# Aplica todos os filtros
df_filtrado = df[
    df["Genre"].isin(generos_escolhidos)
    & df["Platform"].isin(plataformas_escolhidas)
    & df["Year"].between(anos_escolhidos[0], anos_escolhidos[1])
    & df["Name"].astype(str).str.contains(nome_jogo, case=False, na=False, regex=False)
]

if df_filtrado.empty:
    st.warning("Nenhum jogo corresponde aos filtros selecionados.")
    st.stop()


# Indicadores atualizados conforme os filtros
col1, col2, col3 = st.columns(3)

col1.metric("Registros selecionados", f"{len(df_filtrado):,}")
col2.metric(
    "Vendas globais acumuladas (milhões)", f"{df_filtrado['Global_Sales'].sum():,.1f}"
)
col3.metric("Plataformas selecionadas", df_filtrado["Platform"].nunique())


with st.expander("Ver uma amostra dos dados filtrados"):
    st.dataframe(df_filtrado.head(10), use_container_width=True)


# Vendas por plataforma e por gênero
st.header("Vendas por plataforma e gênero")

col1, col2 = st.columns(2)

with col1:
    vendas_plataforma = (
        df_filtrado.groupby("Platform", as_index=False)["Global_Sales"]
        .sum()
        .sort_values("Global_Sales", ascending=False)
    )

    fig = px.bar(
        vendas_plataforma,
        x="Platform",
        y="Global_Sales",
        title="Vendas globais por plataforma",
        labels={"Platform": "Plataforma", "Global_Sales": "Vendas (milhões de cópias)"},
    )
    mostrar_grafico(fig)

    plataforma_lider = vendas_plataforma.iloc[0]
    st.caption(
        f"Maior total no filtro: {plataforma_lider['Platform']} "
        f"({plataforma_lider['Global_Sales']:.2f} milhões)."
    )

with col2:
    vendas_genero = (
        df_filtrado.groupby("Genre", as_index=False)["Global_Sales"]
        .sum()
        .sort_values("Global_Sales", ascending=False)
    )

    fig = px.bar(
        vendas_genero,
        x="Genre",
        y="Global_Sales",
        title="Vendas globais por gênero",
        labels={"Genre": "Gênero", "Global_Sales": "Vendas (milhões de cópias)"},
    )
    mostrar_grafico(fig)

    genero_lider = vendas_genero.iloc[0]
    st.caption(
        f"Maior total no filtro: {genero_lider['Genre']} "
        f"({genero_lider['Global_Sales']:.2f} milhões)."
    )


# Vendas ao longo do tempo e por publicadora
st.header("Vendas por ano e publicadora")

col1, col2 = st.columns(2)

with col1:
    vendas_por_ano = (
        df_filtrado.groupby("Year", as_index=False)["Global_Sales"]
        .sum()
        .sort_values("Year")
    )

    fig = px.line(
        vendas_por_ano,
        x="Year",
        y="Global_Sales",
        title="Vendas globais por ano de lançamento",
        labels={"Year": "Ano", "Global_Sales": "Vendas (milhões de cópias)"},
        markers=True,
    )
    mostrar_grafico(fig)

with col2:
    vendas_por_publicadora = (
        df_filtrado.groupby("Publisher", as_index=False)["Global_Sales"]
        .sum()
        .sort_values("Global_Sales", ascending=False)
        .head(10)
        .sort_values("Global_Sales", ascending=True)
    )

    fig = px.bar(
        vendas_por_publicadora,
        x="Global_Sales",
        y="Publisher",
        orientation="h",
        title="10 publicadoras com maiores vendas globais",
        labels={
            "Publisher": "Publicadora",
            "Global_Sales": "Vendas (milhões de cópias)",
        },
    )
    mostrar_grafico(fig)


# Comparação de vendas somadas entre regiões
st.header("Comparação de vendas entre regiões")

colunas_regioes = ["NA_Sales", "EU_Sales", "JP_Sales", "Other_Sales"]

nomes_regioes = {
    "NA_Sales": "América do Norte",
    "EU_Sales": "Europa",
    "JP_Sales": "Japão",
    "Other_Sales": "Outras regiões",
}

vendas_regiao = (
    df_filtrado[colunas_regioes].sum().rename_axis("Region").reset_index(name="Sales")
)

vendas_regiao["Region"] = vendas_regiao["Region"].replace(nomes_regioes)

fig = px.bar(
    vendas_regiao,
    x="Region",
    y="Sales",
    title="Vendas acumuladas por região",
    labels={"Region": "Região", "Sales": "Vendas (milhões de cópias)"},
)
mostrar_grafico(fig)


# Jogos líderes em cada região, calculados sobre os dados filtrados
st.header("Jogos líderes nas regiões")

indices_lideres = [df_filtrado[coluna].idxmax() for coluna in colunas_regioes]
indices_lideres = list(dict.fromkeys(indices_lideres))

jogos_lideres = df_filtrado.loc[indices_lideres, ["Name", "Platform", *colunas_regioes]]

dados_lideres = jogos_lideres.melt(
    id_vars=["Name", "Platform"],
    value_vars=colunas_regioes,
    var_name="Region",
    value_name="Sales",
)

dados_lideres["Region"] = dados_lideres["Region"].replace(nomes_regioes)

fig = px.bar(
    dados_lideres,
    x="Name",
    y="Sales",
    color="Region",
    barmode="group",
    title="Vendas regionais dos jogos líderes",
    labels={"Name": "Jogo", "Sales": "Vendas (milhões de cópias)", "Region": "Região"},
    hover_data=["Platform"],
)
fig.update_layout(xaxis_tickangle=-30)
mostrar_grafico(fig)

for coluna, nome_regiao in nomes_regioes.items():
    jogo = df_filtrado.loc[df_filtrado[coluna].idxmax()]
    st.write(
        f"**{nome_regiao}:** {jogo['Name']} " f"({jogo[coluna]:.2f} milhões de cópias)."
    )


# Top cinco jogos por região
st.header("Cinco jogos mais vendidos por região")

for coluna, nome_regiao in nomes_regioes.items():
    with st.expander(nome_regiao):
        top_5 = df_filtrado.nlargest(5, coluna)[["Name", "Platform", coluna]]

        fig = px.bar(
            top_5,
            x=coluna,
            y="Name",
            color="Platform",
            orientation="h",
            title=f"Cinco maiores vendas — {nome_regiao}",
            labels={
                coluna: "Vendas (milhões de cópias)",
                "Name": "Jogo",
                "Platform": "Plataforma",
            },
        )
        fig.update_yaxes(categoryorder="total ascending")
        mostrar_grafico(fig)


st.info(
    "Os indicadores, gráficos e resultados acima correspondem aos filtros "
    "selecionados na barra lateral."
)
