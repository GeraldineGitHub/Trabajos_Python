""" TarjetaBaja"""

class TarjetaBaja:

    def _init_(self, saldoInicial):
       self.__saldo =  saldoInicial
       self.__viajes = 0
       self.__viajesEnColectivo = 0
       self.__viajesEnSubte = 0

    def obtenerSaldo(self):
      return self.__saldo
    
    def cargar(self, monto):
       self.__saldo +=  monto
      

    def pagarViajeEnColectivo(self): 
       if self.__saldo < 21.50:
        print("SALDO INSUFICIENTE")
       else:
          self.__saldo -= 21.50
          self.__viajesEnColectivo + 1
          self.__viajes += 1
    
    def pagarViajeEnSubte(self):
        if self.__saldo < 19.50:
           print("SALDO INSUFICIENTE")
        else: 
           self.__saldo -= 19.50
           self.__viajesEnSubte + 1
           self.__viajes += 1
    
    def contarViajes(self):
        return self.__viajes

    def contarViajesEnColectivo(self):
       return self.__viajesEnColectivo

    def contarViajesEnSubte(self):
       return self.__viajesEnColectivo
