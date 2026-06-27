import pymysql
import pandas as pd

def get_connection():

    return pymysql.connect(
        host="localhost",
        user="root",
        password="Riyanshi@1009",
        database="food_management"
    )

def run_query(query):

    conn = get_connection()

    df = pd.read_sql(query, conn)

    conn.close()

    return df