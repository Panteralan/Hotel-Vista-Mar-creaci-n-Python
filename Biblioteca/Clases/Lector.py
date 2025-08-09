from Clases.Usuario import Usuario
from Clases.Libro import Libro
from datetime import date, timedelta
import random
import json


class Lector(Usuario):

    fecha_registro: str

    def __init__(self, nombre, email):
        super().__init__(nombre, email)

    def actualizar_datos(self, data: dict):
        for attr, value in data.items():
            setattr(self,attr,value)

    def realizar_prestamo(self, libros: list[Libro]):
        prestamo = Prestamo(att_lector=self, att_libros=libros)
        
        # Guardar en JSON inmediatamente
        try:
            with open("H:/2025 NO ELIMINAR/COLEGIOS 2025/Python Cursos/POO/Biblioteca/database/db_prestamos.json", "r") as file:
                prestamos = json.load(file)
        except FileNotFoundError:
            prestamos = []

    # Verificar si ya existe un préstamo igual
        existe = any(
            p["lector"]["email"] == self.email and
            p["libros"] == [{"ISBN": l.ISBN, "titulo": l.titulo} for l in libros] and
            p["fecha_prestamo"] == str(prestamo.fecha_prestamo)
            for p in prestamos
            )
        
        if existe:
            print("Este prestamo ya fue solicitado")
        else:

            prestamos.append({
            "ID": prestamo.ID_prestamo,
            "fecha_prestamo": str(prestamo.fecha_prestamo),
            "fecha_devolucion": str(prestamo.fecha_devolucion),
            "estado": prestamo.estado,
            "lector": {
                "nombre": self.nombre,
                "email": self.email
            },
            "libros": [{"ISBN": l.ISBN, "titulo": l.titulo} for l in libros]
        })

        with open("H:/2025 NO ELIMINAR/COLEGIOS 2025/Python Cursos/POO/Biblioteca/database/db_prestamos.json", "w") as file:
            json.dump(prestamos, file, indent=4)
        
        return prestamo
    
    def consultar_prestamos(self, email):
        try:
            with open("H:/2025 NO ELIMINAR/COLEGIOS 2025/Python Cursos/POO/Biblioteca/database/db_prestamos.json", "r") as file:
                prestamos = json.load(file)
        except FileNotFoundError:
            print("No hay préstamos registrados todavía.")
            return

        encontrado = False
        for prestamo in prestamos:
            if prestamo["lector"]["email"] == email:
                print(f"""
ID: {prestamo["ID"]}
Fecha de Préstamo: {prestamo["fecha_prestamo"]}
Fecha de Devolución: {prestamo["fecha_devolucion"]}
Libros:""")
                for libro in prestamo["libros"]:
                    print(f" - {libro['titulo']} (ISBN: {libro['ISBN']})")
            encontrado = True

        if not encontrado:
            print(f"No encontramos préstamos con el email: {email}")



class Prestamo:

    ID_prestamo: int
    fecha_prestamo: str
    fecha_devolucion: str
    estado: int
    libros: list [Libro]
    lector: Lector

    def __init__(self, att_lector, att_libros: list[Libro]):
        self.ID_prestamo = random.randint(1000,9999)
        self.fecha_prestamo = date.today()
        self.fecha_devolucion = date.today() + timedelta(weeks=1)
        self.estado = 1
        self.libros = att_libros
        self.lector = att_lector

    def registrar_devolucion(self, libro:Libro):
        pass



bd_prestamos: list [Prestamo] = []

lector1 = Lector("Belen Di Esteffano", "beludist@gmail.com")
libro1 = Libro("1203", "Robotica IBM", "Mike Rayze", "2024")
lector2 = Lector("Macarena Almeida","macaalmeida@gmail.com")
libro2 = Libro("3276","Arquitectura de Computadoras","Jaseon Brown, Alexa Madriovix","2024")

prestamo1 = lector1.realizar_prestamo([libro1])
prestamo2 = lector2.realizar_prestamo([libro1,libro2])
lector1.consultar_prestamos("beludist@gmail.com")
lector2.consultar_prestamos("macaalmeida@gmail.com")
"""
for prestamo in bd_prestamos:
    print("-----------------------")
    print(prestamo.ID_prestamo)
    print(prestamo.lector.nombre)
    print("-----------------------")
    """