import csv
from collections import Counter
import random
from datetime import datetime
from enum import Enum
import shutil
from src.valid_operations import OperationType
from typing import Any
from src.dataset_manager import DatasetManager
from src.record_manager import Record
from config import ROOTS, LOG_HEADER, ENCODINGS, SEPARATORS
import pandas as pd
from pathlib import Path
import streamlit as st
from typing import Dict, Any, Optional, List
import folium
import requests
import matplotlib.pyplot as plt
import matplotlib.colors as mcolors
import numpy as np
import shutil


### 1.  Lectura del dataset
def open_dataset(records: csv.DictReader) -> None:
    """
    Esta funcion abre el archivo e imprime las primeras 10 filas del dataset
    """
    header = records.fieldnames
    print(header)

    # Limitamos la impresion unicamente a los primeros 10 registros
    for i, line in enumerate(records):
        if i == 10:
            break

        print(line)


def list_columns(records: csv.DictReader) -> list:
    """
    Esta funcion devuelve uns lista completa de columnas del dataset
    """
    return records.fieldnames


def index_columns(records: csv.DictReader) -> dict:
    """
    Esta funcion devuelve el indice de cada columna
    """
    indices = {}
    for i, col in enumerate(records.fieldnames):
        indices[col] = i

    return indices


def amount_records(records: csv.DictReader) -> int:
    """
    Esta funcion devuelve la cantidad total de registros del dataset
    """
    # Saltamos el primer registro para no sumar la cabecera
    next(records)

    return sum(1 for _ in records)


def null_records(records: csv.DictReader) -> list:
    """
    Esta funcion devuelve una lista con las columnas que tienen al menos un registro nulo
    """
    null_columns = set()
    for line in records:
        # Se actualiza el conjunto con las columnas que posean valores vacios en la iteracion actual
        null_columns.update(col for col, value in line.items() if value == "")

    return list(null_columns)


def null_percentage(records: csv.DictReader) -> dict:
    """
    Esta funcion devuelve el porcentaje de registros nulos que tiene cada columna
    """
    # Inicializamos los contadores de nulos para cada columna en 0
    null_columns = {col: 0 for col in records.fieldnames}

    # Iteracion sobre los registros
    total_records = 0
    for line in records:
        total_records += 1

        # Iteracion sobre cada registro individual
        for col, value in line.items():
            # Sumamos 1 al contador si el valor es un string vacio
            null_columns[col] += 1 if value == "" else 0

    if total_records == 0:
        return {}

    # Calculamos el porcentaje por columna: (nulos / total) * 100
    return {col: (null_columns[col] / total_records) * 100 for col in null_columns}


def count_distinct_values(records: csv.DictReader, column: str) -> int:
    """
    Recibe el iterador y una columna.
    Reorna la cantiadad de vaores distintos de una columna.
    """
    # Se verifica que existan datos y que la columna exista en la cabecera
    if records.fieldnames is None or column not in records.fieldnames:
        print("O bien la columna no existe en el dataset, o el mismo esta vacio")

        return 0

    # Se realiza un set comprehension para eliminar duplicados: retorna para cada fila el valor en la columna si encuentra la misma
    valores_unicos = {fila[column] for fila in records if column in fila}

    return len(valores_unicos)


def values_frequency(records: csv.DictReader, column: str) -> dict:
    """
    Recibe el iterador y una columna.
    Retorna la cantiad de veces que aparece cada valor en dicha columna.
    """
    if records.fieldnames is None:
        raise ValueError("El archivo CSV no tiene encabezados definidos.")
    if column not in records.fieldnames:
        raise KeyError(f"La columna '{column}' no se encontró. Columnas disponibles: {records.fieldnames}")

    # Se utiliza Counter para contabilizar la cantidad de veces que aparece cada valor en la columna:
    frecuencias = Counter(fila[column] for fila in records if column in fila)

    return dict(frecuencias)


def column_type_stats(records: csv.DictReader, column: str, type_column: str):
    """
    Analiza una columna según su tipo:
    - numeric: min, max, promedio
    - coordinate: min, max
    - text: longitud mínima y máxima
    """
    column_values = []

    for line in records:
        value = line[column].strip()

        if value != "":
            column_values.append(value)

    if not column_values:
        return f"La columna '{column}' no tiene valores no nulos"

    if type_column == "numeric":
        numeric_values = []

        for value in column_values:
            try:
                numeric_values.append(float(value))
            except ValueError:
                pass

        if not numeric_values:
            return f"La columna '{column}' no tiene valores numéricos válidos"

        return {
            "min": min(numeric_values),
            "max": max(numeric_values),
            "avg": sum(numeric_values) / len(numeric_values),
        }

    if type_column == "coordinate":
        coordinate_values = []

        for value in column_values:
            try:
                coordinate_values.append(float(value))
            except ValueError:
                pass

        if not coordinate_values:
            return f"La columna '{column}' no tiene coordenadas válidas"

        return {"min": min(coordinate_values), "max": max(coordinate_values)}

    if type_column == "text":
        text_lengths = []

        for value in column_values:
            text_lengths.append(len(value))

        return {"min_length": min(text_lengths), "max_length": max(text_lengths)}

    return "Tipo inválido"


def completely_null_columns(records: csv.DictReader) -> list:
    """
    Esta funcion devuelve una lista con las columnas cuyo contenido
    es completamente nulo en todos los registros.
    """
    percentages = null_percentage(records)

    null_columns = []
    for col, percentage in percentages.items():
        if percentage == 100:
            null_columns.append(col)

    return null_columns


### 2. validacion y calidad de datos
def longitud_latitude_cordinates_validation(records: Any) -> tuple:
    """
    Verifica que la longitud y latitud se encuentren en un rango de valores correctos.
    Evalúa tanto 'decimalLatitude'/'latitudeDecimal' como 'decimalLongitude'/'longitudeDecimal'.
    Retorna: (cantidad_invalidos, listado_incorrectos).
    """
    cantidad = 0
    registros_invalidos = []

    #Identificamos los encabezados disponibles
    fieldnames = []
    if hasattr(records, "fieldnames") and records.fieldnames:
        fieldnames = records.fieldnames
    elif isinstance(records, list) and len(records) > 0:
        fieldnames = list(records[0].keys())

    
    # Nombres posibles para Latitud y Longitud
    nombres_lat = ["decimalLatitude", "latitudeDecimal"]
    nombres_lon = ["decimalLongitude", "longitudeDecimal"]

    # Detectamos qué nombre de columna está presente en este dataset específico
    col_lat = next((c for c in nombres_lat if c in fieldnames), None)
    col_lon = next((c for c in nombres_lon if c in fieldnames), None)

    # Si falta alguna de las dos columnas necesarias, no podemos validar rangos
    if not col_lat or not col_lon:
        return (0, [])

    #Procesamiento de registros
    for record in records:
        try:
            # Obtenemos los valores usando las claves detectadas dinámicamente
            val_lat = record.get(col_lat)
            val_lon = record.get(col_lon)

            # Intentamos la conversión a número]
            lat = float(val_lat)
            lon = float(val_lon)

            # Verificamos los rangos: Latitud [-90, 90] y Longitud [-180, 180]
            if not (-90 <= lat <= 90) or not (-180 <= lon <= 180):
                registros_invalidos.append(record)
                cantidad += 1

        except (ValueError, TypeError):
            # Si no se puede convertir a número, se considera registro inválido
            registros_invalidos.append(record)
            cantidad += 1

    return (cantidad, registros_invalidos)


def is_valid_coord(val):
    """
    Funcion auxiliar que decide si un valor es numerico
    """
    if val is None:
        return False
    try:
        float(val)
        return True
    except ValueError:
        return False


def cordinates_validation(records: Any) -> list:
    """
    Esta funcion detecta registros donde exista decimalLatitude pero no
    decimalLongitude y exista decimalLongitude pero no decimalLatitude.
    Retorna la lista de los registros que no cumplan esa condicion
    """
    # Lista donde se alamcenan los registros incompletos.
    incomplete_records = []

    for record in records:
        lat_raw = record.get("decimalLatitude")
        lon_raw = record.get("decimalLongitude")

        lat_str = str(lat_raw).strip().lower()
        lon_str = str(lon_raw).strip().lower()

        lat_missing = lat_str in ("", "nan", "none")
        lon_missing = lon_str in ("", "nan", "none")

        # Si existe latitud pero no longitud (o viceversa), el par esta incompleto
        if lat_missing or lon_missing:
            incomplete_records.append(record)

    return incomplete_records


