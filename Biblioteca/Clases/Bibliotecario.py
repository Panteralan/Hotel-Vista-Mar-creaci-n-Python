from Clases.Usuario import Usuario
from Clases.Libro import Libro
import json


class Bibliotecario(Usuario):

    rol: str

    def __init__(self, nombre, email, rol):
        super().__init__(nombre, email)

        self. rol = rol

    def actualizar_datos(self, data: dict):
        """
        En este procedimiento se utiliza un bucle for que recorre los atributos
        (attr) y el nuevo valor (value) de la variable data en items.
        .items es un metodo que nos separa las llaves y el valor. La llave es el atributo,
        y el valor es value.
        Tambien usamos settattr, que necesita tres parametros, el objeto a editar, el atributo
        y el nuevo valor.

        """
        for attr, value in data.items():
            setattr(self,attr,value)
    

    # Metodo temporal
    def mostrar(self):
        print(f"Nombre: {self.nombre}")
        print(f"Email: {self.email}")
        print(f"Rol: {self.rol}")


    def registrar_libro(self, libro: Libro):

        # Leer el archivo de base de datos
        try:
            with open("H:/2025 NO ELIMINAR/COLEGIOS 2025/Python Cursos/POO/Biblioteca/database/db_libros.json", "r") as file:
                libros = json.load(file)
        
        except FileNotFoundError:
            libros = []

        libros.append(vars(libro))

        with open("H:/2025 NO ELIMINAR/COLEGIOS 2025/Python Cursos/POO/Biblioteca/database/db_libros.json", "w") as file:
            json.dump(libros,file, indent = 4)

    

    def eliminar_libro(self, ISBN: str):
        # Leer el archivo de base de datos
        try:
            with open("H:/2025 NO ELIMINAR/COLEGIOS 2025/Python Cursos/POO/Biblioteca/database/db_libros.json", "r") as file:
                libros = json.load(file)
        except FileNotFoundError:
            print("No pudimos leer el archivo")
            return False
        
        libros_actualizados = [libro for libro in libros if libro["ISBN"] != ISBN]

        if len(libros_actualizados) == len(libros):
            print("No se encontro el libro que intentabas eliminar")
            return False
        
        print(libros_actualizados)
        with open("H:/2025 NO ELIMINAR/COLEGIOS 2025/Python Cursos/POO/Biblioteca/database/db_libros.json", "w") as file:
            json.dump(libros_actualizados, file, indent=4)

"""
print("_______PRUEBA_______")

b1 = Bibliotecario("Analia","anali@gmail.com","admin")
b1.mostrar()
data = {
    "nombre": "Analia Unión",
    "email": "aniunion@gmail.com"
}
b1.actualizar_datos(data)
print("-------------------")
b1.mostrar()


l1 = Libro("12","TTTT","uuuu","2023")
l2 = Libro("123","ewrsdf","rr","3333")
b1.registrar_libro(l1)

Aclaraciones adiciónales:

Para la actualización de datos se utilizaron datos de tipo dict,
este metodo se utiliza para que sea mucho mas estructurada la actualización
de los mismos y no se tengan que estar haciendo muy a mano. Nos sirve
para cambiar varios atributos a la vez.
"""