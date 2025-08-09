# ========== Habitacion ==========
class Habitacion:
    """
        Clase habitación.
        Atributos:
            __numero(int): Información numerica de la habitación.
            __tipo(int): Si la habitación es doble, simple o triple.
            __estado(str): Marca si la habitación esta disponible, ocupada o en mantenimiento.
    """
    def __init__(self, numero: int, tipo: str):
        self.__numero = numero
        self.__tipo = tipo
        self.__estado = "disponible"
        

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

    def info_empleado(self):
        """
            Retorna la información del funcionario del hotel.
        """
        print(f"Empleado ID: {self.__id}.\n"
              f"Nombre: {self.__nombre}.\n"
              f"Salario: USD{self.__salario}.")
        pass
# ========== Reserva ==========
class Reserva:
    """
        Clase Reserva.
        Atributos:
            __id(int): Número de identificación de la reserva.
            __fecha_inicio(date): Fecha en la cual se hace el pédido aprobado.
            __fecha_fin(date): Fecha en la cual el cliente debé dejar la habitación.
            __estado(str): Marca el estado de la reserva pudiendo seer confirmada o cancelada.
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
        
# ========== Pago ==========
class Pago:
    def __init__(self, id_pago: int, monto: float, metodo: str):
        self.__id = id_pago
        self.__monto = monto
        self.__metodo = metodo

    def procesar_pago(self):
        """
            Simula el procesamiento del pago, mostrando su ID, monto y método utilizado.
        """
        print(f"Procesando pago ID {self.__id}: ${self.__monto} mediante {self.__metodo}.")


# ========== Hotel ==========

class Hotel:
    def __init__(self, nombre, direccion):
        self.__nombre = nombre
        self.__direccion = direccion
        self.__habitaciones = []
        self.__empleados = []
        self.__reservas = []  # array donde se almacenan TODAS las reservas

    def agregar_reserva(self, reserva):
        self.__reservas.append(reserva)

    def buscar_reserva_por_id(self, id_reserva):
        for r in self.__reservas:
            if r.obtener_id() == id_reserva:
                return r
        return None
    
    def agregar_habitacion(self, habitacion: Habitacion):
        """
            Añade una nueva habitación al hotel.
        """
        self.__habitaciones.append(habitacion)

    def agregar_empleado(self, empleado: Empleado):
        """
            Añade un empleado al staff del hotel.
        """
        self.__empleados.append(empleado)

    def listar_habitaciones(self):
        """
            Lista toda la información de las habitaciones actuales del hotel.
        """
        for h in self.__habitaciones:
            print(h.ver_info_hab())

    def listar_empleados(self):
        """
            Lista todos los empleados del hotel mostrando su información básica.
        """
        for e in self.__empleados:
            print(e.info_empleado())

    def ver_info_hotel(self):
        """
            Retorna una cadena con el nombre y la dirección del hotel.
        """
        return f"Hotel {self.__nombre}. - Dirección: {self.__direccion}."


from datetime import date

# ======== CONFIGURACIÓN INICIAL ========
hotel = Hotel("VistaMar", "Rambla 123")

# Crear habitaciones
for num in range(101, 109):
    hotel.agregar_habitacion(Habitacion(num, "simple"))

for num in range(201, 209):
    hotel.agregar_habitacion(Habitacion(num, "siemple"))

for num in range(301, 309):
    hotel.agregar_habitacion(Habitacion(num, "doble"))

for num in range(401, 409):
    hotel.agregar_habitacion(Habitacion(num, "doble"))

# Crear empleados
hotel.agregar_empleado(Empleado(1, "Dmitri Ivanov", 1200))
hotel.agregar_empleado(Empleado(2, "Tatiana Petrovna", 1200))
hotel.agregar_empleado(Empleado(3, "Oleh Shevchenko", 1200))
hotel.agregar_empleado(Empleado(4, "Kateryna Bondarenko", 1200))
hotel.agregar_empleado(Empleado(5, "Hans Müller", 1200))
hotel.agregar_empleado(Empleado(6, "John Williams", 1200))
hotel.agregar_empleado(Empleado(7, "Emily Johnson", 1200))
hotel.agregar_empleado(Empleado(8, "Michael Smith", 1200))

# ======== MENÚ INTERACTIVO ========

tarifa_diaria = 100
id_pago_global = 1  # para ir aumentando ID pagos


while True:
    print("\n==== MENÚ HOTEL VISTAMAR ====")
    print("1. Listar habitaciones")
    print("2. Listar empleados")
    print("3. Reservar habitación")
    print("4. Cancelar reserva")
    print("5. Ver todas las reservas")
    print("6. Ver información del Hotel")
    print("0. Salir")

    opcion = input("Elige una opción: ")

    if opcion == "1":
        print("\n== Habitaciones ==")
        hotel.listar_habitaciones()

    elif opcion == "2":
        print("\n== Empleados ==")
        hotel.listar_empleados()

    elif opcion == "3":
        print("\n== Nueva reserva ==")
        try:
            num_hab = int(input("Número de habitación a reservar: "))
            habitacion = next((h for h in hotel._Hotel__habitaciones if h.obtener_numero_hab() == num_hab), None)

            if not habitacion:
                print("No existe esa habitación.")
                continue
            elif not habitacion.verificar_disponibilidad():
                print("La habitación no está disponible.")
                continue

            fecha_inicio = date.fromisoformat(input("Fecha inicio (YYYY-MM-DD): "))
            fecha_fin = date.fromisoformat(input("Fecha fin (YYYY-MM-DD): "))
            dias = (fecha_fin - fecha_inicio).days

            if dias > 15 or dias <= 0:
                print("Solo se permiten reservas entre 1 y 15 días.")
                continue

            total = dias * tarifa_diaria
            print(f"El total por {dias} días es: USD {total}")

            # Datos del cliente
            id_cliente = int(input("ID del cliente: "))
            nombre_cliente = input("Nombre del cliente: ")
            email_cliente = input("Email del cliente: ")
            cliente = Cliente(id_cliente, nombre_cliente, email_cliente)

            # Método de pago
            metodo_pago = input("Método de pago (Tarjeta / Efectivo): ")
            pago = Pago(id_pago_global, total, metodo_pago)
            pago.procesar_pago()
            id_pago_global += 1

            # Crear reserva
            reserva = cliente.reservar_habitacion(fecha_inicio, fecha_fin, habitacion)
            hotel.agregar_reserva(reserva)

        except Exception as e:
            print(f"Error: {e}")

    elif opcion == "4":
        print("\n== Cancelar reserva ==")
        try:
            id_res = int(input("Ingrese el ID de la reserva a cancelar: "))
            reserva = hotel.buscar_reserva_por_id(id_res)
            if reserva:
                reserva.cancelar_reserva()
            else:
                print("No se encontró una reserva con ese ID.")
        except Exception as e:
            print(f"Error: {e}")

    elif opcion == "5":
        print("\n== Reservas registradas ==")
        for r in hotel._Hotel__reservas:
            print(f"ID: {r.obtener_id()} - Estado: {r._Reserva__estado} - Habitación: {r._Reserva__habitacion.obtener_numero_hab()}")

    elif opcion == "6":
        print(hotel.ver_info_hotel())

    elif opcion == "0":
        print("Gracias por usar Hotel VistaMar. ¡Hasta pronto!")
        break

    else:
        print("Opción no válida. Intenta de nuevo.")