def dates_validation(records: Any, date_columns: list) -> list:
    """
    Esta funcion detecta registros donde alguno de los campos de fecha indicados:
    - tenga formato invalido
    - no pueda interpretarse como fecha
    - sea posterior al año actual
    Retorna la lista de los registros que no cumplan esa condicion.
    """
    if isinstance(date_columns,str):
        date_columns = [date_columns]
    
    incorrect_records = []
    current_year = datetime.now().year

    # Iteracion sobre registros
    for record in records:
        invalid_record = False
        # Iteracion sobre columnas del registro
        for column in date_columns:
            if column in record:
                date_str = record.get(column)

                try:
                    # Convertimos el el str de date a un Date type
                    date = datetime.fromisoformat(str(date_str).strip())
                    # Verificamos que el year no sea psterior
                    if date.year > current_year:
                        invalid_record = True

                except (ValueError, TypeError):
                    invalid_record = True

        # Agrega el registyro a la lista si es invalido
        if invalid_record:
            incorrect_records.append(record)

    return incorrect_records


def duplicate_id(records: csv.DictReader, id_column: str) -> dict:
    """
    Esta funcion detecta cuantos registros duplicados hay y cual es su ID
    """
    count = {}

    # Iteracion sobre los registros
    for line in records:
        id_value = line[id_column]
        # Incrementamos el contador del ID, inicializando en 0 si es su primera aparicion
        count[id_value] = count.get(id_value, 0) + 1

    # Si un registro tiene un valor > 1 sera considerado duplicado
    duplicates = {id_value: amount for id_value, amount in count.items() if amount > 1}

    return duplicates


def detect_innapropiate_values(records: Any, column: str, domain: list) -> list:
    """
    Esta función recibe un archivo, un conjunto de valores y una columna.
    Si se identifican valores que no corresponden al dominio de valores
    posibles, se guardan en una lista y se retornan.
    """
    has_column = True
    # Comprobamos si es un DictReader
    if hasattr(records, "fieldnames"):
        if records.fieldnames is None or column not in records.fieldnames:
            has_column = False

    # Comprobamos si es una lista
    elif isinstance(records, list) and len(records) > 0:
        if column not in records[0]:
            has_column = False

    # Early return en caso de que no haya fields
    if not has_column:
        return []

    # iteracion sobre los registros
    innapropiate_values = set()
    for fila in records:
        valor = fila.get(column)

        # Verificacion si el valor esta en el dominio
        if valor not in domain:
            innapropiate_values.add(valor)
        # Verificacion si el valor esta en el dominio
        if valor not in domain:
            innapropiate_values.add(valor)

    return list(innapropiate_values)


def detect_country_code(records: Any, column="countryCode", domain=None) -> list:
    """ "
    Funcion que esta hecha para detectar valores incorrectos en country code.
    Utiliza una lista de ISO de paises.
    """
    # Lista de codigos ISO
    codes = [
        "AE", "AF", "AG", "AI", "AL", "AM", "AO", "AQ", "AR", "AS", 
        "AT", "AU", "AW", "AX", "AZ", "BA", "BB", "BD", "BE", "BF", 
        "BG", "BH", "BI", "BJ", "BL", "BM", "BN", "BO", "BQ", "BR", 
        "BS", "BT", "BV", "BW", "BY", "BZ", "CA", "CC", "CD", "CF", 
        "CG", "CH", "CI", "CK", "CL", "CM", "CN", "CO", "CR", "CU", 
        "CV", "CW", "CX", "CY", "CZ", "DE", "DJ", "DK", "DM", "DO", 
        "DZ", "EC", "EE", "EG", "EH", "ER", "ES", "ET", "FI", "FJ", 
        "FK", "FM", "FO", "FR", "GA", "GB", "GD", "GE", "GF", "GG", 
        "GH", "GI", "GL", "GM", "GN", "GP", "GQ", "GR", "GS", "GT", 
        "GU", "GW", "GY", "HK", "HM", "HN", "HR", "HT", "HU", "ID", 
        "IE", "IL", "IM", "IN", "IO", "IQ", "IR", "IS", "IT", "JE", 
        "JM", "JO", "JP", "KE", "KG", "KH", "KI", "KM", "KN", "KP", 
        "KR", "KW", "KY", "KZ", "LA", "LB", "LC", "LI", "LK", "LR", 
        "LS", "LT", "LU", "LV", "LY", "MA", "MC", "MD", "ME", "MF", 
        "MG", "MH", "MK", "ML", "MM", "MN", "MO", "MP", "MQ", "MR", 
        "MS", "MT", "MU", "MV", "MW", "MX", "MY", "MZ", "NA", "NC", 
        "NE", "NF", "NG", "NI", "NL", "NO", "NP", "NR", "NU", "NZ", 
        "OM", "PA", "PE", "PF", "PG", "PH", "PK", "PL", "PM", "PN", 
        "PR", "PS", "PT", "PW", "PY", "QA", "RE", "RO", "RS", "RU", 
        "RW", "SA", "SB", "SC", "SD", "SE", "SG", "SH", "SI", "SJ", 
        "SK", "SL", "SM", "SN", "SO", "SR", "SS", "ST", "SV", "SX", 
        "SY", "SZ", "TC", "TD", "TF", "TG", "TH", "TJ", "TK", "TL", 
        "TM", "TN", "TO", "TR", "TT", "TV", "TW", "TZ", "UA", "UG", 
        "UM", "US", "UY", "UZ", "VA", "VC", "VE", "VG", "VI", "VN", 
        "VU", "WF", "WS", "YE", "YT", "ZA", "ZM", "ZW", "ZZ", "XZ"
    ]

    domain = codes
    return detect_innapropiate_values(records, column, domain)


def uncertantly_validation(records: Any) -> list:
    """
    Esta funcion detecta registros donde el campo `UncertaintyInMeters`:
    - el valor no sea numérico
    - el valor sea negativo
    - el valor sea > 100
    Retorna la lista de los registros que no cumplan esa condicion
    """
    # Lista donde se alamcenan los registros incompletos.
    incomplete_records = []
    # iteracion sobre registros
    for record in records:
        value_str = record.get("coordinateUncertaintyInMeters")

        # Si el campo no existe o esta vacio, lo omitimos ya que es opcional
        if not value_str or str(value_str).strip() == "":
            continue

        try:
            # Intentamos convertir a float para validar que sea numerico
            value = float(value_str)
            if value < 0 or value > 100:
                incomplete_records.append(record)

        except (ValueError, TypeError):
            # Si falla la conversion, el valor no es numerico o es nulo
            incomplete_records.append(record)

    return incomplete_records


def taxonomy_validation(records: Any, essential_fields: list) -> list:
    """
    Detecta registros donde falte informacion taxonomica basica.
    El parametro essential_fields, debe ser una lista donde se muestren las columnas necesarias para que la informacion
    este compelta.
    """
    incomplete_records = []
    # Lista de campos esenciales para considerar la taxonomia "completa"
    essential_fields_list = essential_fields
    for record in records:
        # Verificamos si alguno de los campos esenciales esta vacio o es nulo
        is_incomplete = any(
            not record.get(field) or record.get(field).strip() == ""
            for field in essential_fields_list
        )
        if is_incomplete:
            incomplete_records.append(record)

    return incomplete_records


