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
# df_map = st.session_state["df_map"]

# st.dataframe(df_map.head(100), use_container_width=True)
### prueba
df_map = pd.read_csv(
    config.ROOTS["raw_inature_dataset"],
    encoding=config.ENCODINGS["raw_inature_dataset"],
    sep=config.SEPARATORS["raw_inature_dataset"],
)

df_map = df_map[
    [
        config.DATASET_COORDINATES[dataset_name][1],
        config.DATASET_COORDINATES[dataset_name][2],
    ]
].head(50)
####

# Comprobamos que no sea None y que no este vacio
if df_map is not None and not df_map.empty:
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
        "kingdom"
    )

    # Mostramos el mapa en Streamlit
    st_folium(m)

else:
    st.markdown("No hay datos")
