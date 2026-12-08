from abc import ABC, abstractmethod
import math

class Forma(ABC):
    @abstractmethod
    def area(self):
        """Toda forma deve calcular o area"""

    @abstractmethod
    def perimetro(self):
        """Toda forma deve calcular o perimetro"""

class Circulo(Forma):
    def __init__(self, raio):
        self.raio = raio
    def area(self):
        return math.pi * self.raio ** 2
    def perimetro(self):
        return 2 * math.pi * self.raio

circulo = Circulo(5)

print(f"Area: {circulo.area():.2f}")
print(f"Perimetro: {circulo.perimetro():.2f}")
