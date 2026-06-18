# Restaurante app - Pogramación Orientada a Objetos en Python.

# Descripción del proyecto.
Este proyecto implementa un sistema básico de gestión de restaurante utilizando programación Orientada a Objetos (POO) en python.
Es demostrar la organización de un proyecto en modulos, la separación de responsabilidades y la comunicación entre archivos mediante importaciones.

# Objetivos aprendidos
* Comprender el concepto clase y objetos.
* Definir atributos y métodos.
* Aplicar la modularización del código.
* Organizar proyectos mediante carpetas y módulos.
* Relacionar múltiples clases dentro de una misma aplicación.

# Estructura del proyecto
restaurante_app/
|
|__modelos/
|  |__producto.py
|  |__cliente.py
|
|__servicios/
|   |__restaurante.py
|
|__main.py

# Clases implementadas

#Producto
Un producto ofrecido por el restaurante
Atributos:
Nombre
Precio
Métodos:
Mostrar__init__()
__str__()

#Cliente
Representa un cliente del restaurante.

Atributos:
nombre
cedula
Métodos:
__init__()
__str__()

#Restaurante
Gestiona los productos y clientes registrados en el sistema.

Atributos:
nombre
producto
clientes
Métodos:
agregar_producto()
agregar_cliente()
agregar_productos()
agregar_clientes()


# Conceptos aplicados 
Programación orientada a objetos.
Constructores mediante __init__.
Uso de atributos y métodos.
Método especial __str__.
Organización modular del código.
Importaciones entre archivos.
Manejo de listas de objetos.

# Ejecución 
Ubicarse en la carpeta principal del proyecto y ejecutar:
python main.py

# Salida Esperada
----Restaurante Las Delicias----
----PRODUCTOS----
Arroz Marinero - ($ 6.5)
Tarta de Limón - ($ 4.0)
Jugo de Coco - ($ 1.5)
----CLIENTES----
Julio Pacheco (0174932667)
Maria Jose (0768832217)

# Autor 
NOMBRE DEL ESTUDIANTE: JONNATHAN PAUL DELEG CONDO.
FECHA: 18/06/2026