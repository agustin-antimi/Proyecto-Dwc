import csv
from collections import Counter

### 1.  Lectura del dataset

### 2. validacion y calidad de datos
def cordinates_validation(records: csv.DictReader) -> list:
    """
    Esta funcion detecta registros donde exista decimalLatitude pero no 
    decimalLongitude y exista decimalLongitude pero no decimalLatitude. 
    Retorna la lista de los registros que no cumplan esa condicion
    """
    # Lista donde se alamcenan los registros incompletos.
    incomplete_records = []

    # iteracion sobre registros
    for record in records:
        lat = record.get('decimalLatitude')
        lon = record.get('decimalLongitude')
        
        # Evaluamos si el valor existe
        lat_exist = bool(lat and str(lat).strip())
        lon_exist = bool(lon and str(lon).strip())
        
        # Si la existencia de latitud es diferente a la de longitud
        # significa que falta uno de los dos
        if lat_exist != lon_exist:
            incomplete_records.append(record)
            
    return incomplete_records


def uncertantly_validation(records: csv.DictReader) -> list:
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
        # Obtenemos el valor del campo
        value_str = record.get('UncertaintyInMeters')

        try:
            # Intentamos convertir a float para validar que sea numerico
            value = float(value_str)

            # Validamos si es negativo o mayor a 100
            if value < 0 or value > 100:
                incomplete_records.append(record)

        except (ValueError, TypeError):
            # Si falla la conversion, el valor no es numerico o es nulo
            incomplete_records.append(record)

    return incomplete_records    


def count_distinct_values(records: list, column: str) -> int:
    """
    Esta función recibe un archivo y el nombre de una columna. Retorna
    la cantidad de valores distintos presentes en dicha columna. Si la
    columna no existe retorna se informa al usuario.
    """
    # Se verifica que existan datos y que la columna exista en la cabecera
    if not records or column not in records[0]:
        print("O bien la columna no existe en el dataset, o el mismo esta vacio")
        return 0

    # Se realiza un set comprehension para eliminar duplicados: retorna para cada fila el valor en la columna si encuentra la misma
    valores_unicos = {fila[column] for fila in records if column in fila}

    return len(valores_unicos)


def values_frequency(records: list, column: str) -> dict:
    """
    Esta función recibe un archivo y el nombre de una columna. Retorna
    un diccionario que informa la cantidad de veces que aparece cada
    valor en la columna.
    """
    if not records or column not in records[0]:
        return {}

    # Se utiliza Counter para contabilizar la cantidad de veces que aparece cada valor en la columna (Counter se aplica sobre una lista):
    frecuencias = Counter(fila[column] for fila in records if column in fila)

    return dict(frecuencias)


def cordinates_validation_longitud_latitude(records: list) -> tuple:
    """
    Esta función recibe un archivo y verifica que la longitud y latitud
    se encuentren en un rango de valores correctos. A su vez, verifica
    si existen valores que no pueden convertirse a numeros. Retorna en
    una tupla con el formato:
    tupla = (cantidad_invalidos,lista_registros_invalidos)
    --> Pendiente
    """
    registros_invalidos = []

    return


def detect_innapropiate_values(records: list, column: str, domain: list) -> list:
    """
    Esta función recibe un archivo, un conjunto de valores y una columna.
    Si se identifican valores que no corresponden al dominio de valores
    posibles, se guardan en una lista y se retornan.
    """
    if not records or column not in records[0]:
        return []

    innapropiate_values = set()

    for fila in records:
        valor = fila.get(column)
        if valor not in domain:
            innapropiate_values.add(valor)

    return list(innapropiate_values)


### 3. Inserción de registros en datasets

### 4. Actualización de registros endatasets

### 5. Eliminación de registros en datasets

### 6. Registro de operaciones
