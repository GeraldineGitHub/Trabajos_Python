class Pago:

    def __init__(self, monto):
        self.__monto = monto

    def get_monto(self):
        return self.__monto 


    
class PagoContado(Pago):

    def importe_final(self):
        return self.get_monto()

    

class PagoTarjeta(Pago):
    def __init__(self, monto, recargo):
        super().__init__(monto)
        self.__recargo = recargo

    def importe_final(self):
        resultado = self.get_monto() + (self.get_monto() * self.__recargo / 100)
        return resultado
 


class Empresa:
    def __init__(self):
        self.__pagos = []

    def agregar_pago(self, pago):
        self.__pagos.append(pago)

    def importe_total(self):
        acum = 0
        for p in self.__pagos:
            acum += p.importe_final()
        return acum
    
    def pago_mayor_importe(self):
        mayor = None
        for p in self.__pagos:
            if (mayor == None or p.importe_final() > mayor.importe_final()):
                mayor = p
        return mayor

if __name__ == "__main__":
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

    print("Importe pago 1:", p1.importe_final())
    print("Importe pago 2:", p2.importe_final())
    print("Importe pago 3:", p3.importe_final())
    print("Importe pago 4:", p4.importe_final())
    print("Importe pago 5:", p5.importe_final())
    print("Importe pago 6:", p6.importe_final())

    print("Importe total:", empresa.importe_total())

    mayor = empresa.pago_mayor_importe()
    print(f" mayor:  {mayor}") 
    print("Pago de mayor importe:", mayor.importe_final())

# =============================================================================
# RESPUESTAS TEORICAS
# =============================================================================

# Pregunta teorica 1:
#
# La respuesta correcta es: Siempre.
# Porque si una clase B hereda de una clase A, se establece
# una relacion de herencia (es-un).
# Esto significa que B hereda los metodos y atributos
# de A y puede utilizarse donde se espera un objeto de A.
# Aunque B sobrescriba algun metodo, sigue heredando
# de A, por lo tanto puede utilizarse de la misma manera.


# Pregunta teorica 2:
#
# 1) Se ejecuta la version de arrancar() de la clase
# Automovil, porque esta clase sobrescribe (overriding)
# el metodo que hereda de Vehiculo.
#
# 2) Se decide en tiempo de ejecucion, porque Python
# reconoce el tipo de objeto que se creo (Automovil)
# y ejecuta el metodo correspondiente, aunque la
# variable sea de tipo Vehiculo.