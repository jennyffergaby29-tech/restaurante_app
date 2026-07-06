from modelos.producto import Producto

class Bebida(Producto):
    def __init__(self, nombre, precio, volumen_ml):
        # Heredamos los atributos del padre Producto
        super().__init__(nombre, precio)
        self.volumen_ml = volumen_ml

    # Sobreescribimos el método para mostrar los datos específicos de la bebida
    def mostrar_informacion(self):
        return f"[Bebida] {self.nombre} | Precio: ${self.obtener_precio():.2f} | Volumen: {self.volumen_ml} ml"