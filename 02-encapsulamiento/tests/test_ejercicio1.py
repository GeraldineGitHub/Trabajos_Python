import unittest
from src.ejercicio1 import Estudiante


class EstudianteTests(unittest.TestCase):

    def test_estudiante_que_aprueba(self):
        estudiante = Estudiante("Mauricio", 7)
        self.assertEqual("APROBADO", estudiante.resultado_nota())

    def test_estudiante_desaprobado(self):
        estudiante = Estudiante("Pedro", 4)
        self.assertEqual("DESAPROBADO", estudiante.resultado_nota())


if __name__ == "__main__":
    unittest.main()


