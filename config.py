import streamlit as st

RDS_CONFIG = {
    "host": st.secrets["RDS"]["host"],
    "user": st.secrets["RDS"]["user"],
    "password": st.secrets["RDS"]["password"],
    "database": st.secrets["RDS"]["database"]
}
