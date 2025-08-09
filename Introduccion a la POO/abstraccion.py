from abc import ABC, abstractmethod

class Animal(ABC):
    def __init__(self, nombre, peso):
        self.nombre = nombre
        self.peso = peso

    def caminar(self):
        print(f"{self.nombre} está caminando...")

    def correr(self):
        print(f"{self.nombre} está corriendo!")

    @abstractmethod
    def hacer_sonido(self):
        pass  # Obligará a que cada subclase implemente este método

class Perro(Animal):
    def hacer_sonido(self):
        print(f"{self.nombre} dice: Guau!")

class Gato(Animal):
    def hacer_sonido(self):
        print(f"{self.nombre} dice: Miau!")

# --- Uso ---
fido = Perro("Fido", 12)
fido.caminar()
fido.hacer_sonido()

misifuz = Gato("Misifuz", 4)
misifuz.correr()
misifuz.hacer_sonido()