import streamlit as st
from utils.data_loader import load_data
from components.charts import show_chart

st.set_page_config(
    page_title="My Streamlit Dashboard",
    page_icon="📊",
    layout="wide"
)

st.title("📈 Company Performance Dashboard")

data = load_data("data/sample.csv")
st.dataframe(data)

show_chart(data)