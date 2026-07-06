from modelos.producto import Producto

class Platillo(Producto):
    def __init__(self, nombre, precio, calorias):
        # Usamos super() para reutilizar los atributos de la clase padre (Producto)
        super().__init__(nombre, precio)
        self.calorias = calorias

    # Sobreescribimos el método mostrar_informacion para añadir las calorías
    # Esto es el POLIMORFISMO: el método tiene el mismo nombre, pero comportamiento distinto
    def mostrar_informacion(self):
        return f"[Platillo] {self.nombre} | Precio: ${self.obtener_precio():.2f} | Calorías: {self.calorias}"