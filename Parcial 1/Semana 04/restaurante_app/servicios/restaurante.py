# Módulo restaurante.py
# Contiene la clase de servicio Restaurante encargada de administrar productos y clientes.

from modelos.producto import Producto
from modelos.cliente import Cliente


class Restaurante:
    """Servicio principal que gestiona el menú de productos y los clientes registrados."""

    def __init__(self, nombre, direccion):
        # Datos generales del restaurante
        self.nombre = nombre
        self.direccion = direccion
        # Listas que agrupan los modelos administrados por el servicio
        self.menu = []
        self.clientes = []

    def agregar_producto(self, producto):
        """Registra un objeto Producto en el menú del restaurante."""
        if isinstance(producto, Producto):
            self.menu.append(producto)

    def registrar_cliente(self, cliente):
        """Registra un objeto Cliente en el sistema del restaurante."""
        if isinstance(cliente, Cliente):
            self.clientes.append(cliente)

    def buscar_producto(self, codigo):
        """Busca y devuelve un producto del menú según su código, o None si no existe."""
        for producto in self.menu:
            if producto.codigo == codigo:
                return producto
        return None

    def mostrar_menu(self):
        """Imprime de forma organizada todos los productos registrados en el menú."""
        print(f"\n--- MENÚ DE {self.nombre.upper()} ---")
        if not self.menu:
            print("No hay productos registrados en el menú.")
            return

        for producto in self.menu:
            print(f"  - {producto}")

    def mostrar_clientes(self):
        """Imprime los clientes registrados junto con el detalle de su pedido."""
        print(f"\n--- CLIENTES REGISTRADOS EN {self.nombre.upper()} ---")
        if not self.clientes:
            print("No hay clientes registrados.")
            return

        for cliente in self.clientes:
            print(f"\n  * {cliente}")
            if cliente.pedido:
                print("    Detalle del pedido:")
                for item in cliente.pedido:
                    print(f"      • {item.nombre} (${item.precio:.2f})")
            else:
                print("    Detalle del pedido: Sin productos aún.")

    def __str__(self):
        """Devuelve un resumen general del estado actual del restaurante."""
        return (
            f"Restaurante '{self.nombre}' ({self.direccion}) | "
            f"Productos en menú: {len(self.menu)} | Clientes atendidos: {len(self.clientes)}"
        )
