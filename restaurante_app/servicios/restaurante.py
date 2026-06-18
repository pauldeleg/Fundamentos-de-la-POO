# Lo principal del sistema 
class Restaurante:
    
    # Nombre del restaurante
    def __init__(self, nombre):
        self.nombre = nombre 
        
        # Almacenamiento de informacion 
        self.productos = []
        self.clientes = []
        
        
    # Agregar un producto al sistema
    def agregar_producto(self, producto):
        self.productos.append(producto)
        
        
    # Agragar un cliente al sistema
    def agregar_cliente(self, cliente):
        self.clientes.append(cliente)
        
        
    def mostrar_productos(self):
        print("----PRODUCTOS----")
        for producto in self.productos:
            print(producto)
            
            
    def mostrar_cliente(self):
        print("----CLIENTES----")
        for cliente in self.clientes:
            print(cliente)
            
            
    def mostrar_resumen(self):
        print(f"----{self.nombre}----")
        self.mostrar_productos()
        self.mostrar_cliente()                             
        