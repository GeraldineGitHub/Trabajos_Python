from abc import abstractmethod, ABC

class Estudiante(ABC):

    cuotaBase = 10000
    def __init__(self, legajo, materias):
          self.__legajo = legajo
          if 1<= materias <= 5:
              self.__materias = materias

    def get_materias(self):
        return self.__materias
    
    @abstractmethod
    def get_cuota_mensual(self):
        pass 


class Arquitecto(Estudiante):
    def get_cuota_mensual(self):
        return Estudiante.cuotaBase + (Estudiante.cuotaBase * 0.10 * self.get_materias())

class Abogado(Estudiante):
     def get_cuota_mensual(self):
        return Estudiante.cuotaBase + (Estudiante.cuotaBase * 0.05 * self.get_materias())


class Universidad():
    def agregar_estudiante(self, nuevo):
        self.esappend()