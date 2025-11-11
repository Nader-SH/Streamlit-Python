import streamlit as st
import pandas as pd
from utils.data_loader import load_data
from components.charts import show_chart, show_bar
from components.filters import sidebar_filters
from utils.fetch_fake_store import fetch_fake_store

products = fetch_fake_store()
if products is not None and not products.empty:
    st.success("Products fetched successfully.")
else:
    st.error("Failed to fetch products.")

st.set_page_config(page_title="My Streamlit Dashboard", page_icon="📊", layout="wide")

st.title("📈 Company Performance Dashboard")

if products is None or products.empty:
    st.warning("No data fetched. Use demo data or upload a CSV.")
    if st.button("Use demo sample data"):
        dates = pd.date_range(start="2025-01-01", periods=30, freq="D")
        products = pd.DataFrame({
            "date": dates,
            "value1": (100 + (pd.Series(range(30)).apply(lambda x: (x * 2) + (x % 5)*5))).values,
            "value2": (200 + (pd.Series(range(30)).apply(lambda x: (x * 3) - (x % 3)*4))).values
        })
        st.success("Demo data created.")
    else:
        st.stop()

if "date" in products.columns:
    try:
        products["date"] = pd.to_datetime(products["date"])
    except Exception:
        pass

with st.expander("Show raw data"):
    column_config = {}
    image_like_cols = {"image", "thumbnail", "image_url", "imageurl", "thumbnail_url"}
    for col in products.columns:
        if col.lower() in image_like_cols:
            column_config[col] = st.column_config.ImageColumn(col.replace("_", " ").title(), width="small")
    st.dataframe(products.head(200), column_config=column_config or None)

filtered_products = sidebar_filters(products)
col1, col2 = st.columns([2, 1])

with col1:
    show_chart(filtered_products)

with col2:
    show_bar(filtered_products)

st.markdown("---")
st.caption("Tips: upload your CSV with a 'date' column (optional) and one or more numeric columns. If no date column exists, index will be used for the x-axis.")
