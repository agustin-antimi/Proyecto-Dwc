import streamlit as st
import config
from ui import render_dataset_selector
import sys
import functions as fn
import pandas as pd
from streamlit_folium import st_folium

st.set_page_config(page_title="Estado del Sistema", layout="wide")

sys.path.append("src")

dataset_name = render_dataset_selector()

# Configuracion inicial de la pagina de Streamlit

# Recuperamos el DataFrame del session_state, si existe. Si no, mostramos un mensaje indicando que no hay datos disponibles.
df_map = st.session_state["df_map"]

st.dataframe(df_map.head(100), use_container_width=True)

if df_map is not None and not df_map.empty:
    # Crea dos columnas: col_izq (65% del ancho) y col_der (35% del ancho)
    col_izq, col_der = st.columns([2, 1])

    # Todo lo que este dentro de 'with col_izq' aparecera a la izquierda
    with col_izq:
        st.subheader("Mapa")

        # Selector de la columna por la cual se van a colorear los puntos del mapa
        color_criterion = st.selectbox(
                "Seleccione la columna por la cual quiere que se coloreen los puntos:", options=df_map.columns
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

        # Mostramos el mapa en Streamlit, y nos lo guardamnos en la variable 'mapa_datos' para poder recuperar el punto clickeado
        selected_point = st_folium(m,returned_objects=["last_object_clicked"])

    # Todo lo que este dentro de 'with col_der' aparecera a la derecha
    with col_der:
        st.subheader("Informacion del punto")
        
        if selected_point and selected_point.get("last_object_clicked"):
             st.dataframe(selected_point["last_object_clicked"], use_container_width=True)
        else:
             st.info("Haz click en el mapa")
    # Comprobamos que no sea None y que no este vacio

else:
    st.markdown("No hay datos")