def quality_resume(
    manager: DatasetManager, essential_fields: list, date_column: str, id_column: str
) -> tuple[str, dict[str, Any]]:
    """
    Esta funcion genera un resumen de la calidad del dataset.
    Teniendo en cuenta:
        cantidad total de registros
        registros con coordenadas inválidas
        registros con fechas inválidas
        registros duplicados
        registros con información taxonómica incompleta
    Parametros
        manager: Recibe la instancia del dataset a evaluar.
        essential_fields: Debe ser una lista donde se muestren las columnas necesarias para que la informacion
        este compelta.
    Retorna:
        Retorna un fstring con la informacion ademas de un diccionario, donde las keys
        es la infromacion y los values es el resultado.
    """
    # Utilizamos el manager para ejecutar cada funcion
    total_len = manager.read(amount_records)
    invalid_coordinates = manager.read(cordinates_validation)
    invalid_dates = manager.read(dates_validation, date_column)
    duplicate_records = manager.read(duplicate_id, id_column)
    incomplete_taxonomy = manager.read(taxonomy_validation, essential_fields)

    result = {
        "len": total_len,
        "invalid_coordinates": invalid_coordinates,
        "invalid_dates": invalid_dates,
        "duplicated_records": duplicate_records,
        "incomplete_taxonomy": incomplete_taxonomy,
    }
    # Generacion del reporte detallado
    report = (
        f"RESUMEN DE CALIDAD:\n"
        f"- Total de registros: {total_len}\n"
        f"- Coordenadas invalidas: {len(invalid_coordinates)}\n"
        f"- Fechas invalidas: {len(invalid_dates)}\n"
        f"- Registros duplicados: {len(duplicate_records)}\n"
        f"- Taxonomia incompleta: {len(incomplete_taxonomy)}"
    )

    return report, result


def validate_southamerica_coordinates(records: Any) -> list:
    """
    Esta funcion valida que las coordenadas de cada registro esten dentro de America del Sur.
    Retorna una lista con los registros fuera del territorio.
    Cotas: latitud (-55.0, 13.0), longitud (-81.0, -34.0)
    """
    LAT_MIN = -55.0
    LAT_MAX = 13.0
    LON_MIN = -81.0
    LON_MAX = -34.0

    invalid_records = []
    for line in records:
        try:
            # Obtenemos valores
            lat = float(line.get("decimalLatitude"))
            lon = float(line.get("decimalLongitude"))
            # Comprobacion de cotas
            if not (LAT_MIN <= lat <= LAT_MAX and LON_MIN <= lon <= LON_MAX):
                invalid_records.append(line)

        except (ValueError, TypeError):
            invalid_records.append(line)

    return invalid_records


def latitude_validation(records: list) -> dict:
    """
    Agrupa las validaciones relacionadas con latitud. Valida si es Latinoamerica tambien.
    """
    # Validaciones
    incomplete_coordinates = cordinates_validation(records)
    _, invalid_coordinates = longitud_latitude_cordinates_validation(records)
    outside_south_america = validate_southamerica_coordinates(records)

    return {
        "incomplete_latitude": [
            record
            for record in incomplete_coordinates
            if not record.get("decimalLatitude")
        ],
        "invalid_latitude_range": [
            record for record in invalid_coordinates if record.get("decimalLatitude")
        ],
        "outside_south_america_latitude": [
            record for record in outside_south_america if record.get("decimalLatitude")
        ],
    }


def longitude_validation(records: list) -> dict:
    """
    Agrupa las validaciones relacionadas con longitud. Valida si es Latinoamerica tambien.
    """
    # Validaciones
    incomplete_coordinates = cordinates_validation(records)
    _, invalid_coordinates = longitud_latitude_cordinates_validation(records)
    outside_south_america = validate_southamerica_coordinates(records)

    return {
        "incomplete_longitude": [
            record
            for record in incomplete_coordinates
            if not record.get("decimalLongitude")
        ],
        "invalid_longitude_range": [
            record for record in invalid_coordinates if record.get("decimalLongitude")
        ],
        "outside_south_america_longitude": [
            record for record in outside_south_america if record.get("decimalLongitude")
        ],
    }


### 3. Inserción de registros en datasets
def validate_record_before_insert(
    record, date_columns=None, essential_fields=None, country_domain=None
) -> list:
    """
    Valida un registro antes de insertarlo reutilizando
    las funciones de validación ya desarrolladas.
    Acepta tanto un Record como un diccionario.
    Retorna:
        [] si es válido
        lista de errores si hay problemas
    """
    errors = []

    if date_columns is None:
        date_columns = ["eventDate"]

    if essential_fields is None:
        essential_fields = ["scientificName", "kingdom"]

    if country_domain is None:
        country_domain = []

    # Aceptamos tanto Record como dict usando hasattr
    record_data = record.columns if hasattr(record, "columns") else record
    records = [record_data]

    # 3I - agrupa validaciones de latitud (incompleta, rango, sudamerica)
    for error_type, invalid in latitude_validation(records).items():
        if invalid:
            errors.append(f"Error en latitud ({error_type}).")

    # 3I - agrupa validaciones de longitud (incompleta, rango, sudamerica)
    for error_type, invalid in longitude_validation(records).items():
        if invalid:
            errors.append(f"Error en longitud ({error_type}).")

    # 3C - fechas
    if dates_validation(records, date_columns):
        errors.append("Alguna fecha tiene formato inválido o es futura.")

    # 3F - incertidumbre
    if uncertantly_validation(records):
        errors.append("El campo de incertidumbre es inválido.")

    # 3G - taxonomía
    if taxonomy_validation(records, essential_fields):
        errors.append("Información taxonómica incompleta.")

    # 3E - countryCode
    if detect_country_code(records):
        errors.append("El countryCode no es válido.")

    return errors


def id_type(ids_list) -> str:
    """
    Esta funcion verifica a partir de una lista de IDs si son incrementales o aleatorios
    """
    if not ids_list:
        return "Autoincremental"

    try:
        lista_ints = [int(elemento) for elemento in ids_list]
    except (ValueError, TypeError):
        return "Aleatorio"

    lista_autoincremental = list(range(lista_ints[0], len(lista_ints) + lista_ints[0]))
    if lista_ints == lista_autoincremental:
        return "Autoincremental"
    else:
        return "Aleatorio"


def create_record(records: Any, record_object, column: str) -> dict:
    """
    Esta funcion retorna el registro listo para ser
    insertado en el archivo correspondiente.
    """
    has_column = True
    # Verificacion de DictReader
    if hasattr(records, "fieldnames"):
        if records.fieldnames is None or column not in records.fieldnames:
            has_column = False
    # Verificaion de Lista
    elif isinstance(records, list) and len(records) > 0:
        if column not in records[0]:
            has_column = False

    # Early return
    if not has_column:
        nuevo_id_aleatorio = random.randint(1, 99999)
        if hasattr(record_object, "add_values"):
            record_object.add_values({column: nuevo_id_aleatorio})
            return record_object.values_columns()

        record_object[column] = nuevo_id_aleatorio
        return record_object

    lista_ids = []
    ultimo_id = 0

    for elemento in records:
        valor_id = elemento.get(column)
        if valor_id:
            lista_ids.append(valor_id)
            try:
                ultimo_id = int(valor_id)

            except ValueError:
                pass

    tipo_id = id_type(lista_ids)

    if tipo_id == "Autoincremental":
        nuevo_id = ultimo_id + 1
    else:
        nuevo_id = random.randint(1, 999999)

    if hasattr(record_object, "add_values"):
        record_object.add_values({column: nuevo_id})
        return record_object.values_columns()

    record_object[column] = nuevo_id
    return record_object


