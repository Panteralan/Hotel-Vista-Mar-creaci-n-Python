
class Libro:

    ISBN: str
    titulo: str
    autor: str
    anio_publicacion: str
    estado: str


    def __init__(self,ISBN, titulo, autor, anio_publicacion, estado = 1):
        self.ISBN = ISBN
        self.titulo = titulo
        self.autor = autor
        self.anio_publicacion = anio_publicacion
        self.estado = estado
        
    def actualizar_libro(self):
        pass

    def mostrar(self):
        print(f"ISBN: {self.ISBN}")
        print(f"ESTADO: {self.estado}")


