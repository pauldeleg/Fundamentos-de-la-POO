# Clase que representa un producto del restaurante
class Producto:
    def __init__(self, nombre, precio):
        # Atributos del producto
        self.nombre = nombre
        self.precio = precio
        
    # La información del producto    
    def mostrar_información(self):
        return f"Producto: {self.nombre} - Precio: ${self.precio}"
    
    
    # Representacion en texto del objeto
    def __str__(self):
        return f"{self.nombre} - ($ {self.precio})"
            