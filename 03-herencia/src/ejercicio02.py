""" Fabricas
Crear una clase Fabrica que tenga los atributos de Llantas, 
Color y Precio. Luego crear dos clases más que hereden de Fabrica, 
las cuales son Moto y Auto. Crear métodos que muestren la cantidad 
de llantas, color y precio de ambos transportes. Por último, crear 
objetos para cada clase y mostrar por pantalla los atributos de cada 
uno"""

class Fabrica:
    def __init__(self, llantas, color, precio):
        self.__llantas = llantas
        self.__color = color
        self.__precio = precio

    def cantidadLlantas(self):
         return self.__llantas

    def color(self):
         return self.__color

    def precio(self):
         return self.__precio 


class Moto(Fabrica):
    def __init__(self, llantas, color, precio, casco):
        super().__init__(llantas, color, precio)
        self.__casco = casco
      
    def conCasco(self):
         return self.__casco

    
class Auto(Fabrica):
    def __init__(self, llantas, color, precio, cierreCentralizado):
            super().__init__(llantas, color, precio)
            self.__cierreCentralizado = cierreCentralizado

    def conCierreCentralizado(self):
         return self.__cierreCentralizado