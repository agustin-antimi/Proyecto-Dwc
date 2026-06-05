import os
from pathlib import Path

# BASE_DIR es la ruta absoluta al directorio donde esta guardado config.py
# resolve() elimina cualquier ambiguedad y asegura la ruta completa en cualquier OS
BASE_DIR = Path(os.path.abspath(__file__)).resolve().parent

# Diccionario con todas las rutas del proyecto
ROOTS = {
    "raw_iadiza_dataset": BASE_DIR / "raw_datasets" / "raw_iadiza_dataset.csv",
    "raw_inature_dataset": BASE_DIR / "raw_datasets" / "raw_inature_dataset.csv",
    "raw_xeno-canto_dataset": BASE_DIR / "raw_datasets" / "raw_xeno-canto_dataset.csv",
    "processed_iadiza_dataset": BASE_DIR
    / "processed_datasets"
    / "processed_iadiza_dataset.csv",
    "processed_inature_dataset": BASE_DIR
    / "processed_datasets"
    / "processed_inature_dataset.csv",
    "processed_xeno-canto_dataset": BASE_DIR
    / "processed_datasets"
    / "processed_xeno-canto_dataset.csv",
    "logs": BASE_DIR / "operations.log",
    "inaturalist_multimedia": BASE_DIR / "multimedia" / "media.csv",
    "xenocanto_multimedia": BASE_DIR / "multimedia" / "Multimedia.txt",
    "page01_inicio": BASE_DIR / "pages" / "01_inicio.py",
    "page02_estado_del_sistema": BASE_DIR / "pages" / "02_estado_del_sistema.py",
    "page03_busqueda": BASE_DIR / "pages" / "03_busqueda.py",
    "page04_visualizacion": BASE_DIR / "pages" / "04_visualizacion.py",
    "page05_gestion_de_registros": BASE_DIR / "pages" / "05_gestion_de_registros.py",   
    "page_06_exploracion_de_datasests": BASE_DIR / "pages" / "06_exploracion_de_datasets.py",
    "page07_ficha_de_datos": BASE_DIR / "pages" / "07_ficha_de_datos.py",
}

# Nombres de columnas del archivo de logs
LOG_COLUMNS = ["fecha_hora", "funcion", "tipo", "registros", "error"]

# Encabezado del archivo de logs (primera línea)
LOG_HEADER = ",".join(LOG_COLUMNS) + "\n"

# Bucle para crear las carpetas automaticamente de forma segura
for name, root in ROOTS.items():
    # crea la carpeta si no existe
    root.parent.mkdir(parents=True, exist_ok=True)
    # evita sobreescribir si ya existe
    if not root.exists():
        # crea el archivo vacío
        root.touch()
        # Si el archivo es el logs se crea el encabezado.
        if name == "logs":
            root.write_text(LOG_HEADER, encoding="utf-8")


# Diccionario que contiene el encoding de cada dataset:

ENCODINGS = {
    "raw_iadiza_dataset": "utf-8",
    "raw_inature_dataset": "utf-8",
    "raw_xeno-canto_dataset": "utf-8",
    "processed_iadiza_dataset": "utf-8",
    "processed_inature_dataset": "utf-8",
    "processed_xeno-canto_dataset": "utf-8",
    "inaturalist_multimedia":"utf-8",
    "xenocanto_multimedia":"utf-8"
}

SEPARATORS = {
    "raw_iadiza_dataset": "\t",
    "raw_inature_dataset": ",",
    "raw_xeno-canto_dataset": ",",
    "processed_iadiza_dataset": "\t",
    "processed_inature_dataset": ",",
    "processed_xeno-canto_dataset": ",",
    "inaturalist_multimedia": ",",
    "xenocanto_multimedia": ","
}


MAIN_FIELDS = {
    "raw_iadiza_dataset": ["organismQuantity", "sex","eventDate","countryCode","scientificName","kingdom","decimalLatitude","decimalLongitude","coordinateUncertaintyInMeters"],
    "raw_inature_dataset": ["institutionCode", "eventDate","countryCode","taxonID","scientificName","kingdom","decimalLatitude","decimalLongitude","coordinateUncertaintyInMeters"],
    "raw_xeno-canto_dataset": ["genus","kingdom","country","eventDate","sex","lifeStage","longitudeDecimal","latitudeDecimal"],
    "processed_iadiza_dataset": ["organismQuantity", "sex","eventDate","countryCode","scientificName","kingdom","decimalLatitude","decimalLongitude","coordinateUncertaintyInMeters"],
    "processed_inature_dataset": ["institutionCode", "eventDate","countryCode","taxonID","scientificName","kingdom","decimalLatitude","decimalLongitude","coordinateUncertaintyInMeters"],
    "processed_xeno-canto_dataset": ["genus","kingdom","country","eventDate","sex","lifeStage","longitudeDecimal","latitudeDecimal"]
}


DATASET_COORDINATES = {
    "raw_iadiza_dataset": ["gbifID", "decimalLatitude", "decimalLongitude"],
    "raw_inature_dataset": ["id", "decimalLatitude", "decimalLongitude"],
    "raw_xeno-canto_dataset": ["id", "latitudeDecimal", "longitudeDecimal"],
    "processed_iadiza_dataset": ["gbifID", "decimalLatitude", "decimalLongitude"],
    "processed_inature_dataset": ["id", "decimalLatitude", "decimalLongitude"],
    "processed_xeno-canto_dataset": ["id", "latitudeDecimal", "longitudeDecimal"]
}


MAPEO = {
    "raw_iadiza_dataset": {"nombre_cientifico": "scientificName", "observador": "recordedBy",  "pais": "countryCode", "provincia": "stateProvince", "fecha": "eventDate"}, 
    "raw_inature_dataset": {"nombre_cientifico": "scientificName", "observador": "recordedBy",  "pais": "countryCode", "provincia": "stateProvince", "fecha": "eventDate"},
    "raw_xeno-canto_dataset": {"nombre_cientifico": "scientificName", "observador": "recordedBy",  "pais": "country", "provincia": "locality", "fecha": "eventDate"},
    "processed_iadiza_dataset": {"nombre_cientifico": "scientificName", "observador": "recordedBy",  "pais": "countryCode", "provincia": "stateProvince", "fecha": "eventDate"}, 
    "processed_inature_dataset": {"nombre_cientifico": "scientificName", "observador": "recordedBy",  "pais": "countryCode", "provincia": "stateProvince", "fecha": "eventDate"},
    "processed_xeno-canto_dataset": {"nombre_cientifico": "scientificName", "observador": "recordedBy",  "pais": "country", "provincia": "locality", "fecha": "eventDate"},
}
