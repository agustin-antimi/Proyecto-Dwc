import streamlit as st
import sys
from dataset_manager import DatasetManager as dm
from record_manager import Record
import functions as fn
from ui import render_dataset_selector
import config
from config import ROOTS, MAIN_FIELDS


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

#########################################################################################
st.divider()

# Obtenemos las columnas del dataset
headers = dataset.read(fn.list_columns)

# Obtenemos la columna de id:
id_col = (
    "id"
    if "id" in headers
    else "occurrenceID" if "occurrenceID" in headers else headers[0]
)

# Recuperamos los campos que definimos como clasves para el dataset en análisis:
form_fields = MAIN_FIELDS[selected_dataset]



with st.form("Nuevo Registro", clear_on_submit=False):
    st.write("### Completá los campos para los atributos principales:")

    input_data = {}

    # Renderizamos inputs para cada columna
    for field in form_fields:
        # Se guarda en el diccionario previamente definido los campos y el valor que se carga
        input_data[field] = st.text_input(label=field)

    submitted = st.form_submit_button("Confirmar y Guardar")

    if submitted:
        # Se instancia el nuevo registro con los headers (columnas del dataset previamente recuperadas)
        nuevo_registro = Record(headers)
        # add_values, método de record_manager, actualiza las columnas usando el diccionario de inputs
        nuevo_registro.add_values(input_data)
        registro_listo = dataset.read(fn.create_record, nuevo_registro, headers[0])

        # Validar los datos reutilizando funciones de la primera etapa
        errores = fn.validate_record_before_insert(registro_listo)

        if errores:
            # Mostrar mensajes de error específicos
            st.error(
                "Error en la validación de los datos. Revisá los siguientes campos:"
            )
            for error in errores:
                st.warning(f"⚠️ {error}")
        else:
            # Al confirmar, invocar funciones de inserción
            success = dataset.process(
                fn.insert_record,
                target_path=None,
                id_column=id_col,
                new_records_input=registro_listo,
            )

            if success:
                st.success(
                    f"✅ ¡Registro insertado exitosamente en {selected_dataset}!"
                )
            else:
                st.error("❌ Ocurrió un error interno al intentar guardar el registro.")
