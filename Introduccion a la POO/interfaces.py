from abc import ABC, abstractmethod

class Conferenciante(ABC):
    @abstractmethod
    def dar_conferencia(self):
        pass

class Profesor(ABC):
    def __init__(self, nombre):
        self.nombre = nombre

    @abstractmethod
    def enseñar(self):
        pass

    @abstractmethod
    def evaluar(self):
        pass

# Clases concretas que heredan de Profesor e implementan Conferenciante
class ProfesorTitular(Profesor, Conferenciante):
    def enseñar(self):
        print(f"{self.nombre} está impartiendo clases avanzadas.")

    def evaluar(self):
        print(f"{self.nombre} está evaluando tesis finales.")

    def dar_conferencia(self):
        print(f"{self.nombre} está dando una conferencia internacional.")

class ProfesorInterino(Profesor, Conferenciante):
    def enseñar(self):
        print(f"{self.nombre} está impartiendo clases regulares.")

    def evaluar(self):
        print(f"{self.nombre} está corrigiendo parciales.")

    def dar_conferencia(self):
        print(f"{self.nombre} está dando una charla en el campus.")

class ProfesorEmerito(Profesor, Conferenciante):
    def enseñar(self):
        print(f"{self.nombre} enseña solo ocasionalmente.")

    def evaluar(self):
        print(f"{self.nombre} participa en tribunales de honor.")

    def dar_conferencia(self):
        print(f"{self.nombre} ofrece conferencias magistrales.")

# --- Uso ---
p1 = ProfesorTitular("Dr. García")
p2 = ProfesorInterino("Lic. Pérez")
p3 = ProfesorEmerito("Dr. Ramírez")

for prof in [p1, p2, p3]:
    prof.enseñar()
    prof.evaluar()
    prof.dar_conferencia()