from parte5Padre import *
class Docente(Empleado):
    def __init__(self,nombre,salario,materia):
        super().__init__(nombre,salario)
        self.materia = materia

    def mostrar_info(self):
        print("DOCENTE")
        super().mostrar_info()
        print(f"Materia: {self.materia}")
