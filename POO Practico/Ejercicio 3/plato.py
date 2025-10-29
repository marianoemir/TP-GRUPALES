from ingrediente import Ingrediente

class Plato:
    def __init__(self, nombre_completo, precio, es_bebida=False):
        self.nombre_completo = str(nombre_completo).strip()
        self.precio = float(precio)
        self.es_bebida = es_bebida
        self.ingredientes = []

    def agregar_ingrediente(self, ingrediente):
        if not isinstance(ingrediente, Ingrediente):
            raise TypeError("Se debe pasar un objeto Ingrediente.")
        self.ingredientes.append(ingrediente)

    def tiene_ingredientes(self):
        return len(self.ingredientes) > 0

    def __str__(self):
        precio_str = int(self.precio) if self.precio.is_integer() else self.precio
        salida = f"{self.nombre_completo}\nPrecio: $ {precio_str}"
        if self.es_bebida:
            salida += "\n(Bebida - sin ingredientes)"
        else:
            if self.tiene_ingredientes():
                salida += "\nIngredientes:"
                for ing in self.ingredientes:
                    salida += f"\n - {ing}"   
                salida += "\nIngredientes: (no cargados)"
        return salida
