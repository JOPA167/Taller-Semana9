
from Parte3Padre import *

class Automovil(Vehiculo):
    def __init__(self, marca, modelo, puertas, color):
        super().__init__(marca, modelo, color)
        self.puertas = puertas

    def mostrar_automovil(self):
        self.mostrar_datos()
        print("Puertas:", self.puertas)
