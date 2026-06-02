import streamlit as st
import pandas as pd
import functions as fn
import sys
from src.functions import load_df
from ui import render_dataset_selector
from config import ENCODINGS, DATASET_COORDINATES


st.set_page_config(page_title="Búsqueda de Datos", layout="wide")

sys.path.append("src")

st.title("Ya Disponible :)")    

dataset_name = render_dataset_selector()

df = load_df(dataset_name)

st.header(f"Buscador - Dataset: {dataset_name}")

MAPEO = {
    "raw_iadiza_dataset": {"nombre_cientifico": "scientificName", "observador": "recordedBy",  "pais": "countryCode", "provincia": "stateProvince", "fecha": "eventDate"}, 
    "raw_inature_dataset": {"nombre_cientifico": "scientificName", "observador": "recordedBy",  "pais": "countryCode", "provincia": "stateProvince", "fecha": "eventDate"},
    "raw_xeno-canto_dataset": {"nombre_cientifico": "scientificName", "observador": "recordedBy",  "pais": "country", "provincia": "locality", "fecha": "eventDate"},
    "processed_iadiza_dataset": {"nombre_cientifico": "scientificName", "observador": "recordedBy",  "pais": "countryCode", "provincia": "stateProvince", "fecha": "eventDate"}, 
    "processed_inature_dataset": {"nombre_cientifico": "scientificName", "observador": "recordedBy",  "pais": "countryCode", "provincia": "stateProvince", "fecha": "eventDate"},
    "processed_xeno-canto_dataset": {"nombre_cientifico": "scientificName", "observador": "recordedBy",  "pais": "country", "provincia": "locality", "fecha": "eventDate"},
}

mapeo_actual = MAPEO[dataset_name]

# Hacemos una copia del df original para ir aplicando los filtros encima (Intersección)
df_filtrado = df.copy()

st.divider()

# ==========================================
# EJERCICIO 2.A: BÚSQUEDA LIBRE
# ==========================================
st.subheader("Búsqueda General (Ej 2.A)")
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


# ==========================================
# EJERCICIO 2.B: FILTROS ESPECÍFICOS
# ==========================================
st.subheader("Filtros Específicos (Ej 2.B)")

# Usamos columnas para que la interfaz quede prolija
f_col1, f_col2, f_col3 = st.columns(3)

with f_col1:
    # 1. Nombre Científico (Selector múltiple)
    col_nc = mapeo_actual["nombre_cientifico"]
    if col_nc in df.columns:
        opciones_nc = df[col_nc].dropna().unique()
        nc_seleccionados = st.multiselect("Nombre Científico:", options=opciones_nc)
        if nc_seleccionados:
            df_filtrado = df_filtrado.dropna(subset=[col_nc])
            df_filtrado = df_filtrado[df_filtrado[col_nc].isin(nc_seleccionados)]

    # 2. Observador (Texto libre)
    col_obs = mapeo_actual["observador"]
    if col_obs in df.columns:
        obs_ingresado = st.text_input("Observador (Búsqueda parcial):")
        if obs_ingresado:
            df_filtrado = df_filtrado.dropna(subset=[col_obs])
            df_filtrado = df_filtrado[
                df_filtrado[col_obs]
                .astype(str)
                .str.contains(obs_ingresado, case=False, na=False)
            ]

with f_col2:
    # 3. País (Selector múltiple)
    col_pais = mapeo_actual["pais"]
    if col_pais in df.columns:
        opciones_pais = df[col_pais].dropna().unique()
        pais_seleccionados = st.multiselect("País:", options=opciones_pais)
        if pais_seleccionados:
            df_filtrado = df_filtrado.dropna(subset=[col_pais])
            df_filtrado = df_filtrado[df_filtrado[col_pais].isin(pais_seleccionados)]

    # 4. Provincia (Selector múltiple)
    col_prov = mapeo_actual["provincia"]
    if col_prov in df.columns:
        opciones_prov = df[col_prov].dropna().unique()
        prov_seleccionados = st.multiselect("Provincia:", options=opciones_prov)
        if prov_seleccionados:
            df_filtrado = df_filtrado.dropna(subset=[col_prov])
            df_filtrado = df_filtrado[df_filtrado[col_prov].isin(prov_seleccionados)]

with f_col3:
    # 5. Rango de Búsqueda (Fechas)
    col_fecha = mapeo_actual["fecha"]
    if col_fecha in df.columns:
        try:
            # Convertimos a fechas ignorando errores para obtener los límites
            fechas_validas = pd.to_datetime(
                df[col_fecha], errors="coerce"
            ).dt.date.dropna()

            if not fechas_validas.empty:
                min_date = fechas_validas.min()
                max_date = fechas_validas.max()

                rango_fechas = st.date_input(
                    "Rango de Fechas:",
                    value=[],  # Arranca vacío
                    min_value=min_date,
                    max_value=max_date,
                )

                # Streamlit date_input devuelve una tupla de 2 fechas si seleccionaron ambas
                if len(rango_fechas) == 2:
                    fecha_inicio, fecha_fin = rango_fechas
                    df_filtrado = df_filtrado.dropna(subset=[col_fecha])

                    # Convertimos la columna del df filtrado a fechas para comparar
                    fechas_col = pd.to_datetime(
                        df_filtrado[col_fecha], errors="coerce"
                    ).dt.date

                    # Aplicamos el filtro usando máscara booleana
                    mascara = (fechas_col >= fecha_inicio) & (fechas_col <= fecha_fin)
                    df_filtrado = df_filtrado[mascara]
            else:
                st.info("No hay fechas válidas en el dataset para filtrar.")

        except Exception as e:
            st.warning(f"Error procesando fechas: {e}")
    else:
        # Requisito: "Si estos datos están disponibles... se debe bloquear esta búsqueda"
        st.info("Filtro de fechas bloqueado: no disponible en este dataset.")

