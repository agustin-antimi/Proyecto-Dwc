from pathlib import Path
import csv
import os


class DatasetManager:
    """
    La clase ayuda con el manejo de datasets.

    Atributos:
        path: obj Path que utilizara la instancia para realizar las operaciones
        pertinentes.

        delimiter: Sera el delimitador de campos del archivo csv.

        encoding: Metodo de decodificacion del archivo

    Metodos:
        __init__: Recibe un path, encoding y delimiter como parametro para
            usarlo como atributos, estos seran utilizados en el programa posteriormente.

        _setup_and_execute_csv: Configura los lectores/escritores CSV y ejecuta la funcion externa.
            Retorna False si falla la validacion, o el resultado de la funcion.

        replace: Este metodo recibe una funcion que sera ejecutada para procesar los datos.
            El archivo modificado reemplazara al original.
            Ademas acepta parametros posicionales (*args) y por nombre (**kwargs)
            para pasarselos directamente a la funcion.
            Parametros:
                function: Una funcion que recibe (iterator, writer) de csv.

        add_record: Recibe un objeto Record o una lista de objetos Record y los inserta al final del archivo.
    """

    def __init__(self, path: Path, encoding: str = "utf-8", delimiter: str = ","):
        """
        El constructor instanciara la clase con los atributos basicos para poder manipular
        un archivo csv.
        """
        self.delimiter = delimiter
        self.encoding = encoding
        self.path = path

    def _setup_and_execute_csv(
        self, original_file, temporal_file, function, *args, **kwargs
    ):
        """
        Configura los lectores/escritores CSV y ejecuta la funcion externa.
        Retorna False si falla la validacion, o el resultado de la funcion.
        """
        original_file_iterator = csv.DictReader(original_file, delimiter=self.delimiter)

        # Validacion de encabezados
        if not original_file_iterator.fieldnames:
            return False

        temporal_file_writer = csv.DictWriter(
            temporal_file,
            fieldnames=original_file_iterator.fieldnames,
            delimiter=self.delimiter,
        )
        temporal_file_writer.writeheader()

        # Inyectamos los parametros extra directamente a la funcion
        return function(original_file_iterator, temporal_file_writer, *args, **kwargs)

    def process(self, function, target_path=None, *args, **kwargs):
        """
        Este metodo procesa el archivo.
        Si target_path es None: Reemplaza el archivo original (in-place).
        Si se especifica target_path: Crea un nuevo archivo en esa ruta.
        """
        # SEGURO: Evitar que target_path sea el mismo archivo que el original.
        # Abrir el mismo archivo en modo "w" y "r" a la vez lo vacía inmediatamente.
        if target_path is not None and str(Path(target_path).resolve()) == str(
            Path(self.path).resolve()
        ):
            target_path = None

        # Determinamos si la operacion debe sobreescribir el original
        is_inplace = target_path is None

        # Si es in-place usamos un temporal, si no, usamos la ruta de destino
        output_path = str(self.path) + ".tmp" if is_inplace else target_path
        success = False

        try:
            with open(
                self.path, "r", encoding=self.encoding, newline=""
            ) as original_file, open(
                output_path, "w", encoding=self.encoding, newline=""
            ) as dest_file:

                success = self._setup_and_execute_csv(
                    original_file, dest_file, function, *args, **kwargs
                )

            if success is not False:
                # Si la operacion fue exitosa y era in-place, reemplazamos
                if is_inplace:
                    os.replace(output_path, self.path)

            else:
                # Si fallo la validacion, eliminamos el archivo creado
                if os.path.exists(output_path):
                    os.remove(output_path)

            return success

        except Exception as e:
            # Limpieza en caso de errores inesperados
            if os.path.exists(output_path):
                os.remove(output_path)

            raise e

    def read(self, function, *args, **kwargs):
        """
        Abre el archivo unicamente en modo lectura y ejecuta una funcion sobre los datos.
        No hace cambios ni procesa infomracion.

        Parametros:
            function: Una funcion que recibe (iterator, *args, **kwargs).
        """
        try:
            with open(self.path, "r", encoding=self.encoding, newline="") as file:
                iterator = csv.DictReader(file, delimiter=self.delimiter)

                # Validacion de encabezados
                if not iterator.fieldnames:
                    return False

                # Ejecutamos la funcion inyectando el iterador y los parametros extra
                return function(iterator, *args, **kwargs)

        except Exception as e:
            raise e

    def append_records(self, records) -> bool:
        """
        Recibe un objeto Record o una lista de objetos Record y los inserta al final del archivo.
        Realiza una unica validacion para asegurar que la estructura del Record
        coincida exactamente con la del archivo CSV.
        """
        # Si nos pasan un solo Record, lo metemos en una lista para unificar la logica
        if not isinstance(records, list):
            records = [records]

        try:
            # Obtenemos el encabezado del archivo CSV
            with open(self.path, "r", encoding=self.encoding, newline="") as f:
                reader = csv.DictReader(f, delimiter=self.delimiter)
                file_header = reader.fieldnames

            if not file_header:
                return False

            # Convertimos a set para comparar los encabezados sin importar el orden
            file_header_set = set(file_header)

            # Validamos que todos los Records coincidan con el encabezado del archivo
            for record in records:
                if set(record.columns.keys()) != file_header_set:
                    return False

            # Escribimos los registros validados en el archivo
            with open(self.path, "a", encoding=self.encoding, newline="") as f:
                writer = csv.DictWriter(
                    f, fieldnames=file_header, delimiter=self.delimiter
                )

                # Extraemos el valor de cada columna de cada objeto Record usando list comprehension
                writer.writerows([record.columns for record in records])

            return True

        except Exception:
            # Capturamos cualquier error de lectura/escritura
            return False
