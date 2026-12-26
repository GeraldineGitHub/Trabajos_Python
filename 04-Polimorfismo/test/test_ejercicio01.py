import unittest
from src.ejercicio01 import Figura, cuadrado, Circulo, Rectangulo

class TestInterface(unittest.TestCase):
    def main(self):
        figura = [cuadrado(10), Circulo(5), Rectangulo(2, 6)]

        areaTotal = 0

        for i in figura:
            areaTotal += figura.area()

        print(f"De un total de {len(figura)} figuras, el área total es de {areaTotal}")