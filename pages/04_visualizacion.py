import streamlit as st
import sys
import pandas as pd

# importamos el selector
sys.path.append("src")
from ui import render_dataset_selector
import functions as fn

selected_dataset = render_dataset_selector()

st.title("Visualización de Datos")

if selected_dataset:
    st.header(f"Cantidad de registros por año - {selected_dataset}")

    try:
        # Cargamos el dataframe utilizando la funcion ya existente
        df = fn.load_df(selected_dataset)

        if "eventDate" in df.columns:
            total_records = len(df)

            # Parseamos las fechas, convirtiendo errores o formatos inválidos a NaT
            parsed_dates = pd.to_datetime(df["eventDate"], errors="coerce", utc= True)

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
