import streamlit as st
from ui import render_dataset_selector
st.set_page_config(page_title="Estado del Sistema", layout="wide")

render_dataset_selector()

# 1. Titulo de la aplicacion
st.title("🌿Bio-Data")

# 2. Proposito e importancia
st.header("Sobre la Aplicacion")
st.write(
    """
Esta aplicacion ha sido diseñada para facilitar la exploracion y gestion de registros biologicos. 
El analisis de datos de biodiversidad es fundamental para comprender la distribucion de las especies, 
evaluar el estado de los ecosistemas y tomar decisiones informadas sobre conservacion ambiental.
"""
)

# 3. Explicacion de Darwin Core
st.subheader("El Estandar Darwin Core")
st.write(
    """
Darwin Core (DwC) es un sistema de metadatos creado para facilitar el intercambio de informacion 
sobre diversidad biologica. 

* **¿Que es?**: Es un conjunto de terminos y definiciones que funcionan como un lenguaje comun para datos biologicos.
* **¿Para que se utiliza?**: Se usa para estandarizar registros de presencia de especies, 
nombres taxonomicos y datos geograficos. Esto permite que diferentes instituciones y cientificos 
puedan compartir sus hallazgos de forma integrada.
"""
)

# 4. Instrucciones de uso y navegacion
with st.expander("Instrucciones de uso"):
    st.markdown(
        """
    Puedes navegar por la aplicacion utilizando el menu en la barra lateral izquierda:
    
    * **Inicio (**: Seccion actual con informacion general y conceptos basicos.
    * **Estado del sistema**: Aqui podras ver las metricas actuales y el estado de la base de datos.
    * **Busqueda**: Herramienta para filtrar y localizar registros especificos.
    * **Visualizacion**: Graficos y mapas interactivos basados en los datos.
    * **Gestion de registros**: Funcionalidades para insertar, modificar o eliminar registros.
    * **Exploracion de Datasets**: Analisis detallado de cada datasets disponibles.
    """
    )
    st.info(
        "Para comenzar, selecciona la pagina 'Estado del sistema' en el menu lateral."
    )