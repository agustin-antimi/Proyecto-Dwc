import streamlit as st
import sys

# importamos el selector
sys.path.append("src")
from ui import render_dataset_selector

st.set_page_config(page_title="Gestion de Registros", layout="wide")

selected_dataset = render_dataset_selector()

st.title(f"Gestion de Registros - {selected_dataset}")
