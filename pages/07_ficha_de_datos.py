import streamlit as st
import config
from ui import render_dataset_selector
import sys
import functions as fn
import pandas as pd
from streamlit_folium import st_folium

sys.path.append("src")

dataset_name = render_dataset_selector()

# Configuracion inicial de la pagina de Streamlit
st.set_page_config(page_title="Estado del Sistema", layout="wide")

# Recuperamos el DataFrame del session_state, si existe. Si no, mostramos un mensaje indicando que no hay datos disponibles.
df_map = st.session_state["df_map"]

st.dataframe(df_map.head(100), use_container_width=True)


# Comprobamos que no sea None y que no este vacio
if df_map is not None and not df_map.empty:

    color_criterion = st.selectbox(
        "Seleccione la columna para buscar:", options=df_map.columns
    )

    # Creamos el mapa
    m = fn.create_map(
        df_map,
        config.DATASET_COORDINATES[dataset_name][1],
        config.DATASET_COORDINATES[dataset_name][2],
    )

    # Agregamos los markers
    fn.add_markers_to_map(
        df_map,
        m,
        config.DATASET_COORDINATES[dataset_name][1],
        config.DATASET_COORDINATES[dataset_name][2],
        color_criterion
    )

    # Mostramos el mapa en Streamlit
    st_folium(m,returned_objects=[])

else:
    st.markdown("No hay datos")
