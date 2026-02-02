import streamlit as st
import pandas as pd

def show_basic_plots(df):

    numeric_columns = df.select_dtypes(include=["number"]).columns

    if len(numeric_columns) == 0:
        st.warning("No numeric columns available for plotting.")
        return

    column = st.selectbox(
        "Select a numeric column:",
        numeric_columns
    )

    st.write(f"Histogram of **{column}**")
    st.bar_chart(df[column].value_counts().sort_index())
