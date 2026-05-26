import streamlit as st
import sys
import pandas as pd
from src.dataset_manager import DatasetManager
from config import ROOTS, ENCODINGS, SEPARATORS

# importamos el selector
sys.path.append("src")
from ui import render_dataset_selector
import functions as fn

st.set_page_config(page_title="Visualización de Datos", layout="wide")

selected_dataset = render_dataset_selector()

st.title(f"Visualización de Datos - {selected_dataset}")

manager = DatasetManager(
    ROOTS[selected_dataset],
    encoding=ENCODINGS[selected_dataset],
    delimiter=SEPARATORS[selected_dataset],
)

st.divider()

# ==========================================
# EJERCICIO 3.A: Gráfico de Barras de Frecuencia
# ==========================================

MAPEO_VISUALIZACION = {
    "raw_iadiza_dataset": {"pais": "countryCode", "provincia": "stateProvince"},
    "raw_inature_dataset": {"pais": "countryCode", "provincia": "stateProvince"},
    "raw_xeno-canto_dataset": {"pais": "country", "provincia": "locality"},
    "processed_iadiza_dataset": {"pais": "countryCode", "provincia": "stateProvince"},
    "processed_inature_dataset": {"pais": "countryCode", "provincia": "stateProvince"},
    "processed_xeno-canto_dataset": {"pais": "country", "provincia": "locality"},
}

# Obtenemos las columnas a analizar según el dataset
cols_analisis = MAPEO_VISUALIZACION.get(selected_dataset, {})
col_pais = cols_analisis.get("pais")
col_provincia = cols_analisis.get("provincia")

# Intentamos obtener las frecuencias de países
frecuencias_pais = {}
if col_pais:
    try:
        frecuencias_pais = manager.read(fn.values_frequency, column=col_pais)
    except KeyError:
        st.warning(
            f"La columna {col_pais} no existe para calcular frecuencias de país."
        )

# 1. GRÁFICO DE PAÍSES
if frecuencias_pais and len(frecuencias_pais) > 1:
    st.write("**Registros por País:**")

    freq_ordenada = dict(
        sorted(frecuencias_pais.items(), key=lambda item: item[1], reverse=True)
    )
    df_chart = pd.DataFrame(list(freq_ordenada.items()), columns=["País", "Cantidad"])
    df_chart = df_chart.set_index("País")

    top_n = st.slider(
        "Seleccione cantidad de países a mostrar (Top N):",
        min_value=1,
        max_value=len(df_chart),
        value=min(5, len(df_chart)),
        key="slider_pais",
    )
    st.bar_chart(df_chart.head(top_n))

st.divider()  # Un divisor visual queda lindo acá

# 2. GRÁFICO DE PROVINCIAS
if col_provincia:
    st.write("**Registros por Provincia/Localidad:**")
    try:
        frecuencias_provincia = manager.read(fn.values_frequency, column=col_provincia)
        if frecuencias_provincia:
            frec_prov_limpia = {
                k: v for k, v in frecuencias_provincia.items() if k.strip()
            }

            # PASO 1: Ordenamos el diccionario de mayor a menor frecuencia
            freq_prov_ordenada = dict(
                sorted(frec_prov_limpia.items(), key=lambda item: item[1], reverse=True)
            )

            # PASO 2: Convertimos a DataFrame y pasamos "Provincia" al índice para las etiquetas del eje X
            df_prov_chart = pd.DataFrame(
                list(freq_prov_ordenada.items()), columns=["Provincia", "Cantidad"]
            )
            df_prov_chart = df_prov_chart.set_index("Provincia")

            if not df_prov_chart.empty:

                # PASO 3: Creamos el slider dinámico para las provincias
                top_n_prov = st.slider(
                    "Seleccione cantidad de provincias a mostrar (Top N):",
                    min_value=1,
                    max_value=len(df_prov_chart),
                    value=min(10, len(df_prov_chart)),  # Por defecto muestra hasta 10
                    key="slider_provincia",
                )

                # PASO 4: Recortamos los N más frecuentes y graficamos
                st.bar_chart(df_prov_chart.head(top_n_prov))
            else:
                st.info("No hay datos válidos de provincias para mostrar.")

    except KeyError:
        st.warning(
            f"La columna {col_provincia} no existe para calcular frecuencias de provincia."
        )

st.divider()

