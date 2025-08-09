# PADRE
class Vehiculo:
    
    def __init__(self, marca, modelo) -> None:
        self.marca = marca
        self.modelo = modelo


    def mostrar_info(self):
        print(f"Marca: {self.marca}, Modelo: {self.modelo}.")

# PADRE
class Electrico:
    def __init__(self,cap_bateria):
        self.cap_bateria = cap_bateria

    def mostrar_info(self):
        print(f"Capacidad de bateria: {self.cap_bateria} Kw.")

# HIJO

class Coche(Vehiculo):

    def __init__(self, marca, modelo, num_puertas) -> None: # Constructor de la clase Coche
        super().__init__(marca, modelo) # Constructor de la clase Vehiculo
        
        self.num_puertas = num_puertas

    def cant_puertas(self):
        print(self.num_puertas)

class MotoCicletas(Vehiculo):

    def __init__(self, marca, modelo, cilindraje):
        super().__init__(marca, modelo)

        self.cilindraje = cilindraje

    def mostrar_cilindraje(self):
        print(self.cilindraje)

class CocheElectrico(Coche, Electrico):
    def __init__(self, marca, modelo, num_puertas, cap_bateria):
        Coche.__init__(self, marca, modelo, num_puertas)
        Electrico.__init__(self, cap_bateria)

    def mostrar_info(self):
        Coche.mostrar_info(self)
        Electrico.mostrar_info(self)


# NIETO

class Camioneta(Coche):
    def __init__(self, marca, modelo, num_puertas, cap_carga):
        super().__init__(marca, modelo, num_puertas)

        self.cap_carga = cap_carga

    def mostrar_info(self):
        super().mostrar_info()
        print(f"Capacidad de carga: {self.cap_carga} kg")


camioneta = Camioneta("TTTT", "2022", 4, 350)
camioneta.mostrar_info()

'''
# Herencia Multiple
coche = CocheElectrico("RRRR", "2024", 2, 100)

coche.mostrar_info()

'''

'''
# Herencia simple
coche1 = Coche("Tesla", "2024", 4)
coche1.mostrar_info()
coche1.cant_puertas()

moto1 = MotoCicletas("Kauasaky","2023", 300)
moto1.mostrar_info()
moto1.mostrar_cilindraje()

'''
