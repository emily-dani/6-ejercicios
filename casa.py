#abstraccion casa y habitacion
class Casa:
    def __init__(self,color,pisos):
        self.color = color
#encapsulamiento 
        self__pisos = pisos

    def abrir_puerta(self):
        print(f"La puerta de la casa {self.color} se ha abierto")
#Herencia
class Habitacion(Casa):
    def __init__(self,color,pisos,tipo):
        super().__init__(color,pisos)
        self.tipo = tipo
    
    def abrir_puerta(self):
        print(f"la puerta de la habitacion {self.tipo} se ha abierto")
#polimorfismo abrir_puerta
hogares=[Casa("rosa",4,),Habitacion("celeste",3,"cocina")]
for hogar in hogares:
    hogar.abrir_puerta()