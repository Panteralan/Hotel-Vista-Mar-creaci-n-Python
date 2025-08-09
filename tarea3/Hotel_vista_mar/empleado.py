

# ========== Empleado ==========
class Empleado:
    """
        Clase Empleado.
        Atribuitos:
            __id(int): Número de identificación del empleado.
            __nombre(str): Nombre del empleado.
            __salario(float): Remuneración mensual que persive el funcionario del hotel.
    """
    def __init__(self, id_empleado: int, nombre: str, salario: float):
        self.__id = id_empleado
        self.__nombre = nombre
        self.__salario = salario

    # Metodos getters (ocultos)
    def get_id(self):
        return self.__id
    
    def get_nombre(self):
        return self.__nombre
    
    def get_salario(self):
        return self.__salario
    
    def info_empleado(self):
        """
            Retorna la información del funcionario del hotel.
        """
        print(f"Empleado ID: {self.__id}")
        print(f"Nombre: {self.__nombre}")
