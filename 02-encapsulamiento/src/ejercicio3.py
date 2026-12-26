""" Calculadora
Realizar un programa en el cual se declaren dos valores enteros por teclado utilizando el 
método init. Calcular después la suma, resta, multiplicación y división. Utilizar un método 
para cada una e imprimir los resultados obtenidos. Llamar a la clase Calculadora"""

class Calculadora:

    def __init__(self, numero1, numero2):
        self.numero1 = numero1
        self.numero2 = numero2

    def suma(self):
        return self.numero1 + self.numero2

    def resta(self):
        return self.numero1 - self.numero2

    def multiplicacion(self):
        return self.numero1 * self.numero2

    def division(self):
        if self.numero2 != 0:
            return self.numero1 / self.numero2
        else:
            print("ERROR!! no se puede dividir por 0")
            