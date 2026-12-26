import unittest
from src.ejercicio6 import Circulo

class CirculoTest(unittest.TestCase):

    def testRadio(self):
        circulo = Circulo(5)
        self.assertEqual(5, circulo.radio())

    def testDiametro(self):
        circulo = Circulo(5)
        self.assertEqual(10, circulo.diametro())

    def testPerimetro(self):
        circulo = Circulo(5)
        self.assertAlmostEqual(31.4159, circulo.perimetro(), places=4)

    def testArea(self):
        circulo = Circulo(5)
        self.assertAlmostEqual(78.5398, circulo.area(), places=4)
        

if __name__ == "__main__":
    unittest.main()