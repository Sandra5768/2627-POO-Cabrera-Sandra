# Tarea Semana 4: Sistema Básico de Gestión de Restaurante (POO)

## Estudiante
**Sandra Cecibel Cabrera Herrera**

## Descripción del sistema
Este proyecto implementa un sistema básico de gestión de restaurante en Python aplicando los fundamentos de la Programación Orientada a Objetos (POO) y la organización modular del código. El sistema permite registrar productos del menú (platos fuertes, bebidas y postres), gestionar su disponibilidad, registrar clientes con su mesa asignada y asociar productos a sus pedidos, mostrando toda la información de forma organizada en la consola.

## Estructura del proyecto

```text
Semana 04/
├── restaurante_app/
│   ├── modelos/
│   │   ├── producto.py
│   │   └── cliente.py
│   ├── servicios/
│   │   └── restaurante.py
│   └── main.py
└── README.md
```

### Responsabilidad de cada archivo
- `restaurante_app/modelos/producto.py`: Contiene la clase `Producto`, encargada de modelar los platos o bebidas del restaurante con su código, nombre, categoría, precio y estado de disponibilidad. Implementa el método `cambiar_disponibilidad()` y el método especial `__str__()`.
- `restaurante_app/modelos/cliente.py`: Contiene la clase `Cliente`, que representa a la persona atendida en el restaurante (cédula, nombre, teléfono, número de mesa y lista de productos pedidos). Incluye métodos para agregar productos disponibles al pedido (`agregar_producto()`), calcular el total (`calcular_total()`) y representar al cliente como texto mediante `__str__()`.
- `restaurante_app/servicios/restaurante.py`: Contiene la clase `Restaurante`, encargada de administrar el menú de productos y la lista de clientes registrados. Permite agregar productos, registrar clientes, buscar productos por código y mostrar listados organizados en consola.
- `restaurante_app/main.py`: Es el punto de entrada del programa. Importa las clases desde `modelos` y `servicios`, instancia los objetos, ejecuta las operaciones del sistema y muestra los resultados en consola.

## Ejecución del programa

Desde la carpeta `Parcial 1/Semana 04/restaurante_app`, ejecuta:

```bash
python main.py
```

También puede ejecutarse desde `Parcial 1/Semana 04` con:

```bash
python restaurante_app/main.py
```

## Reflexión sobre la modularización y separación de responsabilidades
Modularizar el software y separar responsabilidades permite que cada parte del sistema tenga un propósito claro y bien definido. Al dividir los datos del dominio (`modelos`) de la lógica que los administra (`servicios`) y del punto de arranque (`main.py`), el código resulta mucho más fácil de leer, entender, probar y mantener. Si en el futuro se necesita modificar cómo se representa un producto o agregar nuevas funciones al restaurante, los cambios quedan aislados en su respectivo módulo sin afectar innecesariamente al resto del proyecto.
