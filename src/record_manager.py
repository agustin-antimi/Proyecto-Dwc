class Record:
    """
    Clase que representa un nuevo registro, de cualquiera de los dasets.

    Atributos:
        columns (dict): Cada key representa una de las columnas del dataset,
        en el cual este inistanciada la clase.

        Length (int): Retorna la cantidad de columnas.

    Metodos:
        __init__ : Constuctor de la clase. Setea todos los taributos en None

        add_values (dict) -> bool: Metodo para definir valores de los atributos

        columns :  Retorna una lista de los nombres de las columnas del registro

        values : Retorna una lista de los valores de las columnas del registro

        values_columns : Retorna un diccionario siendo las keys los nombres de las columnas, 
            y los values los valores.
    """

    def __init__(self, header: list):
        """
        El constructor recibe como parametro la lista de encabezados
        """
        # Crea los campos del registro con valor None
        self.columns = dict.fromkeys(header)
        
        # Longitud del diccionario
        self.length = len(self.columns)


    def add_values(self, atributes: dict) -> bool:
        """
        Recibe un diccionario donde las keys son el nombre del atributo, y los values el valor a asignar.

        Retorna un booleano siendo True en caso de que la asignacion sea exitosa, y False en caso de que haya un fallo o la columna no exista.
        Garantiza que los cambios se apliquen todos juntos (todo o nada).
        """
        try:
            # Comprobamos si las keys de los atributos son un subconjunto de las columnas validas
            if not set(atributes.keys()).issubset(self.columns.keys()):
                print(f"Alguna de los campos no estan dentro del header")
                return False
            
            # Si llegamos hasta aca, todas las keys son validas.
            self.columns.update(atributes)
            return True

        except Exception:
            # Captura cualquier error inesperado
            return False
        

    def columns(self) -> list:    
        """
        Retorna una lista con los nombres de todas las columnas.
        Extrae unicamente las keys del diccionario interno.
        """
        return list(self.columns.keys())


    def values(self) -> list:
        """
        Retorna una lista con todos los valores almacenados en las columnas.
        Extrae unicamente los values del diccionario interno.
        """
        return list(self.columns.values())


    def values_columns(self) -> dict:
        """
        Retorna un diccionario con una copia exacta de las columnas y sus valores actuales.
        Se usa copy() para evitar que modificaciones externas afecten la estructura original.
        """
        return self.columns.copy()