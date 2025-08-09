from datetime import date

# ========== Habitacion ==========
class Habitacion:
    def __init__(self, numero: int, tipo: str):
        self.__numero = numero
        self.__tipo = tipo
        self.__estado = "disponible"

    def verificar_disponibilidad(self) -> bool:
        return self.__estado == "disponible"

    def ocupar(self):
        self.__estado = "ocupada"

    def liberar(self):
        self.__estado = "disponible"

    def __str__(self):
        return f"Habitación {self.__numero} ({self.__tipo}) - Estado: {self.__estado}"

    def get_numero(self):
        return self.__numero

# ========== Empleado ==========
class Empleado:
    def __init__(self, id_empleado: int, nombre: str, salario: float):
        self.__id = id_empleado
        self.__nombre = nombre
        self.__salario = salario

    def info_empleado(self):
        return f"Empleado {self.__nombre} (ID: {self.__id}) - Salario: ${self.__salario}"

# ========== Cliente ==========
class Cliente:
    def __init__(self, id_cliente: int, nombre: str, email: str):
        self.__id = id_cliente
        self.__nombre = nombre
        self.__email = email

    def reservar_habitacion(self, habitacion: Habitacion, fecha_inicio: date, fecha_fin: date):
        if habitacion.verificar_disponibilidad():
            habitacion.ocupar()
            reserva = Reserva(1, fecha_inicio, fecha_fin, habitacion, "confirmada")
            print(f"{self.__nombre} ha reservado la habitación {habitacion.get_numero()} del {fecha_inicio} al {fecha_fin}.")
            return reserva
        else:
            print(f"La habitación {habitacion.get_numero()} no está disponible para {self.__nombre}.")
            return None

# ========== Reserva ==========
class Reserva:
    def __init__(self, id_reserva: int, fecha_inicio: date, fecha_fin: date, habitacion: Habitacion, estado: str):
        self.__id = id_reserva
        self.__fecha_inicio = fecha_inicio
        self.__fecha_fin = fecha_fin
        self.__habitacion = habitacion
        self.__estado = estado

    def cancelar(self):
        self.__estado = "cancelada"
        self.__habitacion.liberar()
        print(f"Reserva {self.__id} ha sido cancelada. La habitación {self.__habitacion.get_numero()} vuelve a estar disponible.")

    def confirmar(self):
        self.__estado = "confirmada"
        print(f"Reserva {self.__id} ha sido confirmada.")

# ========== Pago ==========
class Pago:
    def __init__(self, id_pago: int, monto: float, metodo: str):
        self.__id = id_pago
        self.__monto = monto
        self.__metodo = metodo

    def procesar_pago(self):
        print(f"Procesando pago ID {self.__id}: ${self.__monto} mediante {self.__metodo}.")

# ========== Hotel ==========
class Hotel:
    def __init__(self, nombre: str, direccion: str):
        self.__nombre = nombre
        self.__direccion = direccion
        self.__habitaciones = []
        self.__empleados = []

    def agregar_habitacion(self, habitacion: Habitacion):
        self.__habitaciones.append(habitacion)

    def agregar_empleado(self, empleado: Empleado):
        self.__empleados.append(empleado)

    def listar_habitaciones(self):
        for h in self.__habitaciones:
            print(h)

    def listar_empleados(self):
        for e in self.__empleados:
            print(e.info_empleado())

    def __str__(self):
        return f"Hotel {self.__nombre} - Dirección: {self.__direccion}"

# ========== Ejemplo de uso ==========
hotel = Hotel("VistaMar", "Rambla 123, Montevideo")
for num in range(101, 106):
    hotel.agregar_habitacion(Habitacion(num, "doble"))

hotel.agregar_empleado(Empleado(1, "Carlos", 35000))
hotel.agregar_empleado(Empleado(2, "María", 37000))

print("\n🏨 Estado inicial del hotel")
print(hotel)
hotel.listar_habitaciones()
hotel.listar_empleados()

print("\n👤 Cliente realiza una reserva")
cliente1 = Cliente(1, "Alan", "alan@mail.com")
reserva1 = cliente1.reservar_habitacion(hotel._Hotel__habitaciones[0], date(2025,7,10), date(2025,7,15))

if reserva1:
    pago1 = Pago(1, 5000, "Tarjeta de crédito")
    pago1.procesar_pago()



cliente2 = Cliente(2, "Maria", "alan@mail.com")
reserva2 = cliente2.reservar_habitacion(hotel._Hotel__habitaciones[1], date(2025,7,10), date(2025,7,15))

if reserva2:
    pago2 = Pago(2, 5000, "Tarjeta de crédito")
    pago2.procesar_pago()
hotel.listar_habitaciones()