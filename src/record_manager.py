class Record:
    """
    Clase que representa un nuevo registro, de cualquiera de los dasets.

    Atributos:
        columns (dict): Cada key representa una de las columnas del dataset,
        en el cual este inistanciada la clase.

        length (int) : Retorna la cantidad de columnas.

    Metodos:
        __init__ : Constuctor de la clase. Setea todos los taributos en None

        add_values (dict) -> bool: Metodo para definir valores de los atributos
    """

    def __init__(self, header: list):
        """
        El constructor recibe como parametro la lista de encabezados
        """
        self.columns = {}
        self.length = 0

        for column in header:
            self.columns[column] = None
            self.length += 1


    def add_values(self, atributes: dict) -> bool:
        """
        Recibe un diccionario donde las keys son el nombre del atributo, y los values el valor a asignar.

        Retorna un booleano siendo True en caso de que la asignacion sea exitosa, y False en caso de que haya un fallo o la columna no exista.
        """
        try:
            for key, value in atributes.items():
                # Verificamos que la columna exista en la estructura inicial
                if key in self.columns:
                    self.columns[key] = value

                else:
                    return False
                    
            return True
            
        except Exception:
            # Captura cualquier error inesperado durante la iteracion o asignacion
            return False