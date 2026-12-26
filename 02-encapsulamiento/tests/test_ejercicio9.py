import unittest
from src.ejercicio9 import Ticket

class TicketTest(unittest.TestCase):
    def testTicketInicializaEnCero(self):
        ticket = Ticket()
        self.assertEqual(0, ticket.calcularSubtotal())

    def testAgregarItem(self):
        ticket = Ticket()

        ticket.agregarItem(2, 500)

        self.assertEqual(1000, ticket.calcularSubtotal())

    def testAgregarVariosItems(self):
        ticket = Ticket()

        ticket.agregarItem(2, 500)
        ticket.agregarItem(1, 1000)

        self.assertEqual(2000, ticket.calcularSubtotal())

    def testContarProductos(self):
        ticket = Ticket()

        ticket.agregarItem(2, 500)
        ticket.agregarItem(3, 200)

        self.assertEqual(5, ticket.contarProductos())

    def testAplicarDescuento(self):
        ticket = Ticket()

        ticket.agregarItem(2, 500)
        ticket.aplicarDescuento(10)

        self.assertEqual(900, ticket.calcularSubtotal())

    def testNoAplicarDosVecesElDescuento(self):
        ticket = Ticket()

        ticket.agregarItem(2, 500)
        ticket.aplicarDescuento(10)
        ticket.aplicarDescuento(10)

        self.assertEqual(900, ticket.calcularSubtotal())

    def testCalcularTotal(self):
        ticket = Ticket()

        ticket.agregarItem(2, 500)

        self.assertEqual(1000, ticket.calcularTotal())


if __name__ == "__main__":
    unittest.main()