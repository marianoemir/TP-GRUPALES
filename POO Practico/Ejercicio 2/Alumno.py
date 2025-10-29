# Clase Alumno
# Representa a un alumno con nombre, legajo y lista de notas.

from Nota import Nota

class Alumno:
    def _init_(self, nombreCompleto: str, legajo: int):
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

    def _str_(self):
        info = f"\nAlumno: {self.nombreCompleto} (Legajo: {self.legajo})"
        info += "\nNotas:"
        for nota in self.notas:
            info += f"\n  - {nota}"
        info += f"\nPromedio: {round(self.calcular_promedio(), 2)}"
        return info