
# Clase que representa un vehículo
class Vehiculo:

    # Constructor y atributos
    def __init__(self, marca, modelo, color):
        self.marca = marca
        self.modelo = modelo
        self.color = color

    # Método para mostrar la información del vehículo
    def mostrar_informacion(self):
        print("Marca:", self.marca)
        print("Modelo:", self.modelo)
        print("Color:", self.color)

    # Método para encender el vehículo
    def encender(self):
        print("El vehículo", self.marca, self.modelo, "está encendido.")


# Creación de dos objetos diferentes
vehiculo1 = Vehiculo("Toyota", "Hilux", "Blanco")
vehiculo2 = Vehiculo("Chevrolet", "D-Max", "Rojo")


# Utilización del primer objeto
print("=== VEHÍCULO 1 ===")
vehiculo1.mostrar_informacion()
vehiculo1.encender()

print()

# Utilización del segundo objeto
print("=== VEHÍCULO 2 ===")
vehiculo2.mostrar_informacion()
vehiculo2.encender()
