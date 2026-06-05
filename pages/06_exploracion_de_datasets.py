import streamlit as st
import sys
from dataset_manager import DatasetManager as dm
import functions as fn
from ui import render_dataset_selector
import config
from pathlib import Path

st.set_page_config(page_title="Exploración de Datasets", layout="wide")
if "src" not in sys.path:
    sys.path.append("src")
selected_dataset = render_dataset_selector()

st.header("Exploración de Datasets")
# Recolectamos los nombres de los datasets
name_list = []
for name in config.ROOTS.keys():
    if name.startswith("raw_") or name.startswith("processed_"):
        name_list.append(name)


st.subheader("Información de los Datasets Disponibles (Ej 5.A):")
fn.show_dataset_info(name_list, config.ROOTS)
st.divider()
 
st.subheader("Seleccion de dataset")
opciones = name_list
seleccion = st.radio(label='Seleccione un Dataset',options=opciones)

# Instanciamos el DatasetManager con la opción elegida
dataset = dm(
    config.ROOTS[seleccion],
    config.ENCODINGS[seleccion],
    config.SEPARATORS[seleccion],
)

# Tabs que utilizaremos para mostrar la info
tab_columnas, tab_registros, tab_nulos = st.tabs([
    "Columnas del dataset", 
    "Cantidad total de registros", 
    "Porcentaje de registros nulos"
])

with tab_columnas:
    st.subheader("Las columnas del dataset son:")
    cols = dataset.read(fn.list_columns)
    st.dataframe(
        cols, 
        column_config={"value": "Nombre de la Columna"}, 
        use_container_width=True, 
        hide_index=True,
        height=200
    )

with tab_registros:
    st.subheader("Cantidad Total de Registros del Dataset:")
    st.write(dataset.read(fn.amount_records))

with tab_nulos:
    st.subheader("Porcentaje de Registros Nulos por Columna del Dataset:")
    with st.container(height=200):
        st.write(dataset.read(fn.null_percentage))

st.divider()

# Mostramos la tabla comparativa
st.subheader("Tabla comparativa de los datasets:")
st.markdown("A continuacion solo se mostraran los datrasets que no esten vacios")
# LLamamos a la funcion que hace la comparacion
fn.show_dataset_comparison(name_list, config.ROOTS)
st.divider()

# Documentacion del dataset
st.subheader("Documentación de Datasets")
docs_path = Path(__file__).parent.parent / "documentation"
md_files = sorted(docs_path.glob("*.md"))

# Seleccion de la documentacion
if md_files:
    seleccion_doc = st.selectbox(
        "Seleccioná el documento a visualizar:",
        options=md_files,
        format_func=lambda x: x.stem
    )

    with open(seleccion_doc, "r", encoding="utf-8") as f:
        contenido = f.read()
    st.markdown(contenido)
else:
    st.info("No se encontraron archivos de documentación.")