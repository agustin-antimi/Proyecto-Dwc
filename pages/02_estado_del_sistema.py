import streamlit as st
import csv
import os
from config import ROOTS
import sys

# importamos el selector
sys.path.append("src")
from ui import render_dataset_selector

render_dataset_selector()

st.set_page_config(page_title="Estado del Sistema", layout="wide")

def leer_log_sistema(ruta):
    filas = []
    # Convertimos la ruta a string
    if os.path.exists(str(ruta)):
        
        with open(str(ruta), mode="r", encoding="utf-8") as archivo:
            lector = csv.DictReader(archivo)
        
            for registro in lector:
                filas.append(registro)
    
    return filas

st.header("8.C Pagina 2 — Estado del sistema (P2)")

# Accedemos a la ruta usando la clave 'logs' del diccionario
ruta_log = ROOTS.get('logs')

if ruta_log and os.path.exists(str(ruta_log)):
    datos_log = leer_log_sistema(ruta_log)
    
    if datos_log:
        st.write("Operaciones realizadas:")
        
        st.dataframe(
            datos_log,
            use_container_width=True,
            hide_index=True
        )
    
    else:
        st.info("El archivo de logs esta vacio.")
else:
    st.error("No se encontro el archivo de logs definido en ROOTS.")
    st.caption(f"Ruta buscada: {ruta_log}")

if st.button("Actualizar"):
    st.rerun()