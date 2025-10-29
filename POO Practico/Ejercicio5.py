class Habitacion:
    def __init__(self, nombre, metrosCuadrados):
        self.nombre = nombre.strip()
        self.metrosCuadrados = self._validar_metros(metrosCuadrados)

    def _validar_metros(self, metros):
        while True:
            try:
                valor = float(metros)
                if valor <= 0:
                    raise ValueError
                return valor
            except ValueError:
                print("Ingrese un valor numérico mayor a 0.")
                metros = input("Metros cuadrados: ")


class Vivienda:
    def __init__(self, calle, numero, manzana, nroCasa, superficieTerreno):
        self.calle = self._validar_texto(calle, "Calle")
        self.numero = self._validar_int(numero, "Número de calle")
        self.manzana = self._validar_texto(manzana, "Manzana")
        self.nroCasa = self._validar_int(nroCasa, "Número de casa")
        self.superficieTerreno = self._validar_float(superficieTerreno, "Superficie del terreno")
        self.habitaciones = []

    def _validar_texto(self, valor, campo):
        while not valor.strip():
            print(f"{campo} no puede estar vacío.")
            valor = input(f"Ingrese {campo}: ")
        return valor.strip()

    def _validar_int(self, valor, campo):
        while True:
            try:
                val = int(valor)
                if val <= 0:
                    raise ValueError
                return val
            except ValueError:
                print(f"Ingrese un número entero válido y mayor a 0 para {campo}.")
                valor = input(f"Ingrese {campo}: ")

    def _validar_float(self, valor, campo):
        while True:
            try:
                val = float(valor)
                if val <= 0:
                    raise ValueError
                return val
            except ValueError:
                print(f"Ingrese un número decimal válido y mayor a 0 para {campo}.")
                valor = input(f"Ingrese {campo}: ")

    def agregar_habitacion(self, habitacion):
        if not isinstance(habitacion, Habitacion):
            print("Solo se pueden agregar objetos de tipo Habitacion.")
            return False
        self.habitaciones.append(habitacion)
        return True

    def getMetrosCuadradosCubiertos(self):
        total = sum(h.metrosCuadrados for h in self.habitaciones)
        if total > self.superficieTerreno:
            raise Exception("La superficie cubierta no puede ser mayor a la superficie del terreno.")
        return total


class Barrio:
    def __init__(self, nombre, empresaConstructora):
        self.nombre = nombre.strip()
        self.empresaConstructora = empresaConstructora.strip()
        self.viviendas = []

    def agregar_vivienda(self, vivienda):
        if not isinstance(vivienda, Vivienda):
            print("Solo se pueden agregar objetos Vivienda.")
            return False
        self.viviendas.append(vivienda)
        return True

    def getSuperficieTotalTerreno(self):
        return sum(v.superficieTerreno for v in self.viviendas)

    def getSuperficieTotalTerrenoXManzana(self, manzana):
        return sum(v.superficieTerreno for v in self.viviendas if v.manzana.lower() == manzana.lower())

    def getSuperficieTotalCubierta(self):
        total = 0
        for v in self.viviendas:
            try:
                total += v.getMetrosCuadradosCubiertos()
            except Exception as e:
                print(f"{e} en {v.calle} {v.numero}")
        return total


def cargar_vivienda():
    print("\n--- Nueva Vivienda ---")

    calle = input("Calle: ").strip()
    while not calle:
        calle = input("Calle no puede estar vacía. Ingrese nuevamente: ")

    numero = input("Número: ").strip()
    while not numero.isdigit() or int(numero) <= 0:
        numero = input("Ingrese un número válido y mayor a 0: ")

    manzana = input("Manzana: ").strip()
    while not manzana:
        manzana = input("Manzana no puede estar vacía. Ingrese nuevamente: ")

    nroCasa = input("Número de casa: ").strip()
    while not nroCasa.isdigit() or int(nroCasa) <= 0:
        nroCasa = input("Ingrese un número válido y mayor a 0: ")

    superficie = input("Superficie del terreno (m2): ").strip()
    while True:
        try:
            superficie_val = float(superficie)
            if superficie_val <= 0:
                raise ValueError
            break
        except ValueError:
            superficie = input("Ingrese un número decimal válido y mayor a 0: ")

    return Vivienda(calle, numero, manzana, nroCasa, superficie)


#                                                                       PROGRAMA PRINCIPAL
def main():
    print("=== CARGA DE DATOS DEL BARRIO ===")
    nombre_barrio = input("Ingrese el nombre del barrio: ").strip()
    while not nombre_barrio:
        nombre_barrio = input("El nombre no puede estar vacío. Ingrese nuevamente: ")

    empresa = input("Ingrese el nombre de la empresa constructora: ").strip()
    while not empresa:
        empresa = input("El nombre no puede estar vacío. Ingrese nuevamente: ")

    barrio = Barrio(nombre_barrio, empresa)

    while True:
        vivienda = cargar_vivienda()

        while True:
            print("\nAgregar habitación a la vivienda:")
            nombre_hab = input("Nombre de la habitación: ").strip()
            while not nombre_hab:
                nombre_hab = input("El nombre no puede estar vacío. Ingrese nuevamente: ")

            metros = input("Metros cuadrados: ")
            habitacion = Habitacion(nombre_hab, metros)
            vivienda.agregar_habitacion(habitacion)

            continuar = input("¿Desea agregar otra habitación? (s/n): ").lower()
            if continuar != 's':
                break

        barrio.agregar_vivienda(vivienda)

        continuar_viv = input("¿Desea agregar otra vivienda? (s/n): ").lower()
        if continuar_viv != 's':
            break

    print("\n=== RESULTADOS ===")
    print(f"Superficie total del barrio: {barrio.getSuperficieTotalTerreno()} (m2)")
    manzana_buscar = input("Ingrese la manzana para calcular su superficie total: ").strip()
    print(f"Superficie total en manzana {manzana_buscar}: {barrio.getSuperficieTotalTerrenoXManzana(manzana_buscar)} (m2)")
    print(f"Superficie total cubierta del barrio: {barrio.getSuperficieTotalCubierta()} (m2)")


if __name__ == "__main__":
    main()
