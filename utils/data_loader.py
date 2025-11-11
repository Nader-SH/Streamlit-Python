import os
import pandas as pd
import streamlit as st

@st.cache_data
def load_data(path: str) -> pd.DataFrame:
    """
    Load CSV safely. If file is missing, empty, or unreadable,
    return an empty DataFrame and show a message in the app.
    """
    if not os.path.exists(path):
        st.warning(f"Data file not found: {path}")
        return pd.DataFrame()

    try:
        if os.path.getsize(path) == 0:
            st.warning(f"Data file is empty: {path}")
            return pd.DataFrame()
    except OSError:
        pass

    try:
        df = pd.read_csv(path)
    except pd.errors.EmptyDataError:
        st.warning(f"No columns to parse from file: {path}")
        return pd.DataFrame()
    except pd.errors.ParserError as e:
        st.error(f"Parsing error reading {path}: {e}")
        return pd.DataFrame()
    except Exception as e:
        st.error(f"Unexpected error reading {path}: {e}")
        return pd.DataFrame()

    if df.empty:
        st.info(f"File loaded but no rows found: {path}")
    return df
