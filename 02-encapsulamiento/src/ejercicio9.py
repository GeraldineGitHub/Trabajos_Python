"""Ticket"""
class Ticket: 

     def _init_(self):
        self.__importe = 0
        self.__cantidadProductos = 0
        self.__puedoAplicarDescuento = True
        self.__abierto = True 


     def agregarItem(cantidad, precioUnitario):
         self.__importe += cantidad * precioUnitario
         self.__cantidadProductos += cantidad 

     def aplicarDescuento(descuento):
         if self.__puedoAplicarDescuento:
            self._importe -= self._importe * descuento/100 
            self.__puedoAplicarDescuento = false
         
     def calcularSubtotal(self):
         return self.__importe 
         

     def calcularTotal(self):
         self.__abierto = false
         return self.__importe

     def contarProductos(self):
         return self.__cantidadProductos