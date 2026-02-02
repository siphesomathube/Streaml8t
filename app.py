import streamlit as st
from app_profiler_menus import sidebar_menu
from app_profiler import run_app

st.set_page_config(
    page_title="Data Profiler App",
    layout="wide"
)

st.title("📊 Data Profiler App")
st.markdown("A simple Streamlit application for basic data exploration.")

menu_choice = sidebar_menu()
run_app(menu_choice)
