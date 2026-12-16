# Módulo cliente.py
# Define la clase Cliente que representa a una persona atendida en el restaurante.


class Cliente:
    """Representa un cliente del restaurante y los productos de su pedido."""

    def __init__(self, cedula, nombre, telefono, numero_mesa):
        # Atributos de identificación y ubicación del cliente en el restaurante
        self.cedula = cedula
        self.nombre = nombre
        self.telefono = telefono
        self.numero_mesa = numero_mesa
        # Lista para almacenar los objetos Producto solicitados por el cliente
        self.pedido = []

    def agregar_producto(self, producto):
        """Agrega un producto al pedido del cliente si se encuentra disponible."""
        if producto.disponible:
            self.pedido.append(producto)
        else:
            print(f"Aviso: El producto '{producto.nombre}' no está disponible para {self.nombre}.")

    def calcular_total(self):
        """Calcula el valor total a pagar por los productos del pedido."""
        total = 0.0
        for producto in self.pedido:
            total += producto.precio
        return total

    def __str__(self):
        """Devuelve una representación en texto con los datos del cliente y su consumo."""
        cantidad = len(self.pedido)
        total = self.calcular_total()
        return (
            f"Cliente: {self.nombre} (C.I.: {self.cedula}) | "
            f"Tel: {self.telefono} | Mesa: {self.numero_mesa} | "
            f"Productos pedidos: {cantidad} | Total: ${total:.2f}"
        )
