import unittest
from src.ejercicio3 import Calculadora


class CalculadoraTest(unittest.TestCase):

    def test_suma(self):
        calculadora = Calculadora(10, 5)
        self.assertEqual(15, calculadora.suma())

    def test_resta(self):
        calculadora = Calculadora(10, 5)
        self.assertEqual(5, calculadora.resta())

    def test_multiplicacion(self):
        calculadora = Calculadora(10, 5)
        self.assertEqual(50, calculadora.multiplicacion())

    def test_division(self):
        calculadora = Calculadora(10, 5)
        self.assertEqual(2, calculadora.division())


if __name__ == "__main__":
    unittest.main()