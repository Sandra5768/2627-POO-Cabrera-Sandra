# Archivo main.py
# Punto de arranque del sistema básico de gestión de restaurante.

from modelos.producto import Producto
from modelos.cliente import Cliente
from servicios.restaurante import Restaurante


def main():
    """Función principal que inicializa objetos y demuestra el funcionamiento del sistema."""
    print("============================================================")
    print("         SISTEMA DE GESTIÓN DE RESTAURANTE (POO)")
    print("============================================================")

    # 1. Crear el objeto principal del servicio Restaurante
    restaurante = Restaurante("Sabores del Oriente", "Av. Amazonas y 10 de Agosto")

    # 2. Crear objetos de tipo Producto (platos, bebidas y postres)
    producto1 = Producto("P01", "Seco de Pollo", "Plato fuerte", 5.50)
    producto2 = Producto("P02", "Encebollado Mixto", "Plato fuerte", 6.00)
    producto3 = Producto("B01", "Jugo de Naranjilla", "Bebida", 1.75)
    producto4 = Producto("D01", "Flan de Coco", "Postre", 2.50)

    # Cambiar la disponibilidad de un producto para probar el método
    producto4.cambiar_disponibilidad(False)

    # 3. Agregar los productos al servicio Restaurante
    restaurante.agregar_producto(producto1)
    restaurante.agregar_producto(producto2)
    restaurante.agregar_producto(producto3)
    restaurante.agregar_producto(producto4)

    # 4. Crear objetos de tipo Cliente y asignarles productos a su pedido
    cliente1 = Cliente("1723456789", "María López", "0991234567", 3)
    cliente1.agregar_producto(producto1)
    cliente1.agregar_producto(producto3)

    cliente2 = Cliente("1600987654", "Carlos Mendoza", "0987654321", 5)
    cliente2.agregar_producto(producto2)
    # Intento de agregar un producto agotado para verificar la validación
    cliente2.agregar_producto(producto4)

    # 5. Registrar los clientes en el servicio Restaurante
    restaurante.registrar_cliente(cliente1)
    restaurante.registrar_cliente(cliente2)

    # 6. Mostrar la información registrada de forma organizada en consola
    print(f"\n{restaurante}")

    restaurante.mostrar_menu()
    restaurante.mostrar_clientes()

    # Demostración adicional de búsqueda de producto por código
    print("\n--- BÚSQUEDA DE PRODUCTO ---")
    encontrado = restaurante.buscar_producto("P01")
    if encontrado:
        print("Resultado:", encontrado)
    else:
        print("Producto no encontrado.")


if __name__ == "__main__":
    main()
