from datetime import datetime
import os
import streamlit as st
import streamlit.components.v1 as components

try:
    from google import genai
    GENAI_AVAILABLE = True
except ImportError:
    genai = None
    GENAI_AVAILABLE = False

GEMINI_MODEL = "gemini-3.5-flash-lite"

st.set_page_config(
    page_title="Cây cà-lem của 2 anh zai",
    page_icon="🍨",
    layout="wide",
)

# --- CSS ÉP TƯƠNG PHẢN RÕ RÀNG, ĐỒNG NHẤT KÍCH THƯỚC CARD ---
st.markdown(
    """
    <style>
        .stApp {
            background: #fff7f9 !important;
            color: #1f171a !important;
        }
        .stApp p, .stApp span, .stApp label, .stApp li, .stApp div[data-testid="stMarkdownContainer"] {
            color: #1f171a;
        }
        .stApp [data-testid="stMetricLabel"], .stApp [data-testid="stMetricValue"] {
            color: #1f171a !important;
        }
        .stApp .stTextInput input,
        .stApp .stTextArea textarea,
        .stApp .stNumberInput input,
        .stApp .stSelectbox div[data-baseweb="select"] > div {
            background-color: #ffffff !important;
            color: #1f171a !important;
            border: 1.5px solid #e5b8c5 !important;
