""" Una empresa de transporte desea registrar información de sus vehículos.
Crear una clase Vehiculo (que no se pueda instanciar) con los siguientes atributos: marca, 
modelo (default: '') y consumo_100km (consumo de combustible en litros cada 100 km. default: 0). 
Incluir un método info() que muestre los datos del vehículo
Crear una clase Auto que herede de Vehiculo y agregue: cantidad_puertas (default: 0)
Crear una clase Camion que herede de Vehiculo y agregue: capacidad_carga (default: 0)
Sobrescribir el método info() en ambas clases para mostrar todos los datos
Implementar el método calcular_consumo(cant_km)
Crear un objeto de cada tipo y mostrar su información."""

from abc import abstractmethod, ABC 
class Vehiculo(ABC):
    def __init__(self, marca, modelo = '', consumo_100Km = 0):
        self.__marca = marca 
        self.__modelo = modelo 
        self.__consumo_100Km = consumo_100Km

    @abstractmethod
    def info(self):
        return f"Marca: {self.__marca} - Modelo: {self.__modelo} - Consumo de combustible: {self.__consumo_100Km}"

    def calcular_consumo(self, cant_Km):
        return (cant_Km * self.__consumo_100Km) / 100


class Auto(Vehiculo):
    def __init__(self, marca, modelo ='', consumo_100Km = 0, cantidad_puertas = 0):
        super().__init__(marca, modelo, consumo_100Km)
        self.__cantidad_puertas = cantidad_puertas

    def info(self):
        return f"{super().info()} - cantidad de puertas: {str(self.__cantidad_puertas)}" 

class Camion(Vehiculo):
    def __init__(self, marca, modelo = '', consumo_100Km = 0, capacidad_carga = 0):
        super().__init__(marca, modelo, consumo_100Km)
        self.__capacidad_carga = capacidad_carga

    def info(self):
        return f"{super().info()} - cantidad de carga: {str(self.__capacidad_carga)}"

def calcular_costo_combustible(lista_vehiculos, km, valor_litro=2100.0):
    acum = 0
    for v in lista_vehiculos:
        acum += v.calcular_consumo(km)*valor_litro 
    return acum

if __name__ == "__main__":
    auto1 = Auto("Fiat", "Cronos", 10, 4)
    camion1 = Camion("Mercedes-Benz", "Arocs", 23, 2)

    print(f"Auto: {auto1.info()}")
    print(f"Camion: {camion1.info()}")

    print(f"Total consumo del Auto: {auto1.calcular_consumo(450)} litros")
    print(f"Total consumo del Camion: {camion1.calcular_consumo(860)} litros")

        
