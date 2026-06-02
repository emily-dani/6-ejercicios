#abstraccion organizador y organizadorzapatos
class Organizador:
    def __init__(self, material, estantes):
        self.estantes = estantes
#encapsulamiento
        self__material = material

    def ordenar(self):
        print(f"El organizador de {self.estantes} estantes ha guardado los objetos de la casa")

#Herencia
class OrganizadorZapatos(Organizador):
    def __init__(self, material, estantes, peso):
        super().__init__(material, estantes)
        self.peso = peso
    
    def ordenar(self):
        print(f"El organizador de zapatos de {self.peso}kg guardo todo los zapatos")

#polimorfismo ordenar
muebles_orden = [Organizador("plástico", 5), OrganizadorZapatos("madera", 8, 50)]
for mueble in muebles_orden:
    mueble.ordenar()