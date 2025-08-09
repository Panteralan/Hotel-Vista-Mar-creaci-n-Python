# composicion

class Motor:
    def __init__(self, att_potencia) -> None:
        self.potencia = att_potencia

class Rueda:

    def __init__(self, att_tamano) -> None:
        self.tamano = att_tamano

class Automovil:

    def __init__(self, potencia, tamano_ruedas) -> None:
        self.motor = Motor(potencia) # Aqui vemos los caballos de fuerza para ponerle
        self.ruedas = [Rueda(tamano_ruedas) for _ in range(4)]

auto1 = Automovil(200,30)
auto2 = Automovil(120,22)

print(auto1.motor.potencia)
print(auto1.ruedas[0].tamano)