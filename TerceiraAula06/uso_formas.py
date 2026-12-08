from formas import Forma
import math

class Quadrado(Forma):
    def __init__(self, lado):
        self.lado = lado
    def area(self):
        return self.lado ** 2 
    def perimetro(self):
        return 4 * self.lado

class Circulo(Forma):
    def __init__(self, raio):
        self.raio = raio
    def area(self):
        return math.pi * self.raio ** 2
    def perimetro(self):
        return 2 * math.pi * self.raio

c, q = Circulo(5), Quadrado(4)
print(round(c.area(), 2))
print(q.area())