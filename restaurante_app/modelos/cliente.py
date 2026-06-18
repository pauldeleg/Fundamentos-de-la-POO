#Clase que representa un cliente
class Cliente:
    def __init__(self, nombre, cedula):
        #Atributos del cliente
        self.nombre = nombre
        self.cedula = cedula
        
    def mostrar_informacion(self):
        # Retorna informacion del cliente 
        return f"{self.nombre}  ({self.cedula})"
    
    def __str__(self):
        # Representación en texto
        return f"{self.nombre} ({self.cedula})"    