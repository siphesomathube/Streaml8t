import streamlit as st
import pandas as pd
from app_plots import show_basic_plots

def run_app(menu_choice):

    if "data" not in st.session_state:
        st.session_state.data = None

    if menu_choice == "Home":
        st.subheader("Welcome")
        st.write(
            "This application allows users to upload a dataset, "
            "inspect its structure, and visualise basic statistics."
        )

    elif menu_choice == "Upload Data":
        st.subheader("Upload CSV File")

        uploaded_file = st.file_uploader(
            "Choose a CSV file",
            type=["csv"]
        )

        if uploaded_file is not None:
            df = pd.read_csv(uploaded_file)
            st.session_state.data = df

            st.success("File uploaded successfully!")
            st.dataframe(df.head())

    elif menu_choice == "Summary":
        st.subheader("Dataset Summary")

        if st.session_state.data is None:
            st.warning("Please upload a dataset first.")
        else:
            df = st.session_state.data

            st.write("**Shape of dataset:**", df.shape)
            st.write("**Columns:**")
            st.write(df.columns.tolist())

            st.write("**Statistical Summary:**")
            st.dataframe(df.describe())

    elif menu_choice == "Plots":
        st.subheader("Visualisation")

        if st.session_state.data is None:
            st.warning("Please upload a dataset first.")
        else:
            show_basic_plots(st.session_state.data)

