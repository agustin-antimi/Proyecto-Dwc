from pathlib import Path

# BASE_DIR es la ruta absoluta al directorio donde esta guardado config.py
# resolve() elimina cualquier ambiguedad y asegura la ruta completa en cualquier OS
BASE_DIR = Path(__file__).resolve().parent

# Diccionario con todas las rutas del proyecto
ROOTS = {
    'raw_iadiza_dataset': BASE_DIR / 'raw_datsets'  / 'raw_iadiza_dataset',
    'raw_inature_dataset': BASE_DIR / 'raw_datsets'  / 'raw_inature_dataset',
    'raw_xeno-canto_dataset': BASE_DIR / 'raw_datsets' / 'raw_xeno-canto_dataset',
    'processed_iadiza_dataset': BASE_DIR / "processed_datasets" / 'processed_iadiza_dataset',
    'processed_inature_dataset': BASE_DIR / "processed_datasets" / 'processed_inature_dataset',
    'processed_xeno-canto_dataset': BASE_DIR / "processed_datasets" / 'processed_xeno-canto_dataset'
}