def insert_record(
    iterator: csv.DictReader,
    writer: csv.DictWriter,
    id_column: str,
    new_records_input: Any,
    date_columns: list = None,
    essential_fields: list = None,
) -> bool:
    """
    Lee el dataset original, agrega uno o más registros pasados como argumento (objetos Record)
    y los escribe en el writer (processed_datasets).
    Retorna True si todos los registros son válidos y fueron insertados.
    """
    # Verificamos el terador
    if not iterator.fieldnames:
        register_log("insert_record", "ERROR", 0, error="Columnas no coinciden")
        return False

    # Si recibimos un único registro, lo convertimos a lista para procesarlo en el bucle
    if not isinstance(new_records_input, list):
        new_records_input = [new_records_input]

    # Validamos todos los registros antes de procesar el iterador y escribir
    for i, record in enumerate(new_records_input):
        # 4C - validación
        errores = validate_record_before_insert(record, date_columns, essential_fields)
        if errores:
            print(
                f"El registro {i + 1} no es válido, no se insertó ningún registro.\nErrores detectados: {errores}"
            )
            register_log(
                "insert_record",
                OperationType.INSERT.value,
                0,
                error=f"Registro {i + 1} no valido",
            )
            return False

    # Procesamos el archivo fila por fila, escribimos y guardamos solo los IDs
    mock_records = []
    for row in iterator:
        writer.writerow(row)
        # Extraemos solo el campo id para create_record y así reducir drásticamente la memoria
        if id_column in row:
            mock_records.append({id_column: row[id_column]})
        else:
            mock_records.append({})

    processed_new_records = []

    for record in new_records_input:
        # 4D - agrega ID y retorna dict listo para el CSV
        final_record = create_record(mock_records, record, id_column)
        processed_new_records.append(final_record)
        
        # Actualizamos la lista de IDs para los siguientes registros
        if id_column in final_record:
            mock_records.append({id_column: final_record[id_column]})
        else:
            mock_records.append({})
            
        writer.writerow(final_record)

    register_log(
        "insert_record",
        OperationType.INSERT.value,
        len(processed_new_records),
        error="None",
    )

    return True

### 4. Actualización de registros endatasets

def get_records_by_conditions(
    iterator: csv.DictReader, conditions: dict["str":Any]
) -> list:
    """
    Retorna los registros que cumplen un conjunto de condiciones.
    """
    results = []
    # Validar columnas
    if not all(col in iterator.fieldnames for col in conditions.keys()):
        print("Error: alguna columna no existe.")
        return results

    for row in iterator:
        match = True
        for col, value in conditions.items():
            if row.get(col) != str(value):
                match = False
                break

        if match:
            results.append(row)

    return results


def update_record(
    iterator: csv.DictReader,
    writer: csv.DictWriter,
    id_column: str,
    id_value: str,
    target_column: str,
    update_value: str,
    date_columns: list = None,
    essential_fields: list = None,
) -> bool:
    """
    Esta funcion dado un id y su columna, actualiza el valor
    del campo con el nuevo valor brindado.
    """
    if id_column not in iterator.fieldnames:
        register_log(
            "update_register",
            OperationType.UPDATE.value,
            0,
            error=f"Columna {id_column} no existe",
        )
        return False

    if target_column not in iterator.fieldnames:
        register_log(
            "update_register",
            OperationType.UPDATE.value,
            0,
            error=f"Columna {target_column} no existe",
        )
        return False

    record_found = False

    for row in iterator:
        if row.get(id_column) == str(id_value):
            # Validamos el nuevo valor junto a su contexto antes de aplicar cualquier cambio
            # Creamos una copia para evitar mutar la fila original en caso de que la validacion falle
            merged_record = row.copy()
            merged_record[target_column] = update_value
            errores = validate_record_before_insert(
                merged_record, date_columns, essential_fields
            )

            if errores:
                print(
                    f"Error al actualizar el registro con {id_column} = {id_value}.\nErrores detectados: {errores}"
                )
                register_log(
                    "update_register",
                    OperationType.UPDATE.value,
                    0,
                    error=f"Valor {update_value} no valido",
                )
                return False

            row[target_column] = update_value
            record_found = True

        writer.writerow(row)

    if not record_found:
        print(f"Aviso: No se encontró ningún registro con {id_column} = {id_value}")
        register_log(
            "update_register",
            OperationType.UPDATE.value,
            0,
            error=f"ID {id_value} no encontrado",
        )
    else:
        register_log("update_register", OperationType.UPDATE.value, 1, error="None")

    return True


def update_multiple_fields(
    iterator: csv.DictReader,
    writer: csv.DictWriter,
    id_column: str,
    id_value: str,
    updates: dict,
    date_columns: list = None,
    essential_fields: list = None,
) -> bool:
    """
    Esta funcion permite actualizar varios campos de un registro
    en una única operacion
    """
    if id_column not in iterator.fieldnames:
        print(f"Error: La columna identificadora '{id_column}' no existe.")
        register_log(
            "update_multiple_fields",
            OperationType.UPDATE.value,
            0,
            error=f"Columna {id_column} no existe",
        )
        return False

    if not all(col in iterator.fieldnames for col in updates.keys()):
        register_log(
            "update_multiple_fields",
            OperationType.UPDATE.value,
            0,
            error="Columnas de actualizacion no existen",
        )

        return False

    record_found = False

    for row in iterator:
        if row.get(id_column) == str(id_value):
            # 4C - Validamos todos los nuevos valores junto al registro original
            merged_record = row.copy()
            merged_record.update(updates)
            errores = validate_record_before_insert(
                merged_record, date_columns, essential_fields
            )

            if errores:
                print(
                    f"Error al actualizar campos multiples del registro con {id_column} = {id_value}.\nErrores detectados: {errores}"
                )
                register_log(
                    "update_multiple_fields",
                    OperationType.UPDATE.value,
                    0,
                    error="Valores de actualizacion no validos",
                )
                return False

            for key, value in updates.items():
                row[key] = value
            record_found = True
        writer.writerow(row)

    if not record_found:
        print(f"Aviso: No se encontró ningún registro con {id_column} = {id_value}")
        register_log(
            "update_multiple_fields",
            OperationType.UPDATE.value,
            0,
            error=f"ID {id_value} no encontrado",
        )
    else:
        register_log(
            "update_multiple_fields",
            OperationType.UPDATE.value,
            1,
            error="None",
        )

    return True


### 5. Eliminación de registros en datasets


def delete_record_by_id(
    iterator: csv.DictReader,
    writer: csv.DictWriter,
    id_column: str,
    id_value: str,
) -> bool:
    """
    Elimina un registro dado su identificador.
    Retorna True si el registro fue encontrado y eliminado, False si no existe.
    """

    # Verificamos si la columna id existe en el archivo
    if id_column not in iterator.fieldnames:
        register_log(
            "delete_record_by_id",
            OperationType.DELETE.value,
            0,
            error=f"Columna {id_column} no existe",
        )
        return False

    record_found = False
    # Iteracion sobre el archivo original
    for row in iterator:
        if row.get(id_column) == str(id_value):
            record_found = True
        else:
            writer.writerow(row)

    if not record_found:
        register_log(
            "delete_record_by_id",
            OperationType.DELETE.value,
            0,
            error=f"ID {id_value} no encontrado",
        )
    else:
        register_log("delete_record_by_id", OperationType.DELETE.value, 1, error="None")

    return record_found


def delete_record_for_atribute(
    iterator: Any,
    writer: csv.DictWriter,
    column: str,
    atributes_to_delete: set,
) -> bool:
    """
    Elimina registros de un archivo CSV basandose en una columna y un set de atributos.
    Retorna True en caso de que exista la columna, y False si esta no existe.
    """
    has_column = True
    if hasattr(iterator, "fieldnames"):
        if iterator.fieldnames is None or column not in iterator.fieldnames:
            has_column = False
    elif isinstance(iterator, list) and len(iterator) > 0:
        if column not in iterator[0]:
            has_column = False
    else:
        has_column = False

    # Verificamos si la columna a evaluar realmente existe en el archivo
    if not has_column:
        register_log(
            "delete_record_for_atribute",
            OperationType.DELETE.value,
            0,
            error=f"Columna {column} no existe",
        )

        return False

    deleted_count = 0

    # Si el usuario pasa un string o numero suelto por error en lugar de un set/lista, lo envolvemos
    if isinstance(atributes_to_delete, (str, int, float)):
        atributes_to_delete = {atributes_to_delete}

    # Convertimos atributos a string y quitamos espacios en blanco accidentales
    str_attributes = {str(attr).strip() for attr in atributes_to_delete}

    # Iteracion sobre el archivo original
    for row in iterator:
        if str(row.get(column)).strip() not in str_attributes:
            writer.writerow(row)
        else:
            deleted_count += 1

    register_log(
        "delete_record_for_atribute",
        OperationType.DELETE.value,
        deleted_count,
        error="None",
    )

    return True


