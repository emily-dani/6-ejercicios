#abstraccion instrumento y guitarra
class Instrumento:
    def __init__(self, tipo_sonido, precio):
        self.tipo_sonido = tipo_sonido
#encapsulamiento
        self.__precio = precio

    def tocar(self):
        print(f"El instrumento con sonido {self.tipo_sonido} esta sonando")

#Herencia
class Guitarra(Instrumento):
    def __init__(self, tipo_sonido, precio, num_cuerdas):
        super().__init__(tipo_sonido, precio)
        self.num_cuerdas = num_cuerdas
    
    def tocar(self):
        print(f"La guitarra de {self.num_cuerdas} cuerdas esta tocando un acorde")

#polimorfismo tocar
musicas = [Instrumento("acustico", 150), Guitarra("electrico", 400, 6)]
for musica in musicas:
    musica.tocar()