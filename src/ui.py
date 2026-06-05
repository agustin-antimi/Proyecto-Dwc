# utils/ui.py
import streamlit as st
import functions as fn
from dataset_manager import DatasetManager
from config import ROOTS

# Filtramos para que solo se puedan seleccionar los datasetes
options = [k for k in ROOTS.keys() if k.startswith("raw") or k.startswith("processed")]

def show_info(dataset_selected: DatasetManager, selected: str) -> None:
    """Esta funcion renderiza informacion del dataset seleccionado"""
    # Muestra la cantidad de registros
    st.markdown(
        f"Cantidad de registros del dataset: {dataset_selected.read(fn.amount_records)}"
    )
    # Muestra la  hora de seleccion
    st.markdown(f"Hora de seleccion: {st.session_state['selection_time']}.")
    # Muestra la ruta
    st.caption(f"`{ROOTS[selected]}`")

def render_dataset_selector():
    """Selector de dataset en el sidebar"""
    with st.sidebar:
        st.markdown("### Dataset activo")

        # Calculamos el índice a seleccionar basado en el último dataset guardado
        ultimo_dataset = st.session_state.get("last_selected_dataset", options[0])
        try:
            indice_actual = options.index(ultimo_dataset)
        except ValueError:
            indice_actual = 0

        # Mostramos un selectbox con los distintos datasetes
        selected = st.selectbox(
            label="Elegir dataset",
            options=options,
            index=indice_actual,
            key="selected_dataset_widget",
        )

        # Guarda la hora solo cuando cambia el dataset, utilizando el session state
        last = st.session_state.get("last_selected_dataset")
        if last != selected:
            st.session_state["selection_time"] = fn.current_date_time()
            st.session_state["last_selected_dataset"] = selected

        # mostramos la informacion del dataset
        dataset_selected = DatasetManager(ROOTS[selected])
        show_info(dataset_selected, selected)

    return selected