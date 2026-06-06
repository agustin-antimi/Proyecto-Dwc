import streamlit as st
import pandas as pd
import functions as fn
import sys
from src.functions import load_df
from ui import render_dataset_selector
import config

st.set_page_config(page_title="Búsqueda de Datos", layout="wide")
if "src" not in sys.path:
    sys.path.append("src")
dataset_name = render_dataset_selector()

df = load_df(dataset_name)

st.header(f"Buscador - Dataset: {dataset_name}")

mapeo_actual = config.MAPEO[dataset_name]

# Hacemos una copia del df original para ir aplicando los filtros encima (Intersección)
df_filtrado = df.copy()

st.divider()
# BÚSQUEDA LIBRE
st.subheader("Búsqueda General")
col1, col2 = st.columns(2)

with col1:
    # Selector de todas las columnas disponibles en el dataset
    columna_busqueda = st.selectbox(
        "Seleccione la columna para buscar:", options=df.columns
    )
with col2:
    # Ingreso de texto libre
    texto_busqueda = st.text_input("Ingrese el texto a buscar:")

if texto_busqueda:
    # Descartamos las filas donde esta columna esté vacía (Requisito)
    df_filtrado = df_filtrado.dropna(subset=[columna_busqueda])
    # Buscamos como subcadena y case-insensitive (Requisito)
    df_filtrado = df_filtrado[
        df_filtrado[columna_busqueda]
        .astype(str)
        .str.contains(texto_busqueda, case=False, na=False)
    ]

st.divider()

# FILTROS ESPECÍFICOS
st.subheader("Filtros Específicos")

# Usamos columnas para que la interfaz quede prolija
f_col1, f_col2, f_col3 = st.columns(3)

with f_col1:
    # Filtro de Nombre Científico
    col_nc = mapeo_actual.get("nombre_cientifico")
    df_filtrado = fn.apply_multiselect_filter(df_filtrado, col_nc, "Nombre Científico:")
    
    # Filtro de Observador
    col_obs = mapeo_actual.get("observador")
    df_filtrado = fn.apply_text_filter(df_filtrado, col_obs, "Observador (Búsqueda parcial):")

with f_col2:

    # Filtro de País
    col_pais = mapeo_actual.get("pais")
    df_filtrado = fn.apply_multiselect_filter(df_filtrado, col_pais, "País:")

    # Filtro de Provincia
    col_prov = mapeo_actual.get("provincia")
    df_filtrado = fn.apply_multiselect_filter(df_filtrado, col_prov, "Provincia:")

with f_col3:
    # 5. Rango de Búsqueda (Fechas)
    col_fecha = mapeo_actual.get("fecha")
    df_filtrado = fn.apply_filter_date_range(df_filtrado, col_fecha, "Rango de Fechas:")

st.divider()

# RESULTADOS
st.subheader(f"Resultados de la búsqueda ({len(df_filtrado)} registros)")

# Utilizamos el session_state para mostrar o no el boton de ir a la pagina de ficha de datos
if "mostrar_resultados" not in st.session_state:
    st.session_state["mostrar_resultados"] = False

if st.button("Mostrar resultados"):
    # Una vez filtrado df mostramos el boton para ir a ficha de datos
    st.session_state["mostrar_resultados"] = True

    # Agregams un bloque try except para manejar errores con grandes volúmenes de datos o problemas de renderizado
    st.dataframe(df_filtrado, use_container_width=True)
    # Descarga de archivo
    csv = df_filtrado.to_csv(index=False).encode(config.ENCODINGS[dataset_name])
    st.download_button(
        label="Descargar CSV filtrado",
        data=csv,
        file_name=f"bio_data_{dataset_name}.csv",
        mime="text/csv"
    )

    # Ejercicio 2e
    st.divider()
    st.subheader("Resumen estadístico del subconjunto filtrado")

    # Calculamos las métricas llamando a la lógica externa
    metricas = fn.calculate_statistical_summary(df_filtrado, mapeo_actual)

    if not metricas:
        st.info("No hay registros para resumir.")

    else:
        # Creamos las 4 columnas visuales en Streamlit
        m1, m2, m3, m4 = st.columns(4)
        m1.metric("Especies únicas", metricas["especies"])
        m2.metric("Países", metricas["paises"])
        m3.metric("Provincias", metricas["provincias"])
        m4.metric("Observadores", metricas["observadores"])

    st.divider()
    st.subheader("Preparación de Datos para el Mapa (Ej 6.B)")

    # 1. Como los nombres de los campos de latitud y longitud varían en los datasets, se recuperan de config los nombre de cada columna
    # Se asignan a una variable cada columna para luego poder renombrar en el df_filtrado correctamente y poder evaluar por igual en los datasets
    cols_coord = config.DATASET_COORDINATES[dataset_name]
    col_id = cols_coord[0]
    col_lat = cols_coord[1]
    col_lon = cols_coord[2]

    #Estandarizamos los nombres temporalmente
    df_para_validar = df_filtrado.rename(
        columns={col_lat: "decimalLatitude", col_lon: "decimalLongitude"}
    )

    # Se pasa de dataframe al formato requerido por las funciones de validación desarrolladas (diccionario)
    df_csv_simulado = df_para_validar.fillna("").astype(str)   #Este arreglo es porque Pandas cuando interpreta un vacío pone NaN, que difiere de lo requerido en csv
    records_to_validate = df_csv_simulado.to_dict(orient="records")

    # Se aplican las funciones de validacion
    invalid_lats = fn.latitude_validation(records_to_validate)
    invalid_lons = fn.longitude_validation(records_to_validate)

    # Recolectamos los IDs inválidos
    ids_invalidos = set()

    for key, bad_records in invalid_lats.items():
        for r in bad_records:
            ids_invalidos.add(str(r[col_id]).strip())

    for key, bad_records in invalid_lons.items():
        for r in bad_records:
            ids_invalidos.add(str(r[col_id]).strip())

    # Se guarda en df_map los registros que no estan incluidos en los registros que no cumplen alguna validacion
    df_map = df_para_validar[
        ~df_para_validar[col_id].astype(str).str.strip().isin(ids_invalidos)
    ].copy()

    # Se informa el numero de registros excluidos
    excluidos = len(df_filtrado) - len(df_map)

    if excluidos > 0:
        st.warning(
            f"Se excluyeron {excluidos} registros del mapa por poseer coordenadas inválidas o nulas."
        )
    else:
        st.success("Todos los registros filtrados poseen coordenadas válidas.")

    # Mostramos el df resultante para verificar que esté listo
    st.dataframe(df_map.head(100), use_container_width=True)

    # Guardamos el df_map en session_state para que este disponible en la pagina del mapa
    if not df_map.empty:
        # Usamos axis=0 para eliminar filas y pasamos una lista simple a subset
        st.session_state["df_map"] = df_map.dropna(axis=0, subset=['decimalLongitude', 'decimalLatitude']).copy()

# Utilizamos el session_state
if st.session_state.get("mostrar_resultados"):
    if st.button("Ir a ficha de datos"):
        st.switch_page(config.ROOTS["page07_ficha_de_datos"])