#Ejercicio 3.b
#######################################################################################################################################################
if selected_dataset:
    st.header(f"Cantidad de registros por año - {selected_dataset}")

    try:
        # Cargamos el dataframe utilizando la funcion ya existente
        df = fn.load_df(selected_dataset)

        if "eventDate" in df.columns:
            total_records = len(df)

            # Parseamos las fechas, convirtiendo errores o formatos inválidos a NaT
            parsed_dates = pd.to_datetime(df["eventDate"], errors="coerce", utc=True)

            # Contamos las fechas nulas o inválidas
            invalid_dates_count = parsed_dates.isna().sum()

            # Mostramos un mensaje según si hubo registros excluidos o no
            if invalid_dates_count > 0:
                st.success(
                    f"Se excluyeron {invalid_dates_count} registros con fechas nulas o en formato inconsistente (de un total de {total_records} registros)."
                )
            else:
                st.success(
                    f"Todos los {total_records} registros tienen fechas válidas."
                )

            # Extraemos el año solo de las fechas validas (no nulas)
            valid_years = parsed_dates.dropna().dt.year.astype(int)

            if not valid_years.empty:
                # Contamos frecuencias por año y ordenamos cronológicamente por el año (índice)
                records_per_year = valid_years.value_counts().sort_index()

                # Convertimos el índice (año) a string para que el gráfico no lo formatee con separadores de miles
                records_per_year.index = records_per_year.index.astype(str)

                # Mostramos el gráfico de líneas utilizando la funcionalidad nativa de Streamlit
                st.line_chart(records_per_year)
            else:
                st.info("No se encontraron fechas válidas para mostrar el gráfico.")
        else:
            st.error("El dataset seleccionado no contiene la columna 'eventDate'.")

    except Exception as e:
        st.error(f"Error al procesar el dataset: {e}")

st.divider()

# Ejercicio 3.C: 
st.subheader("Frecuencia de Valores Taxonómicos")

campo_taxonomico = st.selectbox(
    "Seleccioná el nivel taxonómico para graficar:",
    ["class", "order", "family"]
)

if campo_taxonomico in df.columns:
    df_grafico = (
        df[campo_taxonomico]
        .dropna()
        .value_counts()
        .rename_axis(campo_taxonomico)
        .rename("Total de Registros")
        .to_frame()
    )

    st.bar_chart(df_grafico)

    with st.expander("Ver tabla de datos del gráfico"):
        st.dataframe(df_grafico)
else:
    st.warning(f"La columna '{campo_taxonomico}' no está disponible en este dataset.")

st.divider()
#######################################################################################################################################################

# ==========================================
# EJERCICIO 3.D: Porcentaje de registros NO NULOS
# ==========================================
st.subheader("Completitud de Columnas (Ej 3.D)")
st.write("Porcentaje de registros NO nulos por columna, ordenado de mayor a menor.")

# 1. Calculamos el porcentaje de NULOS
porcentaje_nulos = manager.read(fn.null_percentage)

if porcentaje_nulos:
    # 2. Convertimos Nulos a NO Nulos (Completitud)
    porcentaje_completitud = {col: 100 - pct for col, pct in porcentaje_nulos.items()}

    # 3. Ordenamos de mayor a menor completitud
    completitud_ordenada = dict(
        sorted(porcentaje_completitud.items(), key=lambda item: item[1], reverse=True)
    )

    # 4. Creamos el DataFrame para graficar
    df_completitud = pd.DataFrame(
        list(completitud_ordenada.items()), columns=["Columna", "Porcentaje NO Nulos"]
    )
    df_completitud = df_completitud.set_index("Columna")

    # 5. Dibujamos el gráfico de barras horizontales
    try:
        import plotly.express as px

        fig = px.bar(
            df_completitud,
            x="Porcentaje NO Nulos",
            y=df_completitud.index,
            orientation="h",
            title="Completitud de Columnas",
        )
        fig.update_layout(yaxis={"categoryorder": "total ascending"})
        st.plotly_chart(fig, use_container_width=True)
    except ImportError:
        st.warning(
            "Instala 'plotly' (pip install plotly) para ver el gráfico de barras horizontales correctamente, o usa st.bar_chart() para barras verticales."
        )

# Cuadro comparativo de datasetes

st.subheader("Comparacion de archivos procesados:")

# Paths de los datasets
PROCESSED_DATASETS = [
    "processed_iadiza_dataset",
    "processed_xeno-canto_dataset",
    "processed_inature_dataset",
]

fn.show_dataset_comparison(PROCESSED_DATASETS, ROOTS)