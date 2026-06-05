import streamlit as st
import sys
import config
sys.path.append("src")
from ui import render_dataset_selector

# Configuracion inicial de la app
st.set_page_config(page_title="Bio-Data App", page_icon="🌿", layout="centered")

pg = st.navigation([
    # Agregamos default=True a la pagina principal
    st.Page(config.ROOTS["page01_inicio"], title="Inicio", default=True), 
    st.Page(config.ROOTS["page02_estado_del_sistema"], title="Estado del sistema"), 
    st.Page(config.ROOTS["page03_busqueda"], title="Busqueda"), 
    st.Page(config.ROOTS["page04_visualizacion"], title="Visualizacion"), 
    st.Page(config.ROOTS["page05_gestion_de_registros"], title="Gestion de Registros"), 
    st.Page(config.ROOTS["page_06_exploracion_de_datasests"], title="Exploracion de Datasets"), 
    st.Page(config.ROOTS["page07_ficha_de_datos"], title="Ficha de Datos", visibility="hidden")
])

pg.run()