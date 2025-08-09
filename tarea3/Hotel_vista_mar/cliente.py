from reserva import Reserva
from datetime import date
from habitacion import *

# ========== Cliente ==========
class Cliente:
    """
        Clase Cliente.
        Atributos:
            __id(int): Número de identificación del cliente.
            __nombre(str): Nombre del cliente.
            __email(str): email del cliente.
    """
    def __init__(self, id_cliente: int, nombre: str, email: str):
        self.__id = id_cliente
        self.__nombre = nombre
        self.__email = email

    def reservar_habitacion(self, fecha_inicio: date, fecha_fin: date, habitacion: Habitacion):
        """
            Permite al cliente realizar una reserva sobre una habitación, si está disponible.
            Cambia el estado de la habitación y crea un objeto Reserva.
        """
        if habitacion.verificar_disponibilidad():
            habitacion.ocupar()
            reserva = Reserva(fecha_inicio, fecha_fin, habitacion, "confirmada")
            print(f"{self.__nombre} ha reservado la habitación {habitacion.obtener_numero_hab()}")
            return reserva
        else:
            print(f"La habitación {habitacion.obtener_numero_hab()} no está disponible para {self.__nombre}.")
            return None
        