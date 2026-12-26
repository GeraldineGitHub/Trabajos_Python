import unittest
from src.ejercicio01 import Persona, Estudiante

class PersonaTest(unittest.TestCase):
    def testNombreCompleto(self):
        persona = Persona("Pepe" , "Perez")
        self.assertEqual("Pepe Perez", persona.nombre_completo())


    def testEstudiante(self):
        estudiante = Estudiante("Pepe", "Perez", 35, "Licenciatura en Informatica")
        self.assertEqual("Licenciatura en Informatica", estudiante.mostrar_carrera())


if __name__ == "__main__":
    unittest.main()
