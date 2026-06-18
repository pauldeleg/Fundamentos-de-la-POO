# Importación de la clase desde otros módulos
from modelos.producto import Producto
from modelos.cliente import Cliente
from servicios.restaurante import Restaurante 


# Crear restaurante
Restaurante = Restaurante("Restaurante Las Delicias")

# Crear productos
Producto1 = Producto("Arroz Marinero", 6.50)
Producto2 = Producto("Tarta de Limón", 4.00)
Producto3 = Producto("Jugo de Coco", 1.50)


# Crear clientes
Cliente1 = Cliente("Julio Pacheco", "0174932667")
Cliente2 = Cliente("Maria Jose", "0768832217")


# Agregar productos al restaurante
Restaurante.agregar_producto(Producto1)
Restaurante.agregar_producto(Producto2)
Restaurante.agregar_producto(Producto3)

# Agregar clientes al restaurante
Restaurante.agregar_cliente(Cliente1)
Restaurante.agregar_cliente(Cliente2)

# Información registrada
Restaurante.mostrar_resumen()
