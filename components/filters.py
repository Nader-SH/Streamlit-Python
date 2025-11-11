import streamlit as st
import pandas as pd

def sidebar_filters(df: pd.DataFrame) -> pd.DataFrame:
    """Create sidebar filters and return filtered dataframe."""
    if df is None or df.empty:
        return df

    out = df.copy()

    if "date" in out.columns:
        try:
            min_date = out["date"].min()
            max_date = out["date"].max()
            start, end = st.sidebar.date_input("Date range", value=(min_date, max_date))
            if isinstance(start, tuple) or isinstance(start, list):
                start, end = start
            out = out[(out["date"] >= pd.to_datetime(start)) & (out["date"] <= pd.to_datetime(end))]
        except Exception:
            pass

    numeric_cols = out.select_dtypes(include="number").columns.tolist()
    if numeric_cols:
        selected = st.sidebar.multiselect("Show numeric columns", numeric_cols, default=numeric_cols)
        if selected:
            keep_cols = selected.copy()
            if "date" in out.columns:
                keep_cols = ["date"] + keep_cols
            out = out[keep_cols]

    return out
