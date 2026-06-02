#abstraccion ropa y chaqueta
class Ropa:
    def __init__(self, talla, costo):
        self.talla = talla
#encapsulamiento
        self.__costo = costo

    def usar_prenda(self):
        print(f"me he puesto una prenda de talla {self.talla}")

#Herencia
class Chaqueta(Ropa):
    def __init__(self, talla, costo, material):
        super().__init__(talla, costo)
        self.material = material
    
    def usar_prenda(self):
        print(f"me puse la chaqueta abrigada de {self.material}")

#polimorfismo usar_prenda
armario = [Ropa("M", 15), Chaqueta("L", 45, "cuero")]
for prenda in armario:
    prenda.usar_prenda()