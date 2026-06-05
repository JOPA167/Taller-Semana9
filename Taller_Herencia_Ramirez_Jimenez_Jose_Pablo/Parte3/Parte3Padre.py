#Sistema de Vehiculos

class Vehiculo:
    def __init__(self,marca,modelo,color):
        self.marca = marca
        self.modelo = modelo
        self.color = color

    def mostrar_datos(self):
        print("Marca: ", self.marca)
        print("Modelo: ", self.modelo)
        print("Color: ", self.color)
