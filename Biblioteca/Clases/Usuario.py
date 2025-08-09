

from abc import ABC, abstractmethod


class Usuario(ABC):
    __ID: int
    nombre: str
    email: str

    def __init__(self, nombre, email):
        super().__init__()
        self.nombre = nombre
        self.email = email

    @abstractmethod
    def actualizar_datos(self):
        pass