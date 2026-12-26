import unittest
from src.ejercicio8 import TarjetaBaja

class TarjetaBajaTest(unittest.TestCase):
    def testObtenerSaldo(self):
        tarjetita = TarjetaBaja(1000)
        self.assertEqual(1000, tarjetita.obtenerSaldo())

    def testCargar(self):
        tarjetita = TarjetaBaja(1000)
        tarjetita.cargar(2500)
        self.assertEqual(3500, tarjetita.obtenerSaldo())
      
    def testPuedoPagarViajeEnColectivo(self):
        tarjetita = TarjetaBaja(2500)
        tarjetita.pagarViajeEnColectivo()
        self.assertEqual(2480.5, tarjetita.obtenerSaldo())

    def testNoPuedoPagarViajeEnColectivo(self):
        tarjetita = TarjetaBaja(0.19)
        tarjetita.pagarViajeEnColectivo()
        self.assertEqual(0.19, tarjetita.obtenerSaldo())


    def testPuedoPagarViajeEnSubte(self):
        tarjetita = TarjetaBaja(2500)
        tarjetita.pagarViajeEnSubte()
        self.assertEqual(2830.50, tarjetita.obtenerSaldo())

    def testNoPuedoPagarViajeEnSubte(self):
        tarjetita = TarjetaBaja(0.19)
        tarjetita.pagarViajeEnSubte()
        self.assertEqual(0.19, tarjetita.obtenerSaldo())
           
    def testCantidadViaje(self):
        tarjetita = TarjetaBaja(1000)
        tarjetita.pagarViajeEnColectivo()
        tarjetita.pagarViajeEnSubte()

        self.assertEqual(2, tarjetita.contarViajes())

    def testCantidadViajeEnColectivo(self):
        tarjetita = TarjetaBaja(1000)

        tarjetita.pagarViajeEnColectivo()
        tarjetita.pagarViajeEnColectivo()

        self.assertEqual(2, tarjetita.contarViajesEnColectivo())


    def testCantidadViajeEnSubte(self):
        tarjetita = TarjetaBaja(1000)

        tarjetita.pagarViajeEnSubte()
        tarjetita.pagarViajeEnSubte()

        self.assertEqual(2, tarjetita.contarViajesEnSubte())
               

if __name__ == "__main__":
   unittest.main()
