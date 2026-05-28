import streamlit as st
import config
from ui import render_dataset_selector
import sys
import functions as fn

sys.path.append("src")

# Configuracion inicial de la pagina de Streamlit
st.set_page_config(page_title="Estado del Sistema", layout="wide")
render_dataset_selector()


