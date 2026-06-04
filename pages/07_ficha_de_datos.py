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

# Recuperamos el DataFrame del session_state de forma segura para evitar KeyError
df_map = st.session_state.get("df_map", None)

if df_map is not None and not df_map.empty:
    st.dataframe(df_map.head(100), use_container_width=True)
    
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

        fn.add_markers_to_map(df_map, m, lat_col, lon_col, color_criterion,config.DATASET_COORDINATES[dataset_name][0])

        selected_point = st_folium(m, returned_objects=["last_object_clicked_tooltip"])

    # Todo lo que este dentro de 'with col_der' aparecera a la derecha
    with col_der:
        st.subheader("Informacion del punto")
        
        if selected_point and selected_point.get("last_object_clicked_tooltip"):
            tooltip_val = selected_point.get("last_object_clicked_tooltip")
            
            # 1. Recuperamos el nombre real de la columna ID para este dataset
            id_col_name = config.DATASET_COORDINATES[dataset_name][0]
            
            # 2. Filtramos la columna ID comparando texto contra texto de forma segura
            fila = df_map[df_map[id_col_name].astype(str).str.strip() == str(tooltip_val).strip()]
            
            if not fila.empty:
                st.dataframe(fila.T, use_container_width=True)
            else:
                st.warning(f"No se encontró el registro con ID {tooltip_val} en la tabla actual.")
        else:
            st.info("Haz click en un punto del mapa para ver su ficha de datos.")

else:
    st.markdown("No hay datos")