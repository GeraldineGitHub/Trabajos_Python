""" Persona
Crea una clase Persona. Con atributos nombre y edad. 
Además, crear un método cumpleaños, que aumente en 1 
la edad de la persona cuando se invoque sobre un 
objeto creado con Persona"""

class Persona:
    def __init__(self, nombre, edad):
        self.__nombre = nombre
        self.__edad = edad

    def cumpleaños(self):
        self.__edad += 1
        return self.__edad 