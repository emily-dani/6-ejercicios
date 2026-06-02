#abstraccion cocina y cocinainduccion
class Cocina:
    def __init__(self, color, tamaño):
        self.color = color
#encapsulamiento
        self.__tamaño = tamaño

    def encender(self):
        print(f"La cocina de color {self.color} ha encendido la hornilla")

#Herencia
class CocinaInduccion(Cocina):
    def __init__(self, color, tamaño, voltaje):
        super().__init__(color, tamaño)
        self.voltaje = voltaje
    
    def encender(self):
        print(f"La cocina de induccion {self.color} esta calentando magneticamente")

#polimorfismo encender
artefactos = [Cocina("blanca", "pequeña"), CocinaInduccion("negra", "grande", 220)]
for artefacto in artefactos:
    artefacto.encender()