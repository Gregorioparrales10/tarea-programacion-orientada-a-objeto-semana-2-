class Automovil:
    def __init__(self, marca, modelo, color, velocidad):
        self.marca = marca
        self.modelo = modelo
        self.color = color
        self.velocidad = velocidad

    def acelerar(self):
        self.velocidad += 20
        print(f"El {self.marca} {self.modelo} aceleró a {self.velocidad} km/h.")

    def mostrar_informacion(self):
        print("Información del automóvil:")
        print(f"Marca: {self.marca}")
        print(f"Modelo: {self.modelo}")
        print(f"Color: {self.color}")
        print(f"Velocidad: {self.velocidad} km/h")
        print("----------------------------")


auto1 = Automovil("Toyota", "Corolla", "Rojo", 60)
auto2 = Automovil("Chevrolet", "Spark", "Negro", 40)

auto1.mostrar_informacion()
auto2.mostrar_informacion()

auto1.acelerar()
auto2.acelerar()
