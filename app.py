import streamlit as st

st.title("AI Gmail Assistant")

client_id = st.secrets["gmail"]["client_id"]

st.success("Secrets loaded successfully")

st.write(client_id)
