import unittest
from src.ejercicio10 import CajaDeAhorro


class CajaDeAhorroTest(unittest.TestCase):

    def testTitular(self):
        caja = CajaDeAhorro("Gheralddyne")
        self.assertEqual("Gheralddyne", caja.obtenerTitular())

    def testConsultarSaldo(self):
        caja = CajaDeAhorro("Gheraldine")
        self.assertEqual(0, caja.consultarSaldo())

    def testDepositar(self):
        caja = CajaDeAhorro("Gheralddyne")
        caja.depositar(500)
        self.assertEqual(500, caja.consultarSaldo())

    def testExtraer(self):
        caja = CajaDeAhorro("Gheralddyne")
        caja.depositar(500)
        caja.extraer(500)
        self.assertEqual(0, caja.consultarSaldo())


if __name__ == "__main__":
    unittest.main()