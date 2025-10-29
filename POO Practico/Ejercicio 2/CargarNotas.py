
class Nota:
    def __init__(self, catedra: str, notaExamen: float):
        self.catedra = catedra
        self.notaExamen = notaExamen

    def __str__(self):
        return f"Cátedra: {self.catedra} - Nota: {self.notaExamen}"

class Alumno:
    def __init__(self, nombreCompleto: str, legajo: int):
        self.nombreCompleto = nombreCompleto
        self.legajo = legajo
        self.notas = [] 

    def agregar_nota(self, nota: Nota):
        self.notas.append(nota)

    def calcular_promedio(self):
        if len(self.notas) == 0:
            return 0
        total = sum(n.notaExamen for n in self.notas)
        return total / len(self.notas)

    def __str__(self):
        info = f"\nAlumno: {self.nombreCompleto} (Legajo: {self.legajo})"
        info += "\nNotas:"
        for nota in self.notas:
            info += f"\n  - {nota}"
        info += f"\nPromedio: {round(self.calcular_promedio(), 2)}"
        return info


class CargaNotas:
    @staticmethod
    def main():
        alumnos = []  

        while True:
            print("\n cargar datos del alumno")
            nombre = input("Ingrese nombre completo: ")
            legajo = int(input("Ingrese legajo: "))
            alumno = Alumno(nombre, legajo)

            # Carga de notas del alumno
            while True:
                print("\n cargar notas")
                catedra = input("Ingrese nombre de cátedra: ")
                nota = float(input("Ingrese nota de examen: "))
                alumno.agregar_nota(Nota(catedra, nota))

                continuar_notas = input("¿Desea cargar otra nota? (si/no): ").lower()
                if continuar_notas != "si":
                    if len(alumno.notas) == 0:
                        print("Debe ingresar al menos una nota.")
                    else:
                        break

            alumnos.append(alumno)

            continuar_alumnos = input("\n¿Desea cargar otro alumno? (si/no): ").lower()
            if continuar_alumnos != "si":
                break

        print("\nINFORME FINAL")
        for a in alumnos:
            print(a)


if __name__ == "__main__":
    CargaNotas.main()
