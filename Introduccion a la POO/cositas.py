class Calculadora:
    def sumar(self, *args):
        if len(args) == 0:
            return 0
        elif len(args) == 1:
            return args[0]
        else:
            return sum(args)

calc = Calculadora()

print("Sumar sin argumentos:", calc.sumar())              # 0
print("Sumar un número:", calc.sumar(5))                  # 5
print("Sumar dos números:", calc.sumar(3, 4))             # 7
print("Sumar tres números:", calc.sumar(1, 2, 3))         # 6
print("Sumar muchos números:", calc.sumar(1, 2, 3, 4, 5)) # 15