import streamlit as st
import sys
from dataset_manager import DatasetManager as dm
import functions as fn
from ui import render_dataset_selector
import config

# importamos el selector
sys.path.append("src")

st.set_page_config(page_title="Gestion de Registros", layout="wide")

selected_dataset = render_dataset_selector()

# Creamos una instancia del dataset para poder utilizarlo
dataset = dm(
    config.ROOTS[selected_dataset],
    config.ENCODINGS[selected_dataset],
    config.SEPARATORS[selected_dataset],
)

st.title(f"Gestion de Registros - {selected_dataset}")

# Busqueda de registro por id
st.subheader("Busqueda de registro por id:")

try:
    # Cargamos el dataframe utilizando la función ya existente que usa pandas
    df = fn.load_df(selected_dataset)

    # Permitimos al usuario confirmar o seleccionar la columna de ID (buscando 'id' u 'occurrenceID' por defecto)
    opciones_columnas = list(df.columns)
    
    col_default = (
        "id" if "id" in opciones_columnas
        else "occurrenceID" if "occurrenceID" in opciones_columnas
        else opciones_columnas[0]
    )

    id_column = st.selectbox(
        "Seleccione la columna correspondiente al ID:",
        opciones_columnas,
        index=opciones_columnas.index(col_default),
    )

    searching_id = st.text_input("Ingrese id a buscar:")

    if searching_id:
        # Filtramos convirtiendo a string para asegurar que la coincidencia funcione correctamente
        record = df[df[id_column].astype(str) == str(searching_id).strip()]

        if not record.empty:
            st.success("Registro encontrado exitosamente:")
            st.dataframe(record, use_container_width=True)
        else:
            st.warning(
                f"No se encontró ningún registro con el ID '{searching_id}' en la columna '{id_column}'."
            )
            
except Exception as e:
    st.error(f"Error al procesar el dataset: {e}")
