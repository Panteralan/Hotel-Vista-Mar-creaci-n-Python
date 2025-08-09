from habitacion import *
from empleado import *
from reserva import *
import json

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
    
    def guardar_reservas_en_db(self, reserva: Reserva):
        data = []
        for reserva in self.__reservas:
            data.append({
                "id": reserva.obtener_id(),
                "fecha_inicio": str(reserva.obtener_fecha_inicio()),
                "fecha_fin": str(reserva.obtener_fecha_fin()),
                "estado": reserva.obtener_estado(),
                "habitacion": reserva.obtener_hab_reserva().get_numero()
            })
        with open("database/db_reservas.json", "w") as file:
            json.dump(data, file, indent=4)

    def cargar_reservas_desde_bd(self):
        try:
            with open("database/db_reservas.json", "r") as file:
                reservas_json = json.load(file)
        except FileNotFoundError:
            reservas_json = []

        for r in reservas_json:
            # Buscar la habitación asociada
            habitacion = next((h for h in self.__habitaciones if h.get_numero() == r["habitacion"]), None)
            if habitacion:
                nueva_reserva = Reserva(
                    date.fromisoformat(r["fecha_inicio"]),
                    date.fromisoformat(r["fecha_fin"]),
                    habitacion,
                    r["estado"]
                )
                self.__reservas.append(nueva_reserva)
    
    def agregar_habitacion(self, habitacion: Habitacion):
        """
            Añade una nueva habitación la base de datos del hotel.
        """
        futura_habitacion = habitacion
        try:
            with open("database/db_habitaciones.json", "r") as file:
                habitaciones = json.load(file)
        except FileNotFoundError:
            habitaciones = []
        
        # Verificamos si ya existe la habitacion.
        existe = any(
            a["numero"] == habitacion.get_numero() 
            for a in habitaciones
        )

        if existe:
            # print("La habitación ya existe.")
            pass
        else:
            habitaciones.append({
                "numero": futura_habitacion.get_numero(),
                "tipo": futura_habitacion.get_tipo(),
                "estado": futura_habitacion.get_estado()
            })

            with open("database/db_habitaciones.json","w") as file:
                json.dump(habitaciones, file, indent=4)

            # print("Habitacion registrada en la base de datos.")
    

    def agregar_empleado(self, empleado: Empleado):
        """
            Añade un empleado la base de datos del Hotel.
        """
        futuro_empleado = empleado
        try:
            with open("database/db_empleados.json", "r") as file:
                empleados = json.load(file)
        except FileNotFoundError:
            empleados = []
        
        # Verificamos si ya existe el empleado.
        existe = any(
            e["id"] == empleado.get_id() 
            for e in empleados
        )

        if existe:
            pass
            #print("El empleado ya está registrado.")
        else:
            empleados.append({
                "id": empleado.get_id(),
                "nombre": empleado.get_nombre(),
                "salario": empleado.get_salario()
            })

            with open("database/db_empleados.json","w") as file:
                json.dump(empleados, file, indent=4)

            # print("Empleado registrado correctamente en la base de datos.")


    def listar_habitaciones(self):
        """
        Lista toda la información de las habitaciones actuales del hotel (en memoria).
        """
        if not self.__habitaciones:
            print("No hay habitaciones registradas.")
        else:
            for h in self.__habitaciones:
                print(h.ver_info_hab())

    def ver_info_hotel(self):
        """
        Retorna una cadena con el nombre, dirección y detalles del hotel.
        """
        return (f"Hotel {self.__nombre}.\n"
            f"Dirección: {self.__direccion}.\n"
            f"El hotel está constituido por 36 habitaciones climatizadas, con baño, jacuzzi, cocina y balcón.\n"
            f"En el 5to piso se encuentra la sala VIP, la cual puede utilizarse con responsabilidad. "
            f"Allí disponen de piscina climatizada y barbacoa.\n"
            f"El hotel consta de 2 pisos (1º y 2º) con habitaciones simples (dos camas individuales), "
            f"y 2 pisos (3º y 4º) con habitaciones dobles (cama matrimonial).\n"
            f"El costo total se calcula multiplicando los días de estadía por la tarifa diaria básica, "
            f"que es de USD 100.\n"
            f"Se permiten reservas de hasta un máximo de 15 días.")


    def listar_empleados(self):
        """
        Muestra la lista de todos los trabajadores del hotel (en memoria).
        """
        if not self.__empleados:
            return print("No hay empleados registrados.")
        else:
            for e in self.__empleados:
                print("--------------------------------------")
                e.info_empleado()
                print("--------------------------------------")

    def cargar_empleados_desde_bd(self):
        try:
            with open("database/db_empleados.json", "r") as file:
                empleados_json = json.load(file)
        except FileNotFoundError:
            empleados_json = []

        for e in empleados_json:
            obj_emp = Empleado(e["id"], e["nombre"], e["salario"])
            self.__empleados.append(obj_emp)

    def cargar_habitaciones_desde_bd(self):
        self.__habitaciones = []
        try:
            with open("database/db_habitaciones.json", "r") as file:
                habitaciones_json = json.load(file)
        except FileNotFoundError:
            habitaciones_json = []

        for hab in habitaciones_json:
            obj_hab = Habitacion(hab["numero"], hab["tipo"],hab["estado"])
            self.__habitaciones.append(obj_hab)


    def cambiar_estado_habitaciones_en_db(self):
        """
            Actualizamos la base de datos de las habitaciones
        """
        data = []
        for hab in self.__habitaciones:
            data.append({
                "numero": hab.get_numero(),
                "tipo": hab.get_tipo(),
                "estado": hab.get_estado()
            })
        with open("database/db_habitaciones.json", "w") as file:
            json.dump(data, file, indent=4)


from datetime import date

# ======== CONFIGURACIÓN INICIAL ========
hotel = Hotel("VistaMar", "Rambla 123")

# Crear habitaciones
for num in range(101, 110):
    hotel.agregar_habitacion(Habitacion(num, "simple"))

for num in range(201, 210):
    hotel.agregar_habitacion(Habitacion(num, "siemple"))

for num in range(301, 310):
    hotel.agregar_habitacion(Habitacion(num, "doble"))

for num in range(401, 410):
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

hotel.cargar_empleados_desde_bd()
hotel.cargar_habitaciones_desde_bd()
hotel.cargar_reservas_desde_bd()