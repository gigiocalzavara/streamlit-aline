import streamlit as st
import psycopg2
import pandas as pd

def connect_to_db():
    return psycopg2.connect(
        dbname="n8n_queue",
        user="postgres",
        password="5dfb80cbb5160c321aff18683ed73c89",
        host="postgres",
        port="5432"
    )

def get_data():
    conn = connect_to_db()
    query = """
        SELECT
            data_envio,
            acs_nome,
            microarea,
            status
        FROM log_mensagens_aline
        ORDER BY data_envio DESC
    """
    df = pd.read_sql(query, conn)
    conn.close()
    return df

st.set_page_config(page_title="Dashboard Aline", layout="wide")
st.title("Dashboard Aline – Mensagens aos ACS")

data = get_data()

col1, col2, col3 = st.columns(3)
col1.metric("Mensagens geradas", len(data))
col2.metric("Microáreas ativas", data["microarea"].nunique())
col3.metric("ACS distintos", data["acs_nome"].nunique())

st.divider()

microareas = ["Todas"] + sorted(data["microarea"].unique().tolist())
micro_sel = st.selectbox("Filtrar por microárea", microareas)

if micro_sel != "Todas":
    data = data[data["microarea"] == micro_sel]

st.dataframe(data, use_container_width=True)
