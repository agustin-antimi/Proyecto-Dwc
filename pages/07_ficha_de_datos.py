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

        lat_col = config.DATASET_COORDINATES[dataset_name][1]
        lon_col = config.DATASET_COORDINATES[dataset_name][2]

        m = fn.create_map(df_map, lat_col, lon_col)

        fn.add_markers_to_map(df_map, m, lat_col, lon_col, color_criterion)

        selected_point = st_folium(m, returned_objects=["last_object_clicked"])

    # Todo lo que este dentro de 'with col_der' aparecera a la derecha
    with col_der:
        st.subheader("Informacion del punto")
        
        if selected_point and selected_point.get("last_object_clicked"):
        # Obtenemos las coordenadas clickeadas
            lat = selected_point["last_object_clicked"][config.DATASET_COORDINATES[dataset_name][1]]
            lng = selected_point["last_object_clicked"][config.DATASET_COORDINATES[dataset_name][2]]
            
            # Filtramos la fila exacta en base a las coordenadas
            fila = df_map[(df_map[lat_col] == lat) & (df_map[lon_col] == lng)]
            
            st.dataframe(fila, use_container_width=True)
        else:
             st.info("Haz click en el mapa")
    # Comprobamos que no sea None y que no este vacio

else:
    st.markdown("No hay datos")
