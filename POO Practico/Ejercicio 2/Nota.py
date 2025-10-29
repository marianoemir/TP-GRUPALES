# Clase Nota
# Representa una nota de examen con su cátedra correspondiente.

class Nota:
    def __init__(self, catedra: str, notaExamen: float):
        self.catedra = catedra
        self.notaExamen = notaExamen

    def __str__(self):
        return f"Cátedra: {self.catedra} - Nota: {self.notaExamen}"
