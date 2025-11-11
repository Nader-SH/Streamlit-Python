import importlib
import os

import requests
import pandas as pd
import streamlit as st


def _resolve_load_dotenv():
    spec = importlib.util.find_spec("dotenv")
    if spec is None:
        def _noop_load_dotenv(*args, **kwargs):
            return None
        return _noop_load_dotenv
    return importlib.import_module("dotenv").load_dotenv


load_dotenv = _resolve_load_dotenv()

load_dotenv()

@st.cache_data
def fetch_fake_store() -> pd.DataFrame:
    """
    Fetch products from FakeStoreAPI and return as pandas DataFrame.
    Returns empty DataFrame on error.
    """
    base_url = os.getenv("FAKE_STORE_API_URL")
    if base_url:
        url = base_url.rstrip("/") + "/products"
    try:
        resp = requests.get(url, timeout=10)
        resp.raise_for_status()
        data = resp.json()
        df = pd.json_normalize(data)
        return df
    except Exception as e:
        st.error(f"Error fetching FakeStore data: {e}")
        return pd.DataFrame()
