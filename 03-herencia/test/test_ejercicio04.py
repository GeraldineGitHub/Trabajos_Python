import unittest
from src.ejercicio04 import Vehiculos, Motos, Colectivos

class VehiculoTest(unittest.TestCase):

    def testVehiculo(self):
        vehiculo = Vehiculo(50, "Juan")

        self.assertEqual(100, vehiculo.cantidadKm())
        self.assertEqual("Juan", vehiculo.obtenerChofer())

    def testMotoSinAcompañantePuedeCambiarChofer(self):
        moto = Motos(50, "Juan")

        moto.cambiarChofer("Pedro")

        self.assertEqual("Pedro", moto.obtenerChofer())

    def testMotoConAcompañanteNoPuedeCambiarChofer(self):
        moto = Motos(50, "Juan")

        moto.agregarAcompañante("María")
        moto.cambiarChofer("Pedro")

        self.assertEqual("Juan", moto.obtenerChofer())

    def testColectivoSinPasajerosPuedeCambiarChofer(self):
        colectivo = Colectivos(200, "Juan")

        colectivo.cambiarChofer("Pedro")

        self.assertEqual("Pedro", colectivo.obtenerChofer())

    def testColectivoConPasajerosNoPuedeCambiarChofer(self):
        colectivo = Colectivos(200, "Juan")

        colectivo.agregarPasajero("María")
        colectivo.cambiarChofer("Pedro")

        self.assertEqual("Juan", colectivo.obtenerChofer())


if __name__ == "__main__":
    unittest.main()