# comienzo de actividad 2 tiulado medios.py
from abc import ABC, abstractmethod
class Medio(ABC):
    """
    Clase abstracta que representa un medio con atributos comunes:
        titulo (str): Título del medio.
        autor (str): Autor o creador.
        fecha (str): Fecha de publicación.
    """

    def __init__(self,titulo,autor,fecha):
        self.titulo = titulo
        self.autor = autor
        self.fecha = fecha

    @abstractmethod
    def describir(self):
        """
        Retorna detalles especificos del libro.
        """
        pass

# Clases Hijas

class Libro(Medio):
    """
    Clase que deriva de Medio e implementara métodos especificos.
    Sus atributos propios son:
        genero (str): genero del Libro.
        num_paginas (int): cantidad total de páginas del Libro.
    """

    def __init__(self, titulo, autor, fecha, genero, num_paginas):
        super().__init__(titulo, autor, fecha)
        self.genero = genero
        self.paginas = num_paginas

    def describir(self):
        print(f"Libro: {self.titulo} (Autor: {self.autor}, Publicado: {self.fecha})")
        print(f"Género: {self.genero}")
        print(f"Páginas: {self.paginas}")
        print()


class Revista(Medio):
    """
    Clase que deriva de Medio e implementara métodos especificos.
    Sus atributos propios son:
        tema (str): tema que trata de manera general la revista.
        periodicidad (str): Indica cada cuánto tiempo se publica (e.g. 'mensual', 'semanal').
    """

    def __init__(self, titulo, autor, fecha, tema, periodicidad):
        super().__init__(titulo, autor, fecha)
        self.tema = tema
        self.periodicidad = periodicidad

    def describir(self):
        print(f"Revista: {self.titulo} (Autor: {self.autor}, Publicado: {self.fecha})")
        print(f"Tema: {self.tema}")
        print(f"Periodicidad: {self.periodicidad}")
        print()


class Periodico(Medio):
    """
    Clase derivada de Medio e implementara metodos específicos.
    Sus atributos propios son:
        descripcion (str): descripcion del periodico, pudiendo ser noticias, futbol, etc.
        frecuencia_diaria (str): trata de comunicarnos si es diara o semanal la noticia.
    """

    def __init__(self, titulo, autor, fecha, descripcion, frecuencia_diaria):
        super().__init__(titulo, autor, fecha)    
        self.descripcion = descripcion
        self.frecuencia_diaria = frecuencia_diaria

    def describir(self):
        print(f"El periódico '{self.titulo}' trata principalmente de {self.descripcion}")
        print(f"Frecuencia: {self.frecuencia_diaria}")
        print(f"Autor: {self.autor}")
        print(f"Fecha de publicación: {self.fecha}")
        print()

# ==============================
# Instancias de Libros
# ==============================
l1 = Libro("1984", "George Orwell", "1949", "Distopía", 328)
l2 = Libro("El Hobbit", "J.R.R. Tolkien", "1937", "Fantasía", 310)
l3 = Libro("Cien Años de Soledad", "Gabriel García Márquez", "1967", "Realismo Mágico", 417)
l4 = Libro("Fahrenheit 451", "Ray Bradbury", "1953", "Ciencia Ficción", 249)
l5 = Libro("Don Quijote de la Mancha", "Miguel de Cervantes", "1605", "Novela", 863)

# ==============================
# Instancias de Revistas
# ==============================
r1 = Revista("National Geographic", "Varios", "2023", "Ciencia y naturaleza", "Mensual")
r2 = Revista("Time", "Varios", "2023", "Actualidad", "Semanal")
r3 = Revista("Forbes", "Varios", "2023", "Negocios", "Mensual")
r4 = Revista("Muy Interesante", "Varios", "2023", "Curiosidades científicas", "Mensual")
r5 = Revista("Rolling Stone", "Varios", "2023", "Música y cultura", "Mensual")

# ==============================
# Instancias de Periódicos
# ==============================
p1 = Periodico("El País", "Redacción", "2024", "Noticias generales", "Diaria")
p2 = Periodico("The New York Times", "Redacción", "2024", "Noticias internacionales", "Diaria")
p3 = Periodico("El Observador", "Redacción", "2024", "Economía y sociedad", "Diaria")
p4 = Periodico("Le Monde", "Redacción", "2024", "Actualidad europea", "Diaria")
p5 = Periodico("Marca", "Redacción", "2024", "Deportes", "Diaria")

# ==============================
# Array para demostrar polimorfismo
# ==============================
medios = [l1, l2, l3, l4, l5, r1, r2, r3, r4, r5, p1, p2, p3, p4, p5]

print("\n===== POLIMORFISMO: descripción de distintos medios =====")
for medio in medios:
    medio.describir()
