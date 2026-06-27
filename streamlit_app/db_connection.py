import streamlit as st
import pymysql
import pandas as pd

def get_connection():
    return pymysql.connect(
        host=st.secrets["HOST"],
        port=int(st.secrets["PORT"]),
        user=st.secrets["USER"],
        password=st.secrets["PASSWORD"],
        database=st.secrets["DATABASE"],
        ssl={
            "ca": "streamlit_app/ca.pem"
        }
    )

def run_query(query):
    conn = get_connection()
    df = pd.read_sql(query, conn)
    conn.close()
    return df