def delete_record_by_condition(iterator, writer, column, condition, value):
    """
    Elimina registros de un archivo CSV basandose en una columna y una condicion.
    Esta version primero recolecta los IDs que cumplen la condicion, y luego
    delega la eliminacion a la funcion delete_record_for_atribute.
    """
    if column not in iterator.fieldnames:
        register_log("delete_record_by_condition", OperationType.DELETE.value, 0,
                     error=f"Columna {column} no existe")
        return False
    # Diccionario de funciones lambda para interpretar dinamicamente los operadores matematicos
    math_conditions = {
        ">": lambda a, b: float(a) > float(b),
        ">=": lambda a, b: float(a) >= float(b),
        "<": lambda a, b: float(a) < float(b),
        "<=": lambda a, b: float(a) <= float(b),
    }
    # Diccinario de igualdades
    all_conditions = {
        "==": lambda a, b: str(a).strip() == str(b).strip(),
        "!=": lambda a, b: str(a).strip() != str(b).strip(),
        **math_conditions
    }
    # Validacion de funciones de igualdades
    if condition not in all_conditions:
        register_log("delete_record_by_condition", OperationType.DELETE.value, 0,
                     error=f"Condicion {condition} no valida")
        return False
    # Validacion de funciones matematicas
    if condition in math_conditions:
        try:
            float(value)
        except ValueError:
            register_log("delete_record_by_condition", OperationType.DELETE.value, 0,
                         error=f"Valor '{value}' no es numerico")
            return False

    cd = all_conditions[condition]
    deleted_count = 0

    for row in iterator:
        try:
            if not cd(row.get(column), value):
                writer.writerow(row)
            else:
                deleted_count += 1
        except (ValueError, TypeError):
            # Mantenemos la fila si el dato en el CSV no es operable
            writer.writerow(row)

    register_log("delete_record_by_condition", OperationType.DELETE.value, deleted_count)
    return True


def get_invalid_ids(
    manager: DatasetManager,
    id_col: str,
    essential_fields: list,
    date_cols: list,
    results: dict,
) -> set:
    """
    funcion que en base a un diccionario con listas de registros invalidos, obtiene su id.
    """
    invalid_ids = set()

    # Procesamos las listas de registros invalidos del diccionario
    keys_with_lists = ["invalid_coordinates", "invalid_dates", "incomplete_taxonomy"]

    for key in keys_with_lists:
        record_list = results.get(key, [])

        for record in record_list:
            val = record.get(id_col)

            if val:
                invalid_ids.add(val)

    # Los duplicados se procesan aparte porque su estructura es un diccionario de (ID: cantidad)
    invalid_duplicates = results.get("duplicated_records", {})
    for dup_id in invalid_duplicates.keys():
        invalid_ids.add(dup_id)

    return invalid_ids


def sanitize_automatic(
    manager: DatasetManager, id_col: str, essential_fields: list, date_cols: list
):
    """
    Sanitiza el dataset.
    Parametros:
        manager: Instancia se encarga de manejar las operaciones de datasets.
        id_col: Columna que sera la id
        essential_fields: Columnas que se consideran esenciales para que la informacion taxonomica este completa
        date_cols: Columnas que representan  fehcas
    Retorno:
        succes sera un bool que es el retrono de la funcion que elimina registros
    """
    # Obtenemos los resultados de calidad para el informe
    _, results = quality_resume(manager, essential_fields, date_cols, id_col)

    # Obtenemos el conjunto de IDs unicos a eliminar
    ids_to_remove = get_invalid_ids(
        manager, id_col, essential_fields, date_cols, results
    )

    # Ordenamos al manager procesar la eliminacion
    # Simplemente pasamos la funcion de eliminacion y los argumentos necesarios.
    success = manager.process(
        delete_record_for_atribute, column=id_col, atributes_to_delete=ids_to_remove
    )

    # Informe de resultados
    if success:
        total = results.get("len", 0)
        eliminados = len(ids_to_remove)
        porcentaje = (eliminados / total * 100) if total > 0 else 0

        print("=" * 40)
        print("REPORTE DE SANITIZACION AUTOMATICA")
        print(f"- Registros eliminados: {eliminados}")
        print(f"- Porcentaje sobre el total: {porcentaje:.2f}%")
        print("- Motivos de eliminacion:")
        print(
            f"  * Problemas de coordenadas: {len(results.get('invalid_coordinates', []))}"
        )
        print(f"  * Problemas de fechas: {len(results.get('invalid_dates', []))}")
        print(
            f"  * Duplicados detectados: {len(results.get('duplicated_records', {}))}"
        )
        print(
            f"  * Taxonomia incompleta: {len(results.get('incomplete_taxonomy', []))}"
        )
        print("=" * 40)

    return success


### 6. Registro de operaciones
def current_date_time() -> datetime:
    """
    Esta funcion retorna la hora y fecha actual wn formato de tupla.
    El orden es (year,month,day,hour,minute,second,milisecond)
    """
    return datetime.now()


def register_log(name, type, records, error=None):
    """
    Registra un log correspondiente a la operación de la función en el archivo operations.log
    """
    root = ROOTS["logs"]
    # Convertimos la ruta a un string absoluto explícitamente para evitar 
    # que Jupyter Notebook cree el archivo en su directorio de ejecución.
    log_path = str(root.resolve())
    date = current_date_time()
    line = f"{date},{name},{type},{records},{error}\n"
    with open(log_path, "a", encoding="utf-8") as f:
        f.write(line)

### Parte 2

# 1. Carga y selección de datasets

# 2. Pagina de Busqueda

def apply_multiselect_filter(df: pd.DataFrame, column: str, label: str) -> pd.DataFrame:
    """
    Muestra un multiselect con los valores únicos de una columna y filtra el DataFrame.
    Si la columna no existe en el DataFrame, no renderiza nada.
    """
    if column in df.columns:
        options = df[column].dropna().unique()
        selected = st.multiselect(label, options=options)
        if selected:
            return df.dropna(subset=[column])[df[column].isin(selected)]
    return df


def apply_text_filter(df: pd.DataFrame, column: str, label: str) -> pd.DataFrame:
    """
    Muestra un campo de texto para búsqueda parcial y filtra el DataFrame.
    Si la columna no existe en el DataFrame, no renderiza nada.
    """
    if column in df.columns:
        text_entered = st.text_input(label)
        if text_entered:
            return df.dropna(subset=[column])[
                df[column].astype(str).str.contains(text_entered, case=False, na=False)
            ]
    return df

def apply_filter_date_range(df: pd.DataFrame, column: str, label: str) -> pd.DataFrame:
    """
    Calcula dinámicamente los límites de fecha de una columna, muestra un input de rango 
    en Streamlit y retorna el DataFrame filtrado.
    """
    if column in df.columns:
        try:
            # Convertimos temporalmente para calcular los límites del widget
            valid_dates = pd.to_datetime(df[column], errors="coerce", utc=True).dt.date.dropna()
            
            if not valid_dates.empty:
                date_range = st.date_input(
                    label,
                    value=[],
                    min_value=valid_dates.min(),
                    max_value=valid_dates.max()
                )
                
                # Si el usuario seleccionó fecha de inicio y fin, filtramos
                if len(date_range) == 2:
                    start_date, end_date = date_range
                    df = df.dropna(subset=[column])
                    dates_col = pd.to_datetime(df[column], errors="coerce", utc=True).dt.date
                    return df[(dates_col >= start_date) & (dates_col <= end_date)]
            else:
                st.info("No hay fechas válidas en el dataset para filtrar.")
        except Exception as e:
            st.warning(f"Error procesando fechas: {e}")
    else:
        st.info("Filtro de fechas no disponible en este dataset.")
        
    return df

