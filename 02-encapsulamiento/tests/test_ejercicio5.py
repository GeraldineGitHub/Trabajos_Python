import unittest
from src.ejercico5 import Punto


class PuntoTest(unittest.TestCase):

    def test_estaSobreElEjeX(self):
        punto = Punto(3, 0)
        self.assertTrue(punto.estaSobreElEjeX())

    def test_noEstaSobreElEjeX(self):
        punto = Punto(3, 4)
        self.assertFalse(punto.estaSobreElEjeX())

    def test_estaSobreElEjeY(self):
        punto = Punto(0, 4)
        self.assertTrue(punto.estaSobreElEjeY())

    def test_noEstaSobreElEjeY(self):
        punto = Punto(3, 4)
        self.assertFalse(punto.estaSobreElEjeY())

    def test_esElOrigen(self):
        punto = Punto(0, 0)
        self.assertTrue(punto.esElOrigenDeCoordenadas())

    def test_noEsElOrigen(self):
        punto = Punto(3, 4)
        self.assertFalse(punto.esElOrigenDeCoordenadas())

    def test_distanciaAlOrigen(self):
        punto = Punto(3, 4)
        self.assertEqual(5, punto.distanciaAlOrigen())

    def test_distanciaEntreDosPuntos(self):
        p1 = Punto(3, 4)
        p2 = Punto(6, 8)

        self.assertEqual(5, p1.distancia(p2))

if __name__ == "__main__":
    unittest.main()
    