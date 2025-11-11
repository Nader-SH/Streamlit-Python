import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt

def _get_numeric_columns(df: pd.DataFrame):
    return df.select_dtypes(include="number").columns.tolist()

def show_chart(df: pd.DataFrame):
    """Primary line chart for a selected numeric column."""
    if df is None or df.empty:
        st.info("No data to plot.")
        return

    numeric_cols = _get_numeric_columns(df)
    if not numeric_cols:
        st.info("No numeric columns found to plot.")
        return

    x_axis = "date" if "date" in df.columns else None

    col = st.selectbox("Select numeric column for line chart", numeric_cols, key="line_col")
    fig, ax = plt.subplots(figsize=(8, 4))

    if x_axis and x_axis in df.columns:
        ax.plot(df[x_axis], df[col], marker="o", linestyle="-")
        ax.set_xlabel(x_axis)
    else:
        ax.plot(df[col].values, marker="o", linestyle="-")
        ax.set_xlabel("Index")

    ax.set_ylabel(col)
    ax.set_title(f"{col} — Trend")
    ax.grid(True, linestyle="--", alpha=0.6)
    st.pyplot(fig)

def show_bar(df: pd.DataFrame, top_n: int = 5):
    """Show top-N summary bar chart (by mean) for numeric columns."""
    if df is None or df.empty:
        st.info("No data to show.")
        return

    numeric_cols = _get_numeric_columns(df)
    if not numeric_cols:
        st.info("No numeric columns found.")
        return

    means = df[numeric_cols].mean().sort_values(ascending=False).head(top_n)
    fig, ax = plt.subplots(figsize=(4, 3))
    means.plot(kind="bar", ax=ax)
    ax.set_title(f"Top {len(means)} metrics (by mean)")
    ax.grid(axis="y", linestyle="--", alpha=0.5)
    st.pyplot(fig)