def calculate_statistical_summary(df: pd.DataFrame, mapeo_actual: dict) -> dict:
    """
    Calcula la cantidad de elementos únicos para las métricas principales.
    Retorna un diccionario con los resultados, o un string 'N/A' si la columna no existe.
    """
    # Si el DataFrame viene vacío por los filtros, retornamos un diccionario vacío
    if df.empty:
        return {}

    col_nc = mapeo_actual.get("nombre_cientifico")
    col_pais = mapeo_actual.get("pais")
    col_prov = mapeo_actual.get("provincia")
    col_obs = mapeo_actual.get("observador")

    # Guardamos los resultados calculados
    return {
        "especies": df[col_nc].dropna().nunique() if col_nc in df.columns else "N/A",
        "paises": df[col_pais].dropna().nunique() if col_pais in df.columns else "N/A",
        "provincias": df[col_prov].dropna().nunique() if col_prov in df.columns else "N/A",
        "observadores": df[col_obs].dropna().nunique() if col_obs in df.columns else "N/A",
    }

# 3. Pagina de Visualizacion

def get_frequency_dataframe(manager, column_name: str, strip_empty: bool = False) -> Optional[pd.DataFrame]:
    """
    Lee las frecuencias usando el DatasetManager, las limpia y ordena, 
    y retorna un DataFrame listo para que Streamlit lo grafique.
    """
    try:
        frecuencias = manager.read(values_frequency, column=column_name)
        if not frecuencias:
            return None
            
        if strip_empty:
            frecuencias = {k: v for k, v in frecuencias.items() if str(k).strip()}
            
        # Ordenamos el diccionario de mayor a menor frecuencia
        freq_ordenada = dict(sorted(frecuencias.items(), key=lambda item: item[1], reverse=True))
        
        # Convertimos a DataFrame asignando la columna como índice para los ejes
        df_chart = pd.DataFrame(list(freq_ordenada.items()), columns=[column_name, "Cantidad"])
        return df_chart.set_index(column_name)
    except KeyError:
        return None
    
def analyze_temporal_data(df: pd.DataFrame, date_column: str) -> tuple:
    """
    Parsea la columna de fechas, calcula métricas de registros válidos y nulos,
    y genera la serie cronológica indexada por año lista para graficar.
    
    Retorna una tupla: (df_temporal_ordenado, total_registros, registros_invalidos)
    """
    total_records = len(df)
    
    # Intentamos parsear a datetime convirtiendo errores a NaT
    parsed_dates = pd.to_datetime(df[date_column], errors="coerce", utc=True)

    # Contamos las fechas nulas o inválidas
    invalid_dates_count = parsed_dates.isna().sum()
    
    # Extraemos el año solo de las fechas validas (no nulas)
    valid_years = parsed_dates.dropna().dt.year.astype(int)
    
    df_temporal = None
    if not valid_years.empty:
        # Contamos frecuencias por año y ordenamos cronológicamente por el año (índice)
        df_temporal = valid_years.value_counts().sort_index()

        # Convertimos el índice (año) a string para que el gráfico no lo formatee con separadores de miles
        df_temporal.index = df_temporal.index.astype(str)
        
    return df_temporal, total_records, invalid_dates_count

def get_completeness_dataframe(null_percentage: dict) -> pd.DataFrame:
    """
    Transforma los porcentajes de nulos a completitud (no nulos), los ordena
    y devuelve el DataFrame indexado para el gráfico horizontal.
    """
    #Convertimos Nulos a NO Nulos (Completitud)
    percentage_completeness = {col: 100 - pct for col, pct in null_percentage.items()}

    #Ordenamos de mayor a menor completitud
    ordered_completeness = dict(
        sorted(percentage_completeness.items(), key=lambda item: item[1], reverse=True)
    )

    #Creamos el DataFrame para graficar
    df_completitud = pd.DataFrame(
        list( ordered_completeness.items()), columns=["Columna", "Porcentaje NO Nulos"]
    )
    return df_completitud.set_index("Columna")

# 4. Gestion de registros
import pandas as pd

def get_records_to_delete_by_attributes(df, col_attr, val_attrs):
    """
    Filtra un DataFrame buscando coincidencias multiples en una columna especifica
    y prepara los argumentos necesarios para la eliminacion de esos registros.

    Args:
        df (pandas.DataFrame): El DataFrame original que contiene los datos.
        col_attr (str): El nombre de la columna en la que se buscaran los atributos.
        val_attrs (str): Cadena de texto con los valores a buscar, separados por comas.
        fn (module o object): Objeto que contiene el metodo 'delete_record_for_atribute'.

    Returns:
        tuple: Una tupla que contiene:
            - pandas.DataFrame o None: Registros filtrados que coinciden con los atributos.
            - dict o None: Argumentos preparados para ejecutar la funcion de borrado.
    """
    records_to_delete = None
    args_borrado = None
    
    # Validamos que existan los parametros minimos para operar
    if val_attrs and col_attr:
        try:
            # Armamos el set separando por comas y limpiando espacios residuales
            # Usamos comprension de sets para iterar y limpiar en un solo paso
            set_valores = {v.strip() for v in str(val_attrs).split(",")}
            
            # Filtramos el DF con .isin()
            # Convertimos la columna a string y limpiamos espacios para un match exacto
            records_to_delete = df[
                df[col_attr].astype(str).str.strip().isin(set_valores)
            ]
            
            # Encapsulamos la accion de borrado y sus parametros
            args_borrado = {
                "function": delete_record_for_atribute,
                "column": col_attr,
                "atributes_to_delete": set_valores,
            }
            
        except Exception as e:
            # Capturamos posibles errores (ej. columna inexistente en el df)
            print(f"Error procesando los atributos multiples: {e}")
            
    return records_to_delete, args_borrado


def get_records_to_delete(df, cond_col, operator, cond_val):
    """
    Filtra un DataFrame para obtener los registros que cumplen una condicion especifica
    y prepara los argumentos necesarios para su eliminacion posterior.

    Args:
        df (pandas.DataFrame): El DataFrame original que contiene los datos.
        cond_col (str): El nombre de la columna sobre la cual se aplicara la condicion.
        operator (str): El operador logico a utilizar ("==", "!=", ">", ">=", "<", "<=").
        cond_val (str, int, float): El valor de referencia para evaluar la condicion.

    Returns:
        tuple: Una tupla que contiene:
            - pandas.DataFrame o None: Los registros filtrados que cumplen la condicion.
            - dict o None: Un diccionario con los argumentos para la funcion de eliminacion.
    """
    records_to_delete = None
    delete_args = None
    
    try:
        # Evaluacion para operadores de igualdad (se tratan estrictamente como texto)
        if operator in ["==", "!="]:
            # Limpiamos espacios y convertimos a string para asegurar una comparacion exacta
            if operator == "==":
                records_to_delete = df[
                    df[cond_col].astype(str).str.strip() == str(cond_val).strip()
                ]
            else:
                records_to_delete = df[
                    df[cond_col].astype(str).str.strip() != str(cond_val).strip()
                ]
        
        # Evaluacion para operadores de desigualdad (requieren comparacion numerica)
        else:
            # Convertimos la columna de pandas a valores numericos.
            # El argumento errors="coerce" transformara valores invalidos en NaN.
            s_num = pd.to_numeric(df[cond_col], errors="coerce")
            val_num = float(cond_val)
            
            # Aplicamos el filtro numerico segun el operador correspondiente
            if operator == ">":
                records_to_delete = df[s_num > val_num]
            elif operator == ">=":
                records_to_delete = df[s_num >= val_num]
            elif operator == "<":
                records_to_delete = df[s_num < val_num]
            elif operator == "<=":
                records_to_delete = df[s_num <= val_num]

        # Preparamos el diccionario de argumentos para delegar la eliminacion
        delete_args = {
            "function": delete_record_by_condition,
            "column": cond_col,
            "condition": operator,
            "value": cond_val,
        }
        
    except Exception as e:
        # Capturamos errores (ej. un cast fallido a float) para evitar que el programa colapse
        print(f"Error procesando la condicion: {e}")
        
    return records_to_delete, delete_args

