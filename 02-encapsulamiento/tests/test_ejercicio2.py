import unittest
from src.ejercicio2 import Persona

class PersonaTest(unittest.TestCase):
    def test_Cumpleaños(self):
        persona = Persona("Pedro", 22)
        self.assertEqual(23, persona.cumpleaños())

if __name__ == "__main__":
    unittest.main()
