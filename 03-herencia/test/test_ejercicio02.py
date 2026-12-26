import unittest
from src.ejercicio02 import Fabrica, Moto, Auto

class FabricaTest(unittest.Case):
    def testMoto(self):
        moto = Moto(2, "negro", 500000000, True)
        self.assertEqual(2, moto.cantidadLlantas())
        self.asserEqual("negro", moto.color())
        self.assertEqual(15000000000, moto.precio())
        self.assertTrue(moto.conCasco())

    def testAuto(self):
        auto = Auto(4, "Blanco", 10000000000, False)
        self.assertEqual(4, auto.cantidadLlantas())
        self.assertEqual("Blanco", auto.color())
        self.assertEqual(10000000000, auto.precio())
        self.assertEqual(False, auto.__cierreCentralizado())

if __name__ == "__main__":
    unittest.main()
    