import unittest
from src.ejercicio7 import CoronaCircular

class CoronaCircularTest:
    def testRadioInterior(self):
        corona = CoronaCircular(3, 5)
        self.assertEqual(3, corona.radioInterior())

    def testRadioExterior(self): 
        corona = CoronaCircular(3, 5) 
        self.assertEqual(5, corona.radioExterior()) 
        
    def testPerimetroInterior(self): 
        corona = CoronaCircular(3, 5) 
        self.assertAlmostEqual(18.8496, corona.perimetroInterior(), places=4) 
        
    def testPerimetroExterior(self): 
        corona = CoronaCircular(3, 5) 
        self.assertAlmostEqual(31.4159, corona.perimetroExterior(), places=4) 
        
    def testArea(self): 
        corona = CoronaCircular(3, 5) 
        self.assertAlmostEqual(50.2655, corona.area(), places=4)
        

if __name__ == "__main__":
    unittest.main()