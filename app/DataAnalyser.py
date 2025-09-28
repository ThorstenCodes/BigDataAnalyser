import streamlit as st
import pandas as pd
import numpy as np
import altair as alt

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

# abscissa=df.columns
# ordinate=df.columns

# Selection_1= st.selectbox('Choose parameter represented on x-Axis:', abscissa, index=0)
# Selection_2= st.selectbox('Choose values for y-Axis:', ordinate, index=1)
# Group=st.selectbox('Choose a column to group samples (optional):', df.columns)



if df is not None:
    abscissa = df.columns
    ordinate = df.columns

    Selection_1 = st.selectbox('Choose parameter for x-Axis (e.g. Sample, Batch, Treatment):', abscissa, index=0)
    Selection_2 = st.selectbox('Choose values for y-Axis:', ordinate, index=1)
    Group = st.selectbox('Choose a column to group samples (optional):', [None] + list(df.columns))
    Plot_type = st.selectbox('Choose the plot you want to see:', ['Bar Plot', 'Stacked Bar Plot', 'Dot Plot', 'Heatmap'])


### maybe add a theme for color selection later

    def bar_with_points(df, x_col, y_col, group=None):
        if group:
            # Bar = mean of y_col per group
            bars = (
                alt.Chart(df)
                .mark_bar(opacity=1)
                .encode(
                    x=group,
                    y=alt.Y(y_col, aggregate="mean"),
                    color=group
                )
            )

            # Points = individual data per sample
            points = (
                alt.Chart(df)
                .mark_circle(size=size_var, opacity=op_var,fill="black", stroke="black", strokeWidth=0.5)
                .encode(
                    x=group,
                    y=y_col,
                    tooltip=[alt.Tooltip(y_col, format=".2f")]
                ).add_params(
                            op_var,
                            size_var
                                )
            )
            chart = bars + points
        else:
            # No grouping: just show individual values directly
            bars = (
                alt.Chart(df)
                .mark_bar(opacity=1, color="steelblue")
                .encode(
                    x=x_col,
                    y=y_col,
                    tooltip=df.columns.tolist()
                )
            )
            chart = bars

        return chart

slider_op = alt.binding_range(min=0, max=1, step=0.1, name='opacity:')
slider_size=alt.binding_range(min=0, max=100, step=1, name='size')
op_var = alt.param(value=1, bind=slider_op)
size_var = alt.param(value=100, bind=slider_size)

st.altair_chart(bar_with_points(df, Selection_1, Selection_2, Group),use_container_width=True)
