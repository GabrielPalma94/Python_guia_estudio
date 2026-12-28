'''ISP (Interface Segregation Principle): Principio de Segregacion de Interfaces
Establece que ninguna clase debe verse obligada a depender de métodos que no utiliza (tenemos
que eliminar las dependencias que no vamos a utilizar) '''

#from abc import ABC, abstractmethod
#class Trabajador(ABC):

#    @abstractmethod
#    def comer(self):
#        pass

#    @abstractmethod
#    def trabajar(self):
#        pass

#    @abstractmethod
#    def dormir(self):
#        pass

#class Humano(Trabajador):

#    def comer(self):
#        print('El humano esta comiendo')

#    def trabajar(self):
#        print('El humano esta trabajando')

#    def dormir(self):
#        print('El humano esta durmiendo')


#La clase robot NECESITA propiedades que no tiene un robot al trabajar(comer y dormir), por eso 
#estamos violando el principio ISP, entonces tenemos que dividir la interfaz, en interfaces 
#mas pequeñas 
#class Robot(Trabajador):

#    def trabajar(self):
#        print('El robot esta trabajando')

#    def comer(self):
#        pass

#    def dormir(self):
#        pass



from abc import ABC, abstractmethod

class Trabajador(ABC):
    @abstractmethod
    def trabajar(self):
        pass

class Comedor(ABC):
    @abstractmethod
    def comer(self):
        pass

class Durmiente(ABC):

    @abstractmethod
    def dormir(self):
        pass

#Asi la clase 'Humano' hereda de 'Trabajador','Comedor' y 'Durmiente' lo que si necesita
class Humano(Trabajador, Comedor,Durmiente):

    def comer(self):
        print('El humano esta comiendo')

    def trabajar(self):
        print('El humano esta trabajando')

    def dormir(self):
        print('El humano esta durmiendo')

#Y entonces la clase 'Robot' solo hereda de la clase 'Trabajador'
class Robot(Trabajador):
    def trabajar(self):
        print('El robot esta trabajando')

robot = Robot()
robot.trabajar()

humano = Humano()
humano.trabajar()
humano.comer()
humano.dormir()