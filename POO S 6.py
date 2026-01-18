
# Marca de shampoo
# Clase base
class Shampoo:
    def __init__(self, marca, precio):
        # Encapsulación: atributos privados
        self.__marca = marca
        self.__precio = precio
    # Métodos getter (encapsulación)
    def get_marca(self):
        return self.__marca

    def get_precio(self):
        return self.__precio

    # Método setter
    def set_precio(self, precio):
        self.__precio = precio

    # Método que será sobrescrito (polimorfismo)
    def descripcion(self):
        return "Este es un shampoo"


# Clase derivada (herencia)
class ShampooDeNiñoCeroLagrimas (Shampoo):
    def __init__(self, marca, precio, nivel_efectividad):
        # Herencia: se llama al constructor de la clase base
        super().__init__(marca, precio)
        self.nivel_efectividad = nivel_efectividad

    # Polimorfismo: se sobrescribe el método descripcion
    def descripcion(self):
        return (
            f"Shampoo de niño cero lagrimas marca {self.get_marca()} "
            f"con efectividad nivel {self.nivel_efectividad}"
        )


# Clase de servicio (lógica del sistema)
class GestorShampoo:
    def mostrar_info(self, shampoo):
        # Polimorfismo: se ejecuta el método adecuado
        print(shampoo.descripcion())
        print(f"Precio: ${shampoo.get_precio()}")
# PROGRAMA PRINCIPAL
# Crear instancia de la clase derivada
shampoo1 = ShampooDeNiñoCeroLagrimas("Johnsons", 8.50 ,"Alta")

# Crear instancia del gestor
gestor = GestorShampoo()

# Mostrar información del shampoo
gestor.mostrar_info(shampoo1)
# Uso de encapsulación para actualizar el precio 
shampoo1.set_precio(10.00)
print("Precio actualizado: $", shampoo1.get_precio())