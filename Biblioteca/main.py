from Clases.Bibliotecario import Bibliotecario
from Clases.Lector import Lector
from Clases.Libro import Libro
from Clases.Usuario import Usuario


b1 = Bibliotecario("Analia","anali@gmail.com","admin")
print("---------------------------------")
print("---------------------------------")
print("---------------------------------")
print("Bienvenido al SGB (Sector de Gestion de Bibliotecas de la UDE)")
user_email = input("Ingrese su email:")
if user_email == b1.email:
    print(f"Bienvenida {b1.nombre}")
