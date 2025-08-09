class Persona:
    def __init__(self, att_name, att_age, att_gender):
        # Atributo privado con name mangling
        self.__name = att_name
        # Atributos públicos
        self.age = att_age
        self.gender = att_gender

    @property
    def name(self):
        """Getter para el nombre: permite acceder al atributo privado __name"""
        return self.__name

    @name.setter
    def name(self, value):
        """Setter con validación: solo asigna si el valor tiene más de 1 caracter"""
        if len(value) > 1:
            self.__name = value
        else:
            print("No puedes asignar este valor")

# Ejemplo de uso
p1 = Persona("Jesus", 22, "M")
print(p1.name)    # Imprime el nombre inicial
p1.name = "Jesus Felipe"  # Cambia el nombre si pasa validación
print(p1.name)
