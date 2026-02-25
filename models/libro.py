class Libro:
    """
    Representa un libro en la biblioteca personal
        atributos:
            id_libro(int): identificador de cada libro
            nombre(str): nombre que del libro
            categoria(str): la categoria en la que cae el libro 
            ruta(str): ubicacion exacta del libro
            grupo(str): conjunto de tipo de libros

    """
    def __init__(self,id_libro, nombre: str, categoria: 
        str, ruta: str) -> None:

        """
        Inicializa la clase Libro
            argumentos:
                id_libro(int): identificador del libro dado por el gestor
                nombre(str): nombre que del libro
                categoria(str): la categoria en la que cae el libro 
                ruta(str): ubicacion exacta del libro
                grupo(str): conjuntos de libros decidido por el usuario

        """
        self._id_libro = id_libro
        self.nombre = nombre
        self.categoria = categoria
        self.ruta = ruta
        self.grupo = "Ninguno"

    @property
    def id_libro(self)->int:
        """Permite leer el ID pero no modificarlo."""
        return self._id_libro

    def __str__(self)->str:
        """
        Imprime los atributos del Libro al ser llamado
            return -> str
        """
        return (
            f"Id: {self._id_libro}\n"
            f"Nombre: {self.nombre}\n"
            f"Categoria: {self.categoria}\n"
            f"Ruta: {self.ruta}\n"
            f"Grupo: {self.grupo}"
            )

    def actualizar_datos(self, nombre: str, categoria: str, 
        ruta: str) -> None:

        """
        Actualiza los datos basicos del libro
            Argumentos:
                nombre(str): nombre del ar
                categoria(str):
                ruta(str):
        """
        self.nombre = nombre
        self.categoria = categoria
        self.ruta = ruta

    def cambiar_grupo(self, grupo: str)-> None:
        """
        Agregar o cambiar la categoria de un libro
            Argumentos:
                grupo(str): Conjunto de libros que comparten cosas en comun
        """
        self.grupo = grupo

