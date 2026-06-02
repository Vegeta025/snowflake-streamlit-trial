import streamlit as st
import pandas as pd
import snowflake.connector

conn = snowflake.connector.connect(
    account=st.secrets["snowflake"]["account"],
    user=st.secrets["snowflake"]["user"],
    password=st.secrets["snowflake"]["password"],
    warehouse=st.secrets["snowflake"]["warehouse"],
    database=st.secrets["snowflake"]["database"],
    schema=st.secrets["snowflake"]["schema"]
)

st.title("Snowflake Dashboard")

query = """
 SELECT 
    (SELECT MIN(TRY_TO_TIMESTAMP(ORDER_DATE)) FROM D2C_DB.D2C_SCHEMA.UC_SO_HISTORICAL) AS MIN_HIST,      --7
    (SELECT MAX(TRY_TO_TIMESTAMP(ORDER_DATE)) FROM D2C_DB.D2C_SCHEMA.UC_SO_HISTORICAL) AS MAX_HIST,
    (SELECT MAX(TRY_TO_TIMESTAMP(ORDER_DATE)) FROM D2C_DB.D2C_SCHEMA.UC_SO_TEMP) AS MAX_TEMP;
"""

df = pd.read_sql(query, conn)

st.dataframe(df)

conn.close()