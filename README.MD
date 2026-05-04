# Bio-Data App (Proyecto DwC)

## Nombres 

Este proyecto ha sido diseñado para facilitar la exploración y gestión de registros biológicos utilizando el estándar Darwin Core (DwC).

En este documento encontrarás los requisitos necesarios y las instrucciones paso a paso para poder ejecutar tanto la aplicación web interactiva como los análisis de datos.

## Requisitos previos

Asegúrate de tener instalado Python 3 en tu sistema. Se recomienda utilizar un entorno virtual para instalar las dependencias necesarias.

Si aún no tienes instaladas las librerías necesarias, puedes instalarlas ejecutando:
```bash
pip install streamlit jupyterlab
```
*(Si cuentas con un archivo `requirements.txt` en el proyecto, simplemente ejecuta `pip install -r requirements.txt`).*

## ¿Cómo ejecutar la aplicación de Streamlit?

La interfaz de usuario principal de esta aplicación está construida con **Streamlit**. El punto de entrada es el archivo `start.py`, ubicado dentro de la carpeta `code`.

Para ejecutar la aplicación, sigue estos pasos:

1. Abre una terminal o línea de comandos.
2. Navega hasta el directorio `code` de tu proyecto:
   ```bash
   cd code
   ```
3. Ejecuta el siguiente comando para iniciar el servidor de Streamlit:
   ```bash
   streamlit run start.py
   ```
4. Esto abrirá automáticamente una nueva pestaña en tu navegador web predeterminado (por lo general en `http://localhost:8501`) mostrando la página de Inicio de "Bio-Data".

## ¿Cómo ejecutar los Jupyter Notebooks?

El proyecto también hace uso de Jupyter Notebooks para la exploración, análisis y limpieza interactiva de los datos. Para usarlos:

1. Abre una terminal en la raíz del proyecto.
2. Inicia el servidor de Jupyter ejecutando:
   ```bash
   jupyter notebook
   ```
   *(También puedes utilizar `jupyter lab` si prefieres la interfaz moderna de JupyterLab).*
3. Esto abrirá el explorador de archivos de Jupyter en tu navegador web. Simplemente navega por las carpetas, haz clic en el archivo `.ipynb` que quieras visualizar y ejecuta las celdas de código presionando `Shift + Enter`.