# 5. Exploracion de datasets
def show_dataset_info(name_list: list, roots: dict) -> None:
    """Muestra una tabla comparativa de los datasets indicados."""
    rows = []

    for name in name_list:
        path = roots.get(name)

        # Si el dataset no está configurado en las rutas, lo salteamos
        if path is None:
            continue

        # Nos aseguramos de que la ruta sea un objeto Path para poder usar sus métodos    
        if not isinstance(path, Path):
            path = Path(path)

        # Filtro para omitir archivos inexistentes o vacíos    
        if not path.exists() or path.stat().st_size == 0:
            continue

        stat = path.stat()

        # Agregamos la información
        rows.append({
            "Dataset":                   name,
            "Nombre del archivo":        path.name,
            "Tamaño (MB)":               round(stat.st_size / (1024 * 1024), 4),
            "Última modificación":       datetime.fromtimestamp(stat.st_mtime).strftime("%Y-%m-%d %H:%M:%S"),
        })

    if rows:
        st.dataframe(rows, use_container_width=True, hide_index=True)
    else:
        st.info("No se encontraron datasets con contenido.")


def get_non_empty_datasets(dataset_keys: list[str], roots: dict[str, str]) -> list[str]:
    """Filtra y devuelve las claves de los datasets que tienen archivos no vacíos.

    Args:
        dataset_keys (List[str]): Lista con los nombres o claves de los datasets.
        roots (Dict[str, str]): Diccionario que mapea las claves a sus rutas.

    Returns:
        List[str]: Lista de claves de datasets que contienen archivos no vacíos.
    """
    not_empty = []
    for key in dataset_keys:
        # Se verifica que la clave exista en ROOTS y que el archivo no esté vacío
        if key in roots and no_empty_file(roots[key]):
            not_empty.append(key)
    return not_empty


def calculate_valid_coords_pct(df: pd.DataFrame) -> float:
    """Calcula el porcentaje de registros con coordenadas geográficas válidas.

    Busca las columnas de latitud y longitud, y verifica que se encuentren
    dentro de los límites terrestres reales (-90 a 90 para latitud, 
    -180 a 180 para longitud).

    Args:
        df (pd.DataFrame): El DataFrame que contiene los datos del dataset.

    Returns:
        float: El porcentaje de coordenadas válidas (0.0 a 100.0).
    """
    total_records = len(df)
    if total_records == 0:
        return 0.0

    # Identificación de columnas de latitud y longitud
    col_lat = next((c for c in ["decimalLatitude", "latitudeDecimal"] if c in df.columns), None)
    col_lon = next((c for c in ["decimalLongitude", "longitudeDecimal"] if c in df.columns), None)

    if not col_lat or not col_lon:
        return 0.0

    lat = pd.to_numeric(df[col_lat], errors="coerce")
    lon = pd.to_numeric(df[col_lon], errors="coerce")
    
    # Filtrado de coordenadas que estén dentro de los límites terrestres
    valid_coords = (
        lat.notna() & lon.notna() &
        (lat >= -90) & (lat <= 90) &
        (lon >= -180) & (lon <= 180)
    )
    
    return (valid_coords.sum() / total_records) * 100


def calculate_valid_dates_pct(df: pd.DataFrame) -> float:
    """Calcula el porcentaje de registros con una fecha de evento válida.

    Una fecha se considera válida si no es nula y su año no supera el año actual.

    Args:
        df (pd.DataFrame): El DataFrame que contiene los datos del dataset.

    Returns:
        float: El porcentaje de fechas válidas (0.0 a 100.0).
    """
    total_records = len(df)
    col_fecha = "eventDate"
    
    if total_records == 0 or col_fecha not in df.columns:
        return 0.0

    dates = pd.to_datetime(df[col_fecha], errors="coerce", utc=True)
    
    # La fecha es válida si no es nula y el año es <= al actual
    current_year = pd.Timestamp.now().year
    valid_dates = dates.notna() & (dates.dt.year <= current_year)
    
    return (valid_dates.sum() / total_records) * 100


def calculate_completed_fields_pct(df: pd.DataFrame) -> float:
    """Calcula el porcentaje promedio de campos completados por registro.

    Args:
        df (pd.DataFrame): El DataFrame que contiene los datos del dataset.

    Returns:
        float: El porcentaje promedio de datos no nulos en el DataFrame.
    """
    if df.empty or len(df.columns) == 0:
        return 0.0
    return (df.notna().sum(axis=1) / len(df.columns)).mean() * 100


def format_dataset_name(dataset_key: str) -> str:
    """Formatea el nombre del dataset para una visualización más prolija.

    Elimina prefijos y sufijos técnicos y convierte el texto a mayúsculas.

    Args:
        dataset_key (str): La clave original del dataset.

    Returns:
        str: El nombre formateado para su visualización.
    """
    return dataset_key.replace("processed_", "").replace("_dataset", "").upper()


@st.cache_data(show_spinner=False)
def load_and_compute_metrics(dataset_key: str) -> Optional[Dict[str, Any]]:
    """Carga un dataset y calcula sus métricas de calidad, almacenando el resultado en caché.

    Esta función previene que los archivos pesados se lean de disco repetidamente
    y que los cálculos vectoriales se ejecuten en cada recarga de la página en Streamlit.

    Args:
        dataset_key (str): El identificador único del dataset a cargar.

    Returns:
        Optional[Dict[str, Any]]: Un diccionario con las métricas calculadas, o 
        `None` si el dataset está vacío o no se pudo cargar.
    """
    try:
        df_comp = load_df(dataset_key)
        
        if df_comp.empty:
            return None

        # Reutilizamos nuestras funciones modulares
        pct_coords = calculate_valid_coords_pct(df_comp)
        pct_dates = calculate_valid_dates_pct(df_comp)
        pct_completed = calculate_completed_fields_pct(df_comp)
        dataset_name_display = format_dataset_name(dataset_key)

        return {
            "Dataset": dataset_name_display,
            "Cantidad de registros": len(df_comp),
            "% Coordenadas Validas": round(pct_coords, 2),
            "% Fechas Validas": round(pct_dates, 2),
            "% Campos Completados (Promedio)": round(pct_completed, 2),
        }
        
    except Exception as e:
        print(f"Error interno procesando {dataset_key}: {e}")
        return None


def show_dataset_comparison(dataset_keys: list[str], roots: dict[str, str]) -> None:
    """Orquesta la recolección de métricas y muestra la comparación en Streamlit.

    Utiliza datos cacheados para garantizar tiempos de respuesta rápidos en la UI.

    Args:
        dataset_keys (List[str]): Lista original de claves de datasets procesados.
        roots (Dict[str, str]): Diccionario de rutas físicas de los archivos.
    """
    not_empty = get_non_empty_datasets(dataset_keys, roots)

    if len(not_empty) <= 1:
        st.info("No hay suficientes datasets procesados para realizar una comparación. Se requiere más de uno.")
        return

    comparative_data = []

    # Bucle extremadamente rápido gracias al caché
    for dataset_key in not_empty:
        metrics = load_and_compute_metrics(dataset_key)
        if metrics:
            comparative_data.append(metrics)
        else:
            st.warning(f"No se pudo procesar el dataset o está vacío: {dataset_key}")

    if comparative_data:
        df_comparative = pd.DataFrame(comparative_data)
        st.dataframe(df_comparative, use_container_width=True, hide_index=True)


# 6. Pagina de Ficha de datos

def create_color_mapping(series, cmap_name='tab20'):
    """Genera un diccionario mapeando valores unicos a colores hex"""
    unique_vals = series.dropna().unique()
    cmap = plt.get_cmap(cmap_name)
    colors = cmap(np.linspace(0, 1, len(unique_vals)))

    return {val: mcolors.to_hex(color) for val, color in zip(unique_vals, colors)}


def get_color(row, color_criterion, color_dict) -> str:
    """Devuelve el color consultando el diccionario"""
    if not color_criterion or not color_dict:
        return '#7f7f7f' # Gris por defecto
    valor = row.get(color_criterion)

    return color_dict.get(valor, '#7f7f7f')


def add_markers_to_map(df: pd.DataFrame, target_map: folium.Map,  column_of_latitude:str="latitudeDecimal", column_of_longitude:str="longitudeDecimal", color_criterion:str=None, id_column:str=None) -> None:
    """Agrega marcadores interactivos circulares a un mapa de Folium"""
    color_dict = None
    if color_criterion and color_criterion in df.columns:
        color_dict = create_color_mapping(df[color_criterion])

    for _, row in df.iterrows():
        hex_color = get_color(row, color_criterion, color_dict)

        # Usamos CircleMarker para soportar el color hexadecimal
        folium.CircleMarker(
            location=[row[column_of_latitude], row[column_of_longitude]],
            radius=5,
            tooltip=str(row.get(id_column)),
            color=hex_color,
            fill=True,
            fill_color=hex_color,
            fill_opacity=1,
            opacity=0.8,
        ).add_to(target_map)


