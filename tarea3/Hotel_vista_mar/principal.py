from hotel import *
from cliente import Cliente
from pago import Pago

# ======== MENÚ INTERACTIVO ========

"""
Comentarios referentes al programa.

El archivo principal llama a los demás módulos, en este caso los principales que son hotel, cliente y pago.
El menú está diseñado para que un usuario pueda:
    - Ver si hay habitaciones disponibles (opción 1).
    - Ver los empleados que trabajan en el hotel (opción 2).
La idea principal del menú es que el usuario pueda hacer una reserva de habitación, la cual será guardada
en la base de datos db_reservas.json. También puede cancelar la reserva si así lo desea, dejando la habitación disponible.

Dentro de la carpeta 'database' se encuentran:

    db_empleados.json:
        Aquí se guarda la información de los empleados: su nombre, ID y el salario que perciben.
        En caso de que haya nuevos ingresos, estos serán agregados a la base de datos, pero para eso
        se debe hacer dentro del archivo hotel.py.
        (Futuras mejoras: se podría incluir más información como email o teléfono, en caso de que
        los clientes tengan dudas respecto al hospedaje. Cabe resaltar que hay información relevante
        si accedemos a la opción 6).

    db_habitaciones.json:
        Esta base de datos guarda el estado de todas las habitaciones del hotel y se importa
        a la lista temporal de la clase Hotel.
        Cada vez que el programa se cierra, se hace una reserva o se cancela una, se modificará
        la lista temporal y se copiará esa información a la base de datos.
        Al salir del programa, las listas pueden eliminarse, pero la información en 'database' no.
        Cada vez que se inicia el programa principal, esta información se vuelca nuevamente en
        la lista de habitaciones de la clase Hotel, para que los usuarios accedan y observen
        qué habitaciones quedan disponibles.

    db_pagos.json:
        Base de datos que guarda toda la información referente a transacciones, ya sea vía efectivo o tarjeta,
        con su ID correspondiente.

    db_reservas.json:
        Base de datos que guarda toda la información referente a las reservas realizadas por los clientes.
        En caso de que se quiera cancelar una reserva, esta puede buscarse (ya que cada una tiene un número ID único)
        para poder cancelarla.
"""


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
            nombre_cliente = str(input("Nombre del cliente: "))
            email_cliente = str(input("Email del cliente: "))
            cliente = Cliente(id_cliente, nombre_cliente, email_cliente)

            # Método de pago
            metodo_pago = input("Método de pago (Tarjeta / Efectivo): ")
            pago = Pago(id_pago_global, total, metodo_pago)
            pago.procesar_pago()
            id_pago_global += 1

            # Crear reserva
            reserva = cliente.reservar_habitacion(fecha_inicio, fecha_fin, habitacion)
            hotel.agregar_reserva(reserva)
            hotel.guardar_reservas_en_db(reserva)
            hotel.cambiar_estado_habitaciones_en_db()

        except Exception as e:
            print(f"Error: {e}")

    elif opcion == "4":
        print("\n== Cancelar reserva ==")
        try:
            id_res = int(input("Ingrese el ID de la reserva a cancelar: "))
            reserva = hotel.buscar_reserva_por_id(id_res)
            if reserva:
                reserva.cancelar_reserva()
                hotel.guardar_reservas_en_db(reserva)
                hotel.cambiar_estado_habitaciones_en_db()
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



"""
Nota sobre la ausencia de clases abstractas:

En este proyecto se decidió no implementar clases abstractas ni métodos abstractos.
El motivo es que, tras analizar la estructura del programa y el alcance del sistema,
concluí que no era necesario obligar a las clases (Empleado, Cliente, Reserva, etc.)
a heredar de una clase base con métodos abstractos.

- El proyecto no posee una jerarquía profunda ni múltiples subclases que compartan
  interfaces obligatorias que deban implementarse de forma diferente.
- Cada clase está bien acotada a su responsabilidad sin requerir contratos
  abstractos para garantizar consistencia.
- Evité incurrir en sobreingeniería: añadir complejidad sin aportar ventajas claras
  en un sistema que es funcional y mantenible con clases concretas.

Para futuros escenarios, si el sistema crece y aparecen más tipos de usuarios
(conserjes, proveedores, gerentes, etc.), podría ser pertinente definir una clase abstracta,
por ejemplo 'Persona' o 'Usuario', con métodos como mostrar_info() para asegurar
que todas las subclases implementen un comportamiento común.

Por ahora, priorize un diseño directo, simple y completamente funcional,
apropiado para el tamaño y los objetivos del proyecto.
"""
