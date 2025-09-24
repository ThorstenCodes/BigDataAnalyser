import streamlit as st
import pandas as pd
import numpy as np

uploaded_file = st.file_uploader("Drag and drop your file here", type=["csv", "xlsx"])

if uploaded_file is not None:
    # Check file type using name attribute
    if uploaded_file.name.endswith(".csv"):
        df = pd.read_csv(uploaded_file)
        st.write(df)
    elif uploaded_file.name.endswith(".xlsx"):
        df = pd.read_excel(uploaded_file)
        st.write(df)
    else:
        st.error("File is not in .csv or .xlsx format")
