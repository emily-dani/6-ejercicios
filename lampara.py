#abstraccion lampara y linterna
class Lampara:
    def __init__(self, habitacion, voltios):
        self.habitacion = habitacion
#encapsulamiento
        self.__voltios = voltios

    def encender(self):
        print(f"La lampara de la {self.habitacion} esta iluminando")

#Herencia
class Linterna(Lampara):
    def __init__(self, habitacion, voltios, tipo_bateria):
        super().__init__(habitacion, voltios)
        self.tipo_bateria = tipo_bateria
    
    def encender(self):
        print(f"La linterna que usa baterias {self.tipo_bateria} se encendio")

#polimorfismo encender
luces = [Lampara("sala", 110), Linterna("garaje", 9, "AAA")]
for luz in luces:
    luz.encender()