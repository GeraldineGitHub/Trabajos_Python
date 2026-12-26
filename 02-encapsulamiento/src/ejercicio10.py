"""CajaDeAhorro"""
class CajaDeAhorro: 

    def __init__(self, titular):
        self.__titular = titular
        self.__saldo = 0 
    
    def obtenerTitular(self):
       return self.__titular

    def consultarSaldo(self):
       return self.__saldo

    def depositar(self, monto):
       if monto > 0:
          self.__saldo += monto
       else:
          print("EL MONTO DEBE SER MAYOR A 0")
 
    def extraer(self, monto):
       if monto > 0 and monto <= self.__saldo:
          self.__saldo -= monto
       else:
            print("MONTO INVALIDO O SALDO INSUFICIENTE")

    
