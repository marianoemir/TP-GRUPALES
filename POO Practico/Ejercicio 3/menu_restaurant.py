from plato import Plato
from ingrediente import Ingrediente

class MenuRestaurant:
    def __init__(self):

        self.platos_menu = []
        
    def cargar_platos_interactivo(self):
        """
        Permite ingresar varios platos por teclado.
        Para cada plato:
          - pedir nombre y precio
          - preguntar si es bebida => si es bebida no pedir ingredientes
          - si no es bebida, pedir al menos 1 ingrediente (puede pedir N)
        Termina cuando el usuario decide no agregar más platos.
        """
        print("Carga interactiva de platos. Ingrese datos según se solicitan.")
        while True:
            nombre = input("\nNombre del plato (o ENTER para terminar): ").strip()
            if nombre == "":
                print("Finalizando carga de platos.")
                break

            # pedir precio con validación
            while True:
                precio_raw = input("Precio: ").strip()
                try:
                    precio = float(precio_raw)
                    if precio < 0:
                        print("El precio no puede ser negativo. Intente de nuevo.")
                        continue
                    break
                except ValueError:
                    print("Precio inválido. Ingrese un número")

            # preguntar si es bebida
            while True:
                es_bebida_raw = input("¿Es bebida? (s/n): ").strip().lower()
                if es_bebida_raw in ("s", "n"):
                    es_bebida = (es_bebida_raw == "s")
                    break
                print("Respuesta inválida. Ingrese 's' para sí o 'n' para no.")

            # crear el plato
            plato = Plato(nombre, precio, es_bebida)

            # si no es bebida, pedir ingredientes (al menos 1)
            if not es_bebida:
                print("Ingrese ingredientes para el plato. Debe ingresar al menos 1.")
                while True:
                    ing_nombre = input("  Nombre del ingrediente (o ENTER para terminar): ").strip()
                    if ing_nombre == "":
                        if not plato.tiene_ingredientes():
                            print("Debe ingresar al menos 1 ingrediente para este plato.")
                            continue
                        else:
                            break

                    # pedir cantidad y unidad con validación simple
                    while True:
                        cant_raw = input("  Cantidad: ").strip()
                        try:
                            cantidad = float(cant_raw)
                            if cantidad <= 0:
                                print("  La cantidad debe ser mayor que 0.")
                                continue
                            break
                        except ValueError:
                            print("  Cantidad inválida. Ingrese un número.")

                    unidad = input("  Unidad de medida (gramos, unidades, ml): ").strip()
                    if unidad == "":
                        unidad = "unidad"  # valor por defecto si no ingresa nada

                    ingrediente = Ingrediente(ing_nombre, cantidad, unidad)
                    plato.agregar_ingrediente(ingrediente)
                    print(f"  Ingrediente '{ing_nombre}' agregado.")

            # agregar el plato a la lista del menú
            self.platos_menu.append(plato)
            print(f"Plato '{plato.nombre_completo}' agregado al menú.")

    def mostrar_menu(self):
        """Imprime todo el menú cargado con el formato solicitado."""
        print("\n-----------MENÚ----------------")
        for plato in self.platos_menu:
            print(plato)
            print("----------------------------------")

def main():
    # Creamos el menú
    menu = MenuRestaurant()
    
    # Cargamos platos de forma interactiva
    menu.cargar_platos_interactivo()
    
    # Mostramos el menú completo
    menu.mostrar_menu()

# Esto hace que el programa se ejecute desde aquí
if __name__ == "__main__":
    main()


