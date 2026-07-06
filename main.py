from modelos.platillo import Platillo
from modelos.bebida import Bebida
from servicios.restaurante import Restaurante

def main():
    mi_restaurante = Restaurante()

    # Creación de objetos
    plato1 = Platillo("Lomo Saltado", 15.0, 600)
    plato2 = Platillo("Ensalada César", 8.0, 300)
    bebida1 = Bebida("Jugo Natural", 3.0, 500)
    bebida2 = Bebida("Gaseosa", 2.0, 350)

    # Agregar productos
    mi_restaurante.agregar_producto(plato1)
    mi_restaurante.agregar_producto(plato2)
    mi_restaurante.agregar_producto(bebida1)
    mi_restaurante.agregar_producto(bebida2)

    # Mostrar menú
    mi_restaurante.mostrar_menu()

if __name__ == "__main__":
    main()