""" Marinos
Crear una clase llamada Marino(), con un método que sea hablar, 
en donde muestre un mensaje que diga «Hola, soy un animal marino!». 
Luego, crear una clase Pulpo() que herede Marino, pero modificar el 
mensaje de hablar por «Hola soy un Pulpo!». Por último, crear una 
clase Foca(), heredada de Marino, pero que tenga un atributo nuevo 
llamado mensaje y que muestre ese mensaje como parámetro"""

class Marino:
    
    def hablar(self):
        return "¡Hola, soy un animal marno!"


class Pulpo(Marino):
      def hablar(self):
           return "Hola soy un Pulpo!"


class Foca(Marino):
     def __init__(self, mensaje):
          self.__mensaje = mensaje

     def hablar(self):
          return self.__mensaje 