st.divider()

# ==========================================
# RESULTADOS
# ==========================================
st.subheader(f"Resultados de la búsqueda ({len(df_filtrado)} registros)")

# Mostramos el dataframe resultante.
# Si el usuario no aplicó ningún filtro, verá el original.
# Si aplicó varios, verá la intersección de todos.
st.dataframe(df_filtrado, use_container_width=True)


# Descarga de archivo

csv = df_filtrado.to_csv(index=False).encode(ENCODINGS[dataset_name])

st.download_button(
    label="Descargar CSV filtrado",
    data=csv,
    file_name=f"bio_data_{dataset_name}.csv",
    mime="text/csv"
)

# Ejercicio 2e

st.divider()
st.subheader("Resumen estadístico del subconjunto filtrado")

if len(df_filtrado) == 0:
    st.info("No hay registros para resumir.")

else:

    col_nc    = mapeo_actual.get("nombre_cientifico")
    col_pais  = mapeo_actual.get("pais")
    col_prov  = mapeo_actual.get("provincia")
    col_obs   = mapeo_actual.get("observador")

    # Calculamos cada métrica solo si la columna existe en el df
    especies_unicas    = df_filtrado[col_nc].dropna().nunique()   if col_nc   in df_filtrado.columns else "N/A"
    paises_repr        = df_filtrado[col_pais].dropna().nunique() if col_pais in df_filtrado.columns else "N/A"
    provincias_repr    = df_filtrado[col_prov].dropna().nunique() if col_prov in df_filtrado.columns else "N/A"
    observadores_repr  = df_filtrado[col_obs].dropna().nunique()  if col_obs  in df_filtrado.columns else "N/A"

    m1, m2, m3, m4 = st.columns(4)
    m1.metric("Especies únicas",   especies_unicas)
    m2.metric("Países",            paises_repr)
    m3.metric("Provincias",        provincias_repr)
    m4.metric("Observadores",      observadores_repr)


#######################

st.divider()
st.subheader("Preparación de Datos para el Mapa (Ej 6.B)")

# 1. Como los nombres de los campos de latitud y longitud varían en los datasets, se recuperan de config los nombre de cada columna
# Se asignan a una variable cada columna para luego poder renombrar en el df_filtrado correctamente y poder evaluar por igual en los datasets
cols_coord = DATASET_COORDINATES[dataset_name]
col_id = cols_coord[0]
col_lat = cols_coord[1]
col_lon = cols_coord[2]

# 2. Estandarizamos los nombres temporalmente
df_para_validar = df_filtrado.rename(
    columns={col_lat: "decimalLatitude", col_lon: "decimalLongitude"}
)

# 3. Se pasa de dataframe al formato requerido por las funciones de validación desarrolladas (diccionario)
df_csv_simulado = df_para_validar.fillna("").astype(str)   #Este arreglo es porque Pandas cuando interpreta un vacío pone NaN, que difiere de lo requerido en csv
records_to_validate = df_csv_simulado.to_dict(orient="records")

# 4. Se aplican las funciones de validacion
invalid_lats = fn.latitude_validation(records_to_validate)
invalid_lons = fn.longitude_validation(records_to_validate)

# 5. Recolectamos los IDs inválidos
ids_invalidos = set()

for key, bad_records in invalid_lats.items():
    for r in bad_records:
        ids_invalidos.add(str(r[col_id]).strip())

for key, bad_records in invalid_lons.items():
    for r in bad_records:
        ids_invalidos.add(str(r[col_id]).strip())

# 6. Se guarda en df_map los registros que no estan incluidos en los registros que no cumplen alguna validacion
df_map = df_para_validar[
    ~df_para_validar[col_id].astype(str).str.strip().isin(ids_invalidos)
].copy()

# 7. Se informa el numero de registros excluidos
excluidos = len(df_filtrado) - len(df_map)

if excluidos > 0:
    st.warning(
        f"⚠️ Se excluyeron {excluidos} registros del mapa por poseer coordenadas inválidas o nulas."
    )
else:
    st.success("✅ Todos los registros filtrados poseen coordenadas válidas.")

# Mostramos el df resultante para verificar que esté listo
st.dataframe(df_map.head(100), use_container_width=True)

# Guardamos el df_map en session_state para que este disponible en la pagina del mapa
if not df_map.empty:
    # Usamos axis=0 para eliminar filas y pasamos una lista simple a subset
    st.session_state["df_map"] = df_map.dropna(axis=0, subset=['decimalLongitude', 'decimalLatitude']).copy()