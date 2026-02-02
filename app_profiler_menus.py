import streamlit as st

def sidebar_menu():
    st.sidebar.header("Navigation")

    menu = st.sidebar.radio(
        "Select a section:",
        ["Home", "Upload Data", "Summary", "Plots"]
    )

    return menu
