import unittest
from src.ejercicio03 import Marino, Pulpo, Foca

class MarinoTest(unittest.TestCase):
    def testMarino(self):
        marino = Marino()
        self.assertEqual("Hola, soy un animal marino!", marino.hablar())

    def testPulpo(self):
        pulpo = Pulpo()
        self.assertEqual("Hola soy un Pulpo!", pulpo.hablar())

    def testFoca(self):
        foca = Foca("Hola soy una Foquita :) ")
        self.assertEqual("Hola soy una Foquita :) ", foca.hablar())

if __name__ == "__main__":
    unittest.main()