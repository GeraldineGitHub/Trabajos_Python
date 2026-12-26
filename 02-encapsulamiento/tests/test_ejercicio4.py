import unittest
from src.ejercicio4 import Nota


class NotaTest(unittest.TestCase):

    def test_obtenerValor(self):
        nota = Nota(7)
        self.assertEqual(7, nota.obtenerValor())

    def test_aprobado(self):
        nota = Nota(7)
        self.assertTrue(nota.aprobado())

    def test_desaprobado(self):
        nota = Nota(4)
        self.assertTrue(nota.desaprobado())

    def test_recuperar_nota_mayor(self):
        nota = Nota(4)
        nota.recuperar(7)
        self.assertEqual(7, nota.obtenerValor())

    def test_recuperar_nota_menor(self):
        nota = Nota(7)
        nota.recuperar(4)
        self.assertEqual(7, nota.obtenerValor())


if __name__ == "__main__":
    unittest.main()