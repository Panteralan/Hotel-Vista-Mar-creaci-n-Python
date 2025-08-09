class TarjetaCredito:
    def __init__(self,monto,moneda):
        self.monto = monto
        self.moneda = moneda

    def procesar_pago(self):
        print(f"Procesando el pago {self.moneda} {self.monto} - Tarjeta de credito.")

class PayPal:
    def __init__(self,monto,moneda):
        self.monto = monto
        self.moneda = moneda

    def procesar_pago(self):
        print(f"Procesando el pago {self.moneda} {self.monto} - PayPal.")

# Creo una lista de metodos de Pago

metodos_de_pago = [
    TarjetaCredito(2500, "$U"),
    TarjetaCredito(1000, "$U"),
    TarjetaCredito(500, "USD"),
    TarjetaCredito(320, "EUR"),
    PayPal(230,"$U"),
    PayPal(230,"$U"),
    PayPal(230,"$U")
]

for metodo in metodos_de_pago:
    metodo.procesar_pago()