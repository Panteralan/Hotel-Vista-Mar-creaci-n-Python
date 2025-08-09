# ASOCIACION:

class Departamento:
    def __init__(self, nombre, cod) -> None:
        self.nombre = nombre
        self.codigo = cod
        self.profesores = []

class Profesor:
    def __init__(self, nombre) -> None:
        self.nombre = nombre
        self.departamento = Departamento = None

    def asignar_departamento(self, obj_departamento: Departamento):
        self.departamento = obj_departamento
        obj_departamento.profesores.append(self)

# Creando departamento y profesores
departamento1 = Departamento("Ciencias Computacionales", "0023")
profesor1 = Profesor("Dra. Ana Torres")
profesor2 = Profesor("Ing. Alan Placeres")

# Asociar profesores con departamentos
profesor1.asignar_departamento(departamento1)
profesor2.asignar_departamento(departamento1)

print(profesor1.nombre)
print(profesor2.nombre)
print(departamento1.codigo)
print(profesor1.departamento.nombre)

for profesor in departamento1.profesores:
    print(profesor.nombre)