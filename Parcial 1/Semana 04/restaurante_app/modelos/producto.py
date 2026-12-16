# Módulo producto.py
# Define la clase Producto que representa un plato, bebida o postre del restaurante.


class Producto:
    """Representa un producto disponible en el menú del restaurante."""

    def __init__(self, codigo, nombre, categoria, precio, disponible=True):
        # Atributos principales del producto
        self.codigo = codigo
        self.nombre = nombre
        self.categoria = categoria
        self.precio = precio
        self.disponible = disponible

    def cambiar_disponibilidad(self, disponible):
        """Actualiza el estado de disponibilidad del producto."""
        self.disponible = disponible

    def __str__(self):
        """Devuelve una representación en texto clara del producto."""
        estado = "Disponible" if self.disponible else "Agotado"
        return f"[{self.codigo}] {self.nombre} | Categoría: {self.categoria} | Precio: ${self.precio:.2f} | Estado: {estado}"
