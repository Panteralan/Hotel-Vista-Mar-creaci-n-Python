class Estudiante:
    """
    Representa a un estudiante con su identificación, nombre, edad, semestre y notas.
    Atributos:
        identificacion (int): El número de indetificación del estudiante.
        nombre (str): El nombre completo del estudiante.
        edad (int): La edad del estudiante.
        semestre (int): El semestre actual en el que el estudiante está inscrito.
        notas (list): Una lista de calificaciónes del estudiante en sus cursos.
    Métodos implicitos en esta clase:
        obtener_promedio():
        ver_info()
    """
    identificacion: int
    nombre: str
    edad: int
    semestre: str
    notas: list

    def __init__(self, att_identificacion, att_nombre, att_edad, att_semestre, att_notas):
        self.identificacion = att_identificacion
        self.nombre = att_nombre
        self.edad = att_edad
        self.semestre = att_semestre
        self.notas = att_notas

    def obtener_promedio(self):
        """
        Calcula y retorna el promedio de las notas del estudiante.
        """
        if not self.notas:
            return 0
        return sum(self.notas) / len(self.notas)


    def ver_info(self):
        """
        Muestra la información detallada del estudiante, incluyendo identificación,
        nombre, edad, semestre y eel promedio de notas.
        """
        promedio = self.obtener_promedio()
        return (f"identificación: {self.identificacion}\n"
                f"Nombree: {self.nombre}\n"
                f"Edad: {self.edad}\n"
                f"Semestre: {self.semestre}\n"
                f"Promedio de Notas {promedio:.2f}")

estudiantes: list[Estudiante] = []

while True:
    # Menú principal de interacción con el usuario
    op = int(input("""Escoge alguna de las opcioónes
                   1. Ingresar datos
                   2. Ver promedio de un estudiante
                   3. Ver información de un estudiante
                   0. Salir
                   :"""))
    
    if op == 0:
        break

    if op == 1:
        identificacion = int(input("Ingrese ID: "))
        nombre = str(input("Ingrese nombre: "))
        edad = int(input("Ingrese edad: "))
        semestre = str(input("Ingrese (en palabras) el semetre que cursa: ")) + " semestre."
        print("Ingrese las 3 notas del estudiante: ")

        notas = []
        for i in range(3):
            notas.append(float(input(f"Ingrese la nota {i+1}: ")))
        
        estudiante = Estudiante(identificacion,nombre, edad, semestre, notas)

        estudiantes.append(estudiante)

    elif op == 2 or op == 3:
        identificacion = int(input("Ingrese ID: "))
        for estudiante in estudiantes:
            if estudiante.identificacion == identificacion:
                if op == 2:
                    print(f"{estudiante.nombre}: {estudiante.obtener_promedio():.2f}")
            else:
                print(estudiante.ver_info())
            break
        else:
            print("No se encontró un estudiante con esa ID.")
    
    else:
        pass