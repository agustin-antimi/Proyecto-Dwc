import csv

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

### 3. Inserción de registros en datasets

### 4. Actualización de registros endatasets

### 5. Eliminación de registros en datasets

### 6. Registro de operaciones