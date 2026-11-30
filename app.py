import csv
import io
import re

import pandas as pd
import streamlit as st

st.set_page_config(page_title="Raio-x de Planilhas", page_icon="logo.png", layout="wide")
with st.container(horizontal_alignment="center"):
    st.image("logo.png", width=180)
st.title("Raio-X Instântaneo de Planilhas")
st.write("Suba uma planilha do Excel ou um CSV para explorar os dados automaticamente")

#botão
file = st.file_uploader("Escolha sa planilha", type=["csv", "xlsx"])

if file is not None:
    try:
        if file.name.lower().endswith(".csv"):
            raw = file.getvalue()
            try:
                texto = raw.decode("utf-8-sig").strip()
            except UnicodeDecodeError:
                texto = raw.decode("cp1252", errors="replace").strip()

            if not texto:
                raise ValueError("O arquivo CSV está vazio.")

            amostra = "\n".join(texto.splitlines()[:20])
            try:
                sep = csv.Sniffer().sniff(amostra, delimiters=",;\t|").delimiter
            except csv.Error:
                sep = ","
            decimal = "," if sep != "," and re.search(rf'(?:^|{re.escape(sep)})\s*"?-?\d+,\d+"?\s*(?:{re.escape(sep)}|\r?$)', texto, re.M) else "."
            df = pd.read_csv(io.StringIO(texto), sep=sep, decimal=decimal)
        else:
            df = pd.read_excel(file)
    except Exception as e:
        st.error(f"Não foi possível ler a planilha: {e}")
        st.stop()

    col1, col2 = st.columns(2)
    col1.metric("Total de linhas", df.shape[0])
    col2.metric("Total de Colunas", df.shape[1])

    st.subheader("Prévia....")
    st.dataframe(df, use_container_width=True)

    st.markdown("<h3 style='text-align: center; color: #4FD1A5;'>Visualização Gráfica</h3>", unsafe_allow_html=True)

    todas_colunas = df.columns.tolist()
    coluna_grafico = st.selectbox("Escolha uma coluna para analisar:", todas_colunas)

    # numerica ou texto
    if pd.api.types.is_numeric_dtype(df[coluna_grafico]):
        st.bar_chart(df[coluna_grafico])
    else:

        contagem = df[coluna_grafico].value_counts()
        st.write(f"Contagem de registros por *{coluna_grafico}*:")
        st.bar_chart(contagem)

    st.markdown("<h3 style='text-align: center; color: #4FD1A5;'>Cruzamento de Colunas</h3>", unsafe_allow_html=True)

    colunas_texto = df.select_dtypes(exclude="number").columns.tolist()
    colunas_numericas = df.select_dtypes(include="number").columns.tolist()

    if colunas_texto and colunas_numericas:
        col_a, col_b = st.columns(2)
        col_grupo = col_a.selectbox("Agrupar por:", colunas_texto)
        col_valor = col_b.selectbox("Somar valores de:", colunas_numericas)

        cruzamento = df.groupby(col_grupo)[col_valor].sum().sort_values(ascending=False)
        st.write(f"Soma de *{col_valor}* por *{col_grupo}*:")
        st.bar_chart(cruzamento)
    else:
        st.info("A planilha precisa ter pelo menos uma coluna de texto e uma numérica para fazer o cruzamento.")

    col_lat = next((c for c in todas_colunas if c.strip().lower() in ("lat", "latitude")), None)
    col_lon = next((c for c in todas_colunas if c.strip().lower() in ("lon", "lng", "long", "longitude")), None)

    if col_lat and col_lon:
        st.markdown("<h3 style='text-align: center; color: #4FD1A5;'>Mapa</h3>", unsafe_allow_html=True)
        if st.checkbox("Montar mapa com as coordenadas encontradas"):
            st.map(df[[col_lat, col_lon]].dropna(), latitude=col_lat, longitude=col_lon)
