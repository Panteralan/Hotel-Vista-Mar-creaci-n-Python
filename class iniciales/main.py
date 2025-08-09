# Declaración de la clase Persona con sus atributos y métodos
class Persona:
    """
    Representa a una persona con nombre, edad, altura y género.

    Atributos:
        nombre (str): Nombre de la persona.
        edad (int): Edad de la persona.
        altura (float): Altura en metros.
        genero (str): Género de la persona (M/F).

    Métodos:
        caminar(): Retorna un mensaje indicando que la persona está caminando.
    """
    nombre: str
    edad: int
    altura: float
    genero: str

    def __init__(self, att_nombre, att_edad, att_altura, att_genero):
        """
        Inicializa una nueva instancia de Persona.
        """
        self.nombre = att_nombre
        self.edad = att_edad
        self.altura = att_altura
        self.genero = att_genero

    def caminar(self) -> str:
        """
        Simula la acción de caminar.
        Returns:
            str: Mensaje indicando que la persona está caminando.
        """
        return f"Hola soy {self.nombre} y me encuentro caminando..."


# Lista para almacenar las personas ingresadas
personas_encuestadas = []

# Menú principal
while True:
    op = int(input("""Escoge
                   1. Ingresar datos
                   2. Ver listado de personas
                   0. Salir
                   : """))
    
    if op == 0:
        break

    if op == 1:
        nombre = str(input("Ingrese nombre: "))
        edad = int(input("Edad: "))
        altura = float(input("Altura: "))
        genero = str(input("Género (M/F): "))

        persona = Persona(nombre, edad, altura, genero)
        personas_encuestadas.append(persona)
    
    elif op == 2:
        for persona in personas_encuestadas:
            print(f"Nombre: {persona.nombre}\n"
                  f"Edad: {persona.edad}\n"
                  f"Género: {persona.genero}\n"
                  f"Altura: {persona.altura}\n")
