import unittest
from src.pago import Pago, PagoContado, PagoTarjeta, Empresa

class TestPago(unittest.TestCase):
    def test_pago_contado(self):
        p = PagoContado(20000)
        self.assertEqual(p.importe_final(), 20000)

    def test_pago_tarjeta(self):
        p = PagoTarjeta(65000, 10)
        self.assertEqual(p.importe_final(), 71500)

    def test_importe_total(self):
        empresa = Empresa()

        p1 = PagoContado(20000)
        p2 = PagoTarjeta(65000, 10)
        p3 = PagoContado(12500)
        p4 = PagoTarjeta(152000, 20)
        p5 = PagoContado(51000)
        p6 = PagoTarjeta(328000, 5)
        
        empresa.agregar_pago(p1)
        empresa.agregar_pago(p2)
        empresa.agregar_pago(p3)
        empresa.agregar_pago(p4)
        empresa.agregar_pago(p5)
        empresa.agregar_pago(p6)
        
        self.assertEqual(empresa.importe_total(), 681800.0)

    def test_pago_mayor_importe(self):
        empresa = Empresa()

        p1 = PagoContado(20000)
        p2 = PagoTarjeta(65000, 10)
        p3 = PagoContado(12500)

        empresa.agregar_pago(p1)
        empresa.agregar_pago(p2)
        empresa.agregar_pago(p3)

        mayor = empresa.pago_mayor_importe()

        self.assertEqual(mayor.importe_final(), 71500)


if __name__ == "__main__":
    unittest.main()
