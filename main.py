import pandas as pd
import streamlit as st

st.set_page_config(page_title="Dashboard Eletrônicos", layout="wide")

dados = pd.read_excel("BaseDados.xlsx")

st.title("📊 Dashboard Eletrônicos")
st.subheader("💡 Análise das principais fornecedoras de Notebooks")

st.write("📈 **Quantidade de Empresas na Base:**", dados["FABRICANTE"].nunique())


st.sidebar.title("🔎 Filtros")
fabricantes = st.sidebar.multiselect("Selecione as Empresas", dados["FABRICANTE"].unique())

if fabricantes:
    dados = dados[dados["FABRICANTE"].isin(fabricantes)]

col1, col2 = st.columns(2)
with col1:
    st.metric("💰 Receita Bruta", f"R$ {dados['TOTAL'].sum():,.2f}")
with col2:
    st.metric("📊 Média do Total Vendido", f"R$ {dados['TOTAL'].mean():,.2f}")

st.subheader("🚀 Lucro total por Fabricante")
st.bar_chart(
    dados.groupby("FABRICANTE")["TOTAL"].sum().reset_index(),
    x="FABRICANTE",
    y="TOTAL",
    color="FABRICANTE"
)

if not dados.empty:
    mais_vendido = dados.loc[dados["QUANTIDADE"].idxmax()]
    st.subheader("🏆 Empresa Top Um em Vendas")
    st.metric("Fabricante destaque:", mais_vendido["FABRICANTE"])

st.subheader("📋 Ranking de Produtos/Fabricantes")
ranking = dados.groupby("FABRICANTE")["TOTAL"].sum().sort_values(ascending=False)
st.dataframe(ranking)

st.subheader("📉 Média de Preço por Fabricante")
st.bar_chart(dados.groupby("FABRICANTE")["PRECO"].mean())

st.metric("📦 Quantidade Total de Itens Vendidos", f"{dados['QUANTIDADE'].sum():,}")