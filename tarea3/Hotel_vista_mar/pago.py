import json
from datetime import date
# ========== Pago ==========
class Pago:
    def __init__(self, id_pago: int, monto: float, metodo: str):
        self.__id = id_pago
        self.__monto = monto
        self.__metodo = metodo

    # Metodos getters para Pago
    def get_id_pago(self):
        return self.__id
    
    def get_monto(self):
        return self.__monto
    
    def get_metodo(self):
        return self.__metodo
    

    def procesar_pago(self):
        """
            Simula el procesamiento del pago, mostrando su ID, monto y método utilizado. 
            Al finalizar el proceso de pago, se guardara la información dentro de la base de datos.
        """
        print(f"Procesando pago ID {self.__id}: ${self.__monto} mediante {self.__metodo}.")
        try:
            with open("database/db_pagos.json", "r") as file:
                pagos = json.load(file)
        except FileNotFoundError:
            pagos = []

        pagos.append({
            "id": self.get_id_pago(),
            "monto USD": self.get_monto(),
            "metodo": self.get_metodo(),
            "fecha": str(date.today())
        })

        with open("database/db_pagos.json","w") as file:
            json.dump(pagos,file, indent=4)