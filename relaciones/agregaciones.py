# Agregacion

class Libro:

    def __init__(self, att_titulo, att_autor) -> None:
        self.titulo = att_titulo
        self.autor = att_autor

class Biblioteca:

    def __init__(self) -> None:
        self.libros: list [Libro] = []

    def agregar_libros(self, libro: Libro):
        self.libros.append(libro)

libro1 = Libro("1984", "George Orwell")
libro2 = Libro("Cien años de soledad", "Gabriel Garcia Marquez")

biblioteca = Biblioteca()

biblioteca.agregar_libros(libro1)
biblioteca.agregar_libros(libro2)
indice = 0
for libro in biblioteca.libros:
    print(f"Libro {indice+1} titulo: {libro.titulo}. Autor: {libro.autor}")
    indice +=1