def create_map(df: pd.DataFrame, column_of_latitude:str="decimalLatitude",column_of_longitude:str="decimalLongitude") -> folium.Map:
    """
    Crea un mapa interactivo centrado en las coordenadas promedio de un DataFrame.

    Esta funcion inicializa un mapa de Folium y le agrega dos capas:
    una capa base satelital de Esri y una capa superpuesta de etiquetas
    de alta visibilidad proporcionada por CartoDB. Finalmente, incorpora
    un control de capas para permitir al usuario alternar entre ellas.

    Args:
        df (pd.DataFrame): DataFrame de pandas que contiene los datos espaciales.
            Debe incluir obligatoriamente las columnas 'lat' (latitud) y 'lon' (longitud).

    Returns:
        folium.Map: Objeto de mapa de Folium configurado con las capas
        y el control interactivo correspondientes.
    """

    # Calcular el centro del mapa basado en el promedio de latitud y longitud
    m = folium.Map(
        location=(df[column_of_latitude].mean(),df[column_of_longitude].mean()),
        zoom_start=4,
        max_bounds=True,
        min_lat=-90,
        max_lat=90,
        min_lon=-180,
        max_lon=180
        )

    # Configurar y agregar la capa satelital de Esri (mapa base)
    folium.TileLayer(
        tiles='https://server.arcgisonline.com/ArcGIS/rest/services/World_Imagery/MapServer/tile/{z}/{y}/{x}',
        attr='Esri',
        name='Satelital'
    ).add_to(m)

    # Configurar y agregar la capa de etiquetas de alta visibilidad (CartoDB)
    folium.TileLayer(
        tiles='https://{s}.basemaps.cartocdn.com/light_only_labels/{z}/{x}/{y}{r}.png',
        attr='&copy; <a href="https://www.openstreetmap.org/copyright">OpenStreetMap</a> contributors &copy; <a href="https://carto.com/attributions">CARTO</a>',
        name='Etiquetas Visibles'
    ).add_to(m)

    # Habilitar el widget de control para que el usuario pueda activar o desactivar capas
    folium.LayerControl().add_to(m)

    return m

def load_df(dataset:str) -> pd.DataFrame:
    """
    Esta funcion recibe el nombre de uno de los dataset y lo retorna en un dataframe
    considerando el encoding y el separador correspondiente.
    """

    if dataset not in ROOTS:
        raise KeyError(f'El dataset {dataset} no se encuentra entre los posibles datasets')

    file = ROOTS[dataset]
    encodingfile = ENCODINGS[dataset]
    separatorfile = SEPARATORS [dataset]

    if not file.exists():
        raise FileNotFoundError(f'No se encontró el archivo {file}')

    try:
        df = pd.read_csv(file,encoding=encodingfile,sep=separatorfile)
        return df
    
    except pd.errors.EmptyDataError:
        print(f'Error: el archivo {file} esta vacio')
        return pd.DataFrame()


def no_empty_file(path: Path) -> bool:
    """Verifica si el archivo esta vacio"""
    return path.exists() and path.stat().st_size > 0


def filter_multimedia_id(df: pd.DataFrame, id_col: str, record_id: str) -> pd.DataFrame:
    """
    Filtra un DataFrame de multimedia retornando unicamente las filas
    cuyo id coincide con el registro seleccionado.
    """
    return df[df[id_col].astype(str) == str(record_id).strip()]


def get_multimedia_xenocanto(df_multimedia: pd.DataFrame, record_id: str) -> pd.DataFrame:
    """
    Obtiene los archivos de sonido de Xeno-Canto para un registro dado.
    Filtra por id y luego descarta espectrogramas y oscillogramas,
    retornando unicamente las filas de tipo Sound.
    """
    # Cruce por id entre el dataset core y el multimedia
    media = filter_multimedia_id(df_multimedia, "CoreId", record_id)
    # Filtramos unicamente los sonidos, descartando StillImage (espectrogramas/oscillogramas)
    return media[media["type"] == "Sound"]


def get_multimedia_inaturalist(df_multimedia: pd.DataFrame, record_id: str) -> pd.DataFrame:
    """
    Obtiene las fotos de iNaturalist para un registro dado.
    Filtra por id retornando unicamente las filas de tipo StillImage.
    """
    # Cruce por id entre el dataset core y el multimedia
    media = filter_multimedia_id(df_multimedia, "id", record_id)
    # Filtramos unicamente las imagenes
    return media[media["type"] == "StillImage"]


def show_multimedia_xenocanto(df_media: pd.DataFrame) -> None:
    """
    Muestra un reproductor de audio por cada sonido disponible
    para la ocurrencia seleccionada de Xeno-Canto.
    Recibe el DataFrame ya filtrado con los sonidos del registro.
    """
    if df_media.empty:
        st.info("No hay archivos de sonido para esta ocurrencia.")
        return

    st.subheader(f"Sonidos ({len(df_media)})")
    # Iteramos sobre cada sonido y renderizamos un reproductor
    for _, fila in df_media.iterrows():
        st.audio(fila["accessURI"])


def show_multimedia_inaturalist(df_media: pd.DataFrame) -> None:
    """
    Muestra cada foto disponible para la ocurrencia seleccionada de iNaturalist
    en una grilla de hasta tres columnas.
    Recibe el DataFrame ya filtrado con las fotos del registro.
    """
    if df_media.empty:
        st.info("No hay fotos para esta ocurrencia.")
        return

    st.subheader(f"Fotos ({len(df_media)})")
    # Creamos hasta 3 columnas segun la cantidad de fotos disponibles
    cols = st.columns(min(len(df_media), 3))
    # Distribuimos las fotos entre las columnas con modulo
    for i, (_, fila) in enumerate(df_media.iterrows()):
        with cols[i % 3]:
            st.image(fila["identifier"], use_container_width=True)


def show_multimedia_info(record_id, dataset_name: str) -> None:
    """
    Lee el id del registro seleccionado en el mapa,
    carga el archivo multimedia correspondiente al dataset activo,
    realiza el cruce por id y delega la visualizacion a la funcion especifica.
    """
    if not record_id:
        st.info("Seleccioná un punto en el mapa para ver el contenido multimedia.")
        return

    # Usamos dataset_name para saber qué archivo cargar
    if dataset_name == "raw_xeno-canto_dataset" or dataset_name == "processed_xeno-canto_dataset":
        df_multimedia = load_df("xenocanto_multimedia")
        # Usamos record_id para buscar el registro exacto
        media = get_multimedia_xenocanto(df_multimedia, record_id)
        show_multimedia_xenocanto(media)

    elif dataset_name == "raw_inature_dataset" or dataset_name == "processed_inature_dataset":
        df_multimedia = load_df("inaturalist_multimedia")
        media = get_multimedia_inaturalist(df_multimedia, record_id)
        show_multimedia_inaturalist(media)

    else:
        # Por si el usuario elige IADIZA, que entiendo no tiene multimedia separada
        st.info("El dataset seleccionado no posee registros multimedia asociados.")


def transcript_dataset(key_raw, dictionary):
    """
    Esta funcion se encarga de copiar los datos de un dataset raw a uno processed
    Retorna un fstring con el resultado de la operacion
    """

    # Cambiar 'raw_' por 'processed_' en el nombre de la clave
    key_processed = key_raw.replace("raw_", "processed_")
    try:
        # Obtener las rutas desde ROOTS y hacer la copia
        shutil.copyfile(dictionary[key_raw], dictionary[key_processed])
        return f"Se copiaron los datos del diccionario raw al procesado, selecciona en el sidebar el datset procesado correspondiente para poder continuar."
    except Exception as e:
        return f"No se pudo transcibir el dataset debido al error {e}"