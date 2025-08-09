from datetime import date
from habitacion import *
# ========== Reserva ==========
class Reserva:
    """
        Clase Reserva.
        Atributos:
            __id(int): Número de identificación de la reserva.
            __fecha_inicio(date): Fecha en la cual se hace el pédido aprobado.
            __fecha_fin(date): Fecha en la cual el cliente debé dejar la habitación.
            __estado(str): Marca el estado de la reserva pudiendo ser confirmada o cancelada.
    """
    _contador_id = 1  # atributo de clase

    def __init__(self, fecha_inicio: date, fecha_fin: date, habitacion: Habitacion, estado: str):
        self.__id = Reserva._contador_id
        Reserva._contador_id += 1
        self.__fecha_inicio = fecha_inicio
        self.__fecha_fin = fecha_fin
        self.__habitacion = habitacion
        self.__estado = estado

    def obtener_id(self):
        """
            Retorna el identificador único de la reserva.
        """
        return self.__id
    
    def obtener_fecha_inicio(self):
        return self.__fecha_inicio
    
    def obtener_fecha_fin(self):
        return self.__fecha_fin
    
    def obtener_hab_reserva(self):
        return self.__habitacion
    
    def obtener_estado(self):
        return self.__estado
    
    def confirmar_reserva(self):
        """
            Confirma la reserva del cliente en caso de que la habitación este disponible.
        """
        self.__estado = "confirmada"
        self.__habitacion.ocupar()
        print(f"Reserva número {self.__id} ha sido confirmada.")
    
    def cancelar_reserva(self):
        """
            Cancela la reserva del cliente.
        """
        self.__estado = "cancelado"
        self.__habitacion.liberar()
        print(f"Reserva {self.__id} ha sido cancelada. La habitación {self.__habitacion.ver_info_hab()} vuelve a estar disponible.")