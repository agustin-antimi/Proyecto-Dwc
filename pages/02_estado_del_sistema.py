import streamlit as st
import os
import matplotlib.pyplot as plt
import pandas as pd
from config import ROOTS
import sys

# Importamos el selector de datasets
sys.path.append("src")
from ui import render_dataset_selector

# Configuracion inicial de la pagina de Streamlit
st.set_page_config(page_title="Estado del Sistema", layout="wide")
render_dataset_selector()

# Decorador para cachear los datos en memoria. Evita leer el CSV cada vez que tocas un filtro.
@st.cache_data
def leer_log_sistema(ruta):
    # Verifica si el archivo existe en la ruta especificada
    if os.path.exists(str(ruta)):
        # pd.read_csv es muchisimo mas rapido que el bucle for
        df = pd.read_csv(str(ruta), encoding="utf-8")
        
        # Parseamos la fecha una sola vez para facilitar el filtrado posterior
        if 'fecha_hora' in df.columns:
            # Convierte la columna a formato datetime
            df['fecha_hora'] = pd.to_datetime(df['fecha_hora'], errors='coerce')
            # Extrae solo la fecha (sin la hora) para facilitar agrupar por dia
            df['fecha'] = df['fecha_hora'].dt.date
            
        return df
    # Retorna un dataframe vacio si no existe el archivo
    return pd.DataFrame()

# Titulo principal de la aplicacion
st.header("Estado del sistema")

# Obtenemos la ruta del log desde la configuracion
ruta_log = ROOTS.get('logs')

# Validamos que la ruta este configurada y exista el archivo
if ruta_log and os.path.exists(str(ruta_log)):
    datos_log = leer_log_sistema(ruta_log)
    
    # Verificamos que el archivo tenga datos
    if not datos_log.empty:
        st.subheader("Filtros")
        # Creamos dos columnas para la seccion de filtros
        col1, col2 = st.columns(2)
        
        with col1:
            # Filtro por tipo de operacion (multiselect para elegir varios)
            opciones_tipo = ["INSERT", "UPDATE", "DELETE", "ERROR"]
            tipos_seleccionados = st.multiselect("Filtrar por tipo de operacion", opciones_tipo, default=opciones_tipo)
            
        with col2:
            # Filtro por rango de fechas (devuelve una lista con inicio y fin)
            rango_fechas = st.date_input("Filtrar por rango de fechas", [])

        # Hacemos una copia de los datos para no modificar la variable original en cache
        df_filtrado = datos_log.copy()
        
        # Aplicamos el filtro de tipos si el usuario selecciono alguno
        if tipos_seleccionados:
            mask_tipo = df_filtrado['tipo'].str.upper().isin(tipos_seleccionados)
            df_filtrado = df_filtrado[mask_tipo]
            
        # Aplicamos el filtro de fechas si el usuario selecciono inicio y fin
        if len(rango_fechas) == 2:
            mask_fecha = (df_filtrado['fecha'] >= rango_fechas[0]) & (df_filtrado['fecha'] <= rango_fechas[1])
            df_filtrado = df_filtrado[mask_fecha]

        st.subheader("Metricas resumidas")
        
        # value_counts es la forma mas eficiente de contar frecuencias en Pandas
        conteos = df_filtrado['tipo'].str.upper().value_counts()
        total_insert = conteos.get("INSERT", 0)
        total_update = conteos.get("UPDATE", 0)
        total_delete = conteos.get("DELETE", 0)
        total_error = conteos.get("ERROR", 0)

        # Dividimos la pantalla en 4 columnas para mostrar los KPI
        m1, m2, m3, m4 = st.columns(4)
        m1.metric("INSERT", total_insert)
        m2.metric("UPDATE", total_update)
        m3.metric("DELETE", total_delete)
        m4.metric("ERROR", total_error)

        st.subheader("Graficos")
        # Dos columnas para mostrar los graficos lado a lado
        col_graf_1, col_graf_2 = st.columns(2)

        with col_graf_1:
            st.markdown("**Distribucion de operaciones**")
            # Preparamos las etiquetas, valores y colores para el grafico de torta
            etiquetas = ["INSERT", "UPDATE", "DELETE", "ERROR"]
            valores = [total_insert, total_update, total_delete, total_error]
            colores_base = {'INSERT': '#4CAF50', 'UPDATE': '#2196F3', 'DELETE': '#FFC107', 'ERROR': '#F44336'}
            
            # Filtramos para no mostrar porciones de 0%
            etiquetas_grafico = [e for e, v in zip(etiquetas, valores) if v > 0]
            valores_grafico = [v for v in valores if v > 0]
            colores_grafico = [colores_base[e] for e in etiquetas_grafico]

            if valores_grafico:
                # Generamos el grafico de torta
                fig, ax = plt.subplots(figsize=(9, 4))
                ax.pie(valores_grafico, labels=etiquetas_grafico, colors=colores_grafico, autopct='%1.1f%%', startangle=90)
                ax.axis('equal') 
                st.pyplot(fig) # Renderiza el grafico en Streamlit
            else:
                st.info("No hay datos suficientes para generar el grafico.")

        with col_graf_2:
            st.markdown("**Operaciones a lo largo del tiempo**")
            if not df_filtrado.empty:
                df_agrupado = df_filtrado.groupby(["fecha", "tipo"]).size().unstack(fill_value=0)

                fig2, ax2 = plt.subplots(figsize=(8, 4))

                for tipo in df_agrupado.columns:
                    color = colores_base.get(tipo.upper(), '#000000')
                    ax2.fill_between(
                        df_agrupado.index,
                        df_agrupado[tipo],
                        alpha=0.4,
                        color=color,
                        label=tipo
                    )
                    # Línea encima del área para mejor legibilidad
                    ax2.plot(
                        df_agrupado.index,
                        df_agrupado[tipo],
                        color=color,
                        linewidth=1.5
                    )

                ax2.set_xlabel("Fecha")
                ax2.set_ylabel("Cantidad de operaciones")
                ax2.legend()
                ax2.grid(True, linestyle='--', alpha=0.5)
                plt.xticks(rotation=45)
                plt.tight_layout()

                st.pyplot(fig2)
            else:
                st.info("No hay datos para graficar.")       

        st.write("Operaciones realizadas:")
        # Eliminamos la columna 'fecha' auxiliar que creamos antes de mostrar la tabla
        columnas_mostrar = df_filtrado.drop(columns=['fecha'], errors='ignore')
        
        # Renderizamos la tabla de datos completa
        st.dataframe(
            columnas_mostrar,
            use_container_width=True,
            hide_index=True
        )
        
    else:
        st.info("El archivo de logs esta vacio.")
else:
    # Mostramos error si la ruta es invalida o el archivo no existe
    st.error("No se encontro el archivo de logs definido en ROOTS.")
    st.caption(f"Ruta buscada: {ruta_log}")

# Boton para refrescar los datos manualmente
if st.button("Actualizar"):
    # Limpia la cache antes de recargar para traer datos nuevos del disco
    st.cache_data.clear()
    st.rerun()