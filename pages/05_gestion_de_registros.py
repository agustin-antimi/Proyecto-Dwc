import streamlit as st
import sys
from dataset_manager import DatasetManager as dm
from record_manager import Record
import functions as fn
from ui import render_dataset_selector
import config
from config import ROOTS, MAIN_FIELDS
import pandas as pd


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

# Creacion del as pestañas a utilizar:
tab_insertar_registro, tab_eliminacion_de_registros = st.tabs (["Insertar Registro","Eliminación de Registros"])

with tab_insertar_registro:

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
            #Se asigna como columna default la columna del id, extrayendo el id correspondiente a col_default en la lista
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

    st.subheader("Insertar nuevo registro")
    
    # Inicializar la variable en el estado de la sesion
    if "datos_transcritos" not in st.session_state:
        st.session_state.datos_transcritos = False

    show_form = False

    if selected_dataset.startswith("raw"):
        st.markdown("Un nuevo registro no puede ser insertado en un raw. Por favor clickear transcribir datos para generar el processed.")
        
        if st.button("Transcribir datos"):
            success = fn.transcript_dataset(selected_dataset, ROOTS)
            st.markdown(success)
            # Cambiar el estado a True cuando se hace clic
            st.session_state.datos_transcritos = True

        # Si ya se transcribio, habilitar el formulario
        if st.session_state.datos_transcritos:
            show_form = True
    else:
        # Si ya es un dataset processed, mostrar el formulario directamente
        show_form = True

    # Renderizar el formulario solo si show_form es True
    if show_form:
        with st.form("Nuevo Registro", clear_on_submit=False):
            st.write("### Completa los campos para los atributos principales:")

            input_data = {}

            for field in form_fields:
                input_data[field] = st.text_input(label=field)

            submitted = st.form_submit_button("Confirmar y Guardar")

            if submitted:
                nuevo_registro = Record(headers)
                nuevo_registro.add_values(input_data)
                registro_listo = dataset.read(fn.create_record, nuevo_registro, headers[0])

                errores = fn.validate_record_before_insert(registro_listo)

                if errores:
                    st.error("Error en la validacion de los datos. Revisa los siguientes campos:")
                    for error in errores:
                        st.warning(f"⚠️ {error}")
                else:
                    success = dataset.process(
                        fn.insert_record,
                        target_path=None,
                        id_column=id_col,
                        new_records_input=registro_listo,
                    )

                    if success:
                        st.success(f"✅ Registro insertado exitosamente en {selected_dataset}!")
                    else:
                        st.error("❌ Ocurrio un error interno al intentar guardar el registro.")


