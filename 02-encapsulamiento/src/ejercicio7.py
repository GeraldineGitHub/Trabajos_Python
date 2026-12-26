""" Corona circular
Implementar una clase que modele una corona circular utilizando la 
clase Circulo desarrollada previamente. Se desea manipular (obtener y cambiar):

radio interior
radio exterior
perímetro interior
perímetro exterior
área"""


#COMPOSICION!! 

from src.ejercicio6 import Circulo
class CoronaCircular:
    def __init__(self, radioInterior, radioExterior):
        self.__circuloInterior = Circulo(radioInterior)
        self.__circuloExterior = Circulo(radioExterior)

    def radioInterior(self):
        return self.__circuloInterior.radio()

    def radioExterior(self):
        return self.__circuloExterior.radio()

    def perimetroInterior(self):
        return self.__circuloInterior.perimetro()

    def perimetroExterior(self):
        return self.__circuloExterior.perimetro()

    def area(self):
        return self.__circuloExterior.area() - self.__circuloInterior.area()