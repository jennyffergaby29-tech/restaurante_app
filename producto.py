class Producto:
    def __init__(self, nombre, precio, disponibilidad=True):
        self.nombre = nombre
        self.__precio = precio  # El doble guion bajo hace que sea privado (encapsulado)
        self.disponibilidad = disponibilidad

    # Método para consultar el precio (getter)
    def obtener_precio(self):
        return self.__precio

    # Método para cambiar el precio con validación (setter)
    def cambiar_precio(self, nuevo_precio):
        if nuevo_precio > 0:
            self.__precio = nuevo_precio
        else:
            print(f"Error: El precio de {self.nombre} debe ser mayor a cero.")

    def mostrar_informacion(self):
        return f"Producto: {self.nombre} | Precio: ${self.__precio:.2f}"