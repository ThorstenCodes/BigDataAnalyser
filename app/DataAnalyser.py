import streamlit as st
import pandas as pd
import numpy as np

uploaded_file = st.file_uploader("Drag and drop your file here", type=["csv", "xlsx"])

@st.cache_data
def load_df(uploaded_file):
    if uploaded_file is not None:
        # Check file type using name attribute
        if uploaded_file.name.endswith(".csv"):
            df = pd.read_csv(uploaded_file)
            return df
        elif uploaded_file.name.endswith(".xlsx"):
            df = pd.read_excel(uploaded_file)
            return df
        else:
            return st.error("File is not in .csv or .xlsx format")
    return st.error("No file uploaded yet")

df=load_df(uploaded_file)

abscissa=df.columns
ordinate=df.columns

Selection_1= st.selectbox('Choose a column for x-Axis', abscissa, index=0)
Selection_2= st.selectbox('Choose a column for y-Axis', ordinate, index=1)




#### Standard output for ranking (testsample without choices, mean per sample, with replicates fusion and standard deviation, three points etc. )
