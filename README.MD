# Bio-Data App (Proyecto DwC)

## Nombres 

* Agustin Massaccesi 018705/8
* Antimi Agustin 17816/1
* Ramiro Morales Russo 018976/1


Este proyecto ha sido diseñado para facilitar la exploración y gestión de registros biológicos utilizando el estándar Darwin Core (DwC).

En este documento encontrarás los requisitos necesarios y las instrucciones paso a paso para poder ejecutar tanto la aplicación web interactiva como los análisis de datos.

## Requisitos previos

Asegúrate de tener instalado Python 3 en tu sistema. Se recomienda utilizar un entorno virtual para instalar las dependencias necesarias.

## ¿Cómo crear un entorno virtual?

1- Abrir la terminal y ubicarse en la carpeta donde se alojará el proyecto

2- Crear el entorno virtual usando el comando:

```
python -m venv mi_entorno
```
(Si no funciona este comando usar python3 en lugar de python)

3- Activar el entorno:
```
mi_entorno\Scripts\activate
```

## ¿Cómo instalar dependencias?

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

El proyecto también hace uso de Jupyter Notebooks para la exploración, análisis y limpieza interactiva de los datos. 

Como ejecutar el código de los ejercicios:

1. Abre una terminal en la raíz del proyecto.
2. Inicia el servidor de Jupyter ejecutando:
   ```bash
   jupyter notebook
   ```
   *(También puedes utilizar `jupyter lab` si prefieres la interfaz moderna de JupyterLab).*
3. Esto abrirá el explorador de archivos de Jupyter en tu navegador web. Simplemente navega por las carpetas, haz clic en el archivo `.ipynb` que quieras visualizar y ejecuta las celdas de código presionando `Shift + Enter`.

Aclaración:
   Podemos utilizar esta herramienta (jupyter lab) desde el IDE, por ejemplo en Visual Studio Code que posee integración:

   Si el archivo posee extensión ipynb será formato notebook.

Ejemplo de como ejecutar un notebook (01_lectura_dataset):

Paso 1:
* Seleccionamos el notebook que vayamos a ejecutar

Paso 2:
* Seleccionar la opción "Run All"

Paso 3: 
* Se ejecutarán los bloques de código que se dividieron según las distintas consignas solicitadas.

Aclaración:
"En caso que no se entienda o no se conozca como utilizar una función, colocar el mouse sobre la misma y se pordrá visualizar su docstring en el que se explica el uso de la misma"