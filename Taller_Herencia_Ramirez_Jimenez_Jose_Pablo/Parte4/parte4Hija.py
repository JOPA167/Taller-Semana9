from parte4Padre import *
class Estudiante(Persona):
    def __init__(self,nombre,edad,carrera,semestre):
        super().__init__(nombre,edad)
        self.carrera = carrera
        self.semestre = semestre
    def mostrar_estudiante(self):
        self.mostrar_datos()
        print(f"Carrera: {self.carrera}")
        print(f"Semestre: {self.semestre}")

        
        