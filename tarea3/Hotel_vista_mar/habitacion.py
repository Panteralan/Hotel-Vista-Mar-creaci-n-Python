from datetime import date
import json
# ========== Habitacion ==========
class Habitacion:
    """
        Clase habitación.
        Atributos:
            __numero(int): Información numerica de la habitación.
            __tipo(int): Si la habitación es doble, simple o triple.
            __estado(str): Marca si la habitación esta disponible, ocupada o en mantenimiento.
    """
    def __init__(self, numero: int, tipo: str, estado="disponible"):
        self.__numero = numero
        self.__tipo = tipo
        self.__estado = estado
        

    def verificar_disponibilidad(self) -> bool:
        """
            Retorna un True en caso de que __estado contenga la palabra "disponible".
        """
        return self.__estado == "disponible"
    
    def ocupar(self):
        """
            Instancia que cambia el estado de la habitación a "ocupar".
        """
        self.__estado = "ocupar"

    def liberar(self):
        """
            Instancia que cambia el estado de la habitación a "disponible".
        """
        self.__estado = "disponible"

    def obtener_numero_hab(self):
        """
            Retorna el número de la habitación.
        """
        return self.__numero

    def ver_info_hab(self):
        """
            Procedimiento que retorna la información de la habitación siendo; numero, tipo y estado del mismo.
        """
        return f"Habitación {self.__numero} ({self.__tipo}) - Estado: {self.__estado}."
    
    # Metodos getters para habitacion (ocultos)
    def get_numero(self):
        return self.__numero
    
    def get_tipo(self):
        return self.__tipo
    
    def get_estado(self):
        return self.__estado