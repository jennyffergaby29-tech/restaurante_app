class Restaurante:
    def __init__(self):
        # Aquí guardaremos todos los objetos (platillos o bebidas)
        self.productos = []

    def agregar_producto(self, producto):
        self.productos.append(producto)

    def mostrar_menu(self):
        print("\n--- Menú del Restaurante ---")
        for p in self.productos:
            # Polimorfismo: p.mostrar_informacion() funcionará correctamente
            # tanto si es un Platillo como si es una Bebida.
            print(p.mostrar_informacion())