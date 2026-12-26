""" Vehiculos
Existen dos tipos de vehículos: las motos, que llevan un chofer y un 
acompañante, y los colectivos, que llevan un chofer y varios 
pasajeros. Los vehículos deben conocer la cantidad de kilómetros 
recorridos, asignar y cambiar chofer. Cada vehículo particular deberá 
poder agregar un acompañante o diversos pasajeros, respectivamente. 
En caso del colectivo, no puede cambiar de chofer si hubiera 
pasajeros. En el caso de la moto, no puede hacerlo si hubiera un 
acompañante"""

class Vehiculo:

    def __init__(self, km, chofer):
        self.__km = km
        self.__chofer = chofer

    def cantidadKm(self):
        return self.__km

    def asignarChofer(self):
        return self.__chofer

    def CambiarChofer(self, nuevoChofer):
        self.chofer = nuevoChofer
           

class Motos(Vehiculo):
    def __init__(self, km, chofer):
        super.__init__(km, chofer)
        self.__acompañante = None


    def agregarAcompañante(self, acompañante):
        self.__acompañante = acompañante 

    def cambiarChofer(self, nuevoChofer):
        if self.__acompañante is None:
            super().cambiarChofer(nuevoChofer) 


class Colectivos(Vehiculo):
    def __init__(self, km, chofer):
        super().__init__(km, chofer)
        self.__pasajero = [ ]

    def agregarPasajero(self, pasajero):
        self.__pasajero.append(pasajero)

    def cambiarChofer(self, nuevoChofer):
        if len(self.__pasajero) == 0:
            super().cambiarChofer(nuevoChofer)