with tab_eliminacion_de_registros:
    st.subheader("Eliminación de Registros")

    # Cargamos el DataFrame usando load_df
    try:
        df = fn.load_df(selected_dataset)
        opciones_columnas = list(df.columns)
    except Exception as e:
        st.error(f"Error al cargar los datos para previsualización: {e}")
        opciones_columnas = []

    if opciones_columnas:
        # 1. Selección de modalidad
        modalidad = st.radio(
            "Seleccioná la modalidad de eliminación:",
            [
                "Por identificador único",
                "Por valor de columna (Atributo)",
                "Por condición matemática/lógica",
            ],
        )

        st.divider()
        records_to_delete = None  # Variable para guardar la vista previa
        args_borrado = (
            {}
        )  # Diccionario para pasar a DatasetManager

        # 2. Renderizado de inputs y filtrado del DF para la vista previa
        if modalidad == "Por identificador único":
            st.markdown("### Eliminar por ID")
            col_id = st.selectbox("Seleccione la columna de ID:", opciones_columnas)
            val_id = st.text_input("Ingrese el ID a eliminar:")

            if val_id:
                # Filtramos el DF para la vista previa
                records_to_delete = df[
                    df[col_id].astype(str).str.strip() == str(val_id).strip()
                ]
                # Preparamos los argumentos exactos que pide tu fn.delete_record_by_id
                args_borrado = {
                    "function": fn.delete_record_by_id,
                    "id_column": col_id,
                    "id_value": val_id,
                }

        elif modalidad == "Por valor de columna (Atributo)":
            st.markdown("### Eliminar por Atributo")
            col_attr = st.selectbox(
                "Seleccione la columna a evaluar:", opciones_columnas
            )
            val_attrs = st.text_input(
                "Ingrese valor/es (separados por coma si son varios):"
            )

            if val_attrs:
                # Armamos el set separando por comas y limpiando espacios
                set_valores = {v.strip() for v in val_attrs.split(",")}
                # Filtramos el DF con .isin()
                records_to_delete = df[
                    df[col_attr].astype(str).str.strip().isin(set_valores)
                ]
                args_borrado = {
                    "function": fn.delete_record_for_atribute,
                    "column": col_attr,
                    "atributes_to_delete": set_valores,
                }

        elif modalidad == "Por condición matemática/lógica":
            st.markdown("### Eliminar por Condición")
            col_cond = st.selectbox(
                "Seleccione la columna numérica a evaluar:", opciones_columnas
            )
            operador = st.selectbox(
                "Operador lógico:", ["==", "!=", ">", ">=", "<", "<="]
            )
            val_cond = st.text_input("Valor de referencia:")

            if val_cond:
                try:
                    # Arma la previsualizacion de valores a borrar si se selecciona eliminacion por comparacion de texto
                    if operador in ["==", "!="]:
                        if operador == "==":
                            records_to_delete = df[
                                df[col_cond].astype(str).str.strip()
                                == str(val_cond).strip()
                            ]
                        else:
                            records_to_delete = df[
                                df[col_cond].astype(str).str.strip()
                                != str(val_cond).strip()
                            ]
                    else:
                        # Arma la previsualizacion de valores a borrar si se selecciona eliminacion por comparacion con condiciones matematicas
                        s_num = pd.to_numeric(df[col_cond], errors="coerce")
                        val_num = float(val_cond)
                        if operador == ">":
                            records_to_delete = df[s_num > val_num]
                        elif operador == ">=":
                            records_to_delete = df[s_num >= val_num]
                        elif operador == "<":
                            records_to_delete = df[s_num < val_num]
                        elif operador == "<=":
                            records_to_delete = df[s_num <= val_num]

                    args_borrado = {
                        "function": fn.delete_record_by_condition,
                        "column": col_cond,
                        "condition": operador,
                        "value": val_cond,
                    }

                except ValueError:
                    st.warning(
                        "⚠️ Para usar operadores matemáticos, el valor ingresado debe ser un número válido."
                    )
                    records_to_delete = None

        # 3. Vista previa y ejecución tras confirmar
        if records_to_delete is not None:
            cantidad = len(records_to_delete)

            if cantidad > 0:
                st.error(f"⚠️ Atención: Se eliminarán **{cantidad}** registro(s).")
                st.write("**Vista previa de los registros afectados:**")
                st.dataframe(records_to_delete, use_container_width=True)

                st.markdown("---")

                confirmacion = st.checkbox(
                    "Confirmo explícitamente que revisé la vista previa y deseo eliminar estos registros."
                )

                if confirmacion:
                    if st.button(
                        "Confirmar y Eliminar Definitivamente", type="primary"
                    ):
                        # Extraemos la función a llamar del diccionario y usamos el resto como kwargs
                        # El método pop saca del diccionario la funcion y la pasa a la variable
                        func_to_call = args_borrado.pop("function")

                        success = dataset.process(
                            func_to_call, target_path=None, **args_borrado
                        )

                        if success:
                            st.success(
                                "✅ Los registros fueron eliminados del dataset original exitosamente."
                            )
                        else:
                            st.error(
                                "❌ Ocurrió un error interno al intentar modificar el archivo."
                            )
            else:
                st.info(
                    "No se encontraron registros en el dataset actual que coincidan con esta búsqueda."
                )
