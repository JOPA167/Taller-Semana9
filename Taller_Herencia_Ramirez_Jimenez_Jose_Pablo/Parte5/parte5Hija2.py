from parte5Padre import *
class Administrativo(Empleado):
    def __init__(self,nombre,salario,departamento):
        super().__init__(nombre,salario)
        self.departamento = departamento

    def mostrar_info(self):
        print("ADMINISTRATIVO")
        super().mostrar_info()
        print(f"Departamento: {self.departamento}")