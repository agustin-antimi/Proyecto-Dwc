import streamlit as st
import sys
from dataset_manager import DatasetManager as dm
import functions as fn
from ui import render_dataset_selector
import config

# importamos el selector
sys.path.append("src")

st.set_page_config(page_title="Gestion de Registros", layout="wide")

selected_dataset = render_dataset_selector()

# Ejercicio 5.a
st.subheader("Información de los Datasets Disponibles (Ej 5.A):")
fn.show_dataset_info(name_list, config.ROOTS)

### Tabla comparativa de todos los dataset
# Primero recolectamos los nombres de los datasets
name_list = []
for name in config.ROOTS.keys():
    if name != "logs":
        name_list.append(name)

st.subheader("Tabla comparativa de los datasets:")

st.markdown("A continuacion solo se mostraran los datrasets que no esten vacios")
# LLamamos a la funcion que hace la comparacion
fn.show_dataset_comparison(name_list, config.ROOTS)

opciones = name_list

seleccion = st.radio(label='Seleccione un Dataset',options=opciones)

dataset = dm(
    config.ROOTS[seleccion],
    config.ENCODINGS[seleccion],
    config.SEPARATORS[seleccion],
)

cols = dataset.read(fn.list_columns)

st.subheader("Las columnas del dataset son:")

for col in cols:
    st.write(f'* {col}')


st.subheader("Cantidad Total de Registros del Dataset:")

st.write(dataset.read(fn.amount_records))

st.subheader("Porcentaje de Registros Nulos por Columna del Dataset:")

st.write(dataset.read(fn.null_percentage))