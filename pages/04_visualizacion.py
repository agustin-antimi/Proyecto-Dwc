import streamlit as st
import sys 

# importamos el selector
sys.path.append("src")
from ui import render_dataset_selector

render_dataset_selector()

st.title("No disponible :(")