'''Principios SOLID (del tio Bob, uncle Bob):
MANTENIBILIDAD: significa que el software debe ser facil de mantener y modificar en el tiempo, 
(bien organizado, tener estructura clara y seguir buenas practicas, si el programa necesita 
modificaciones, deben ser faciles de llevar a cabo y sin afectar a otras partes del programa)
REUSABILIDAD: el software tiene que estar diseñado de tal forma que todos los componentes 
sean reutilizables (es decir, los modulos, las clases, las funciones deben ser independientes
y capaces de ser usados en otros proyectos sin necesidad de agregar cosas extra)
LEGIBILIDAD: el codigo tiene que ser facil y claro de entender para cualquier desarrollador 
que quiera leerlo (usar nombres de variables que tengan un significado e intuitivos, comentar 
cuando sea necesario, seguir convenciones de estilo y estructurar correctamente)
EXTENSIBLE: el software debe permitir la posibilidad de extenderse sin necesidad de afectar
su funcionamiento'''

'''SRP es el Principio de Responsabilidad Unica (Single Responsabilite Principle)
SRP: una clase tiene que tener una y solo una razon para cambiar, esto significa que cada 
clase tiene que tener una unica responsabilidad o tarea, si una clase cumple con varias 
funcionalidades, debe separarse para tener una sola tarea. Asi una clase puede hacer 
su tarea sin depender de otras clases '''

'''class Auto:
       def __init__(self):
           self.posicion = 0
           self.combustible = 100

       def mover(self,distancia):
           if self.combustible >= distancia /2 :
               self.posicion += distancia
               self.combustible -= distancia /2
           else:
               print('No hay suficiente combustible')

       def agregar_combustible(self,cantidad):
           self.combustible += cantidad

       def obtener_combustible(self):
           return self.combustible 
           
La anterior clase es problematica porque se encarga de mover el auto y llenar el tanque, 
cosa que equivale a mas de una tarea'''

#Ahora hacemos CLASES siguiendo el principio SRP
class Auto:
        def __init__(self,tanque): #el tanque es el objeto que vamos a crear de esta clase 
            self.posicion = 0
            self.tanque = tanque

        def mover(self,distancia):
            if self.tanque.obtener_combustible() >= distancia /2 :
               self.posicion += distancia
               self.tanque.usar_combustible(distancia /2)
               print('Has movido el tanque exitosamente')
            else:
                print('No hay suficiente combustible')

        def obtener_posicion(self):
            return self.posicion

# vamos a crear una clase que se encargue de manejar el tanque, y cuando ya tengamos una clase
# que se encargue de manejar el tanque, creamos un objeto de tanque, y ese tanque se lo 
# pasamos como parametro a Auto (asi, para construir el auto vamos a utilizar un objeto del tipo
# 'tanque')
class TanqueDeCombustible:
    def __init__(self):
        self.combustible = 100

    def agregar_combustible(self,cantidad):
        self.combustible += cantidad 

    def obtener_combustible(self):
        return self.combustible

    def usar_combustible(self,cantidad):
        self.combustible -= cantidad

tanque = TanqueDeCombustible()
autito = Auto(tanque)

print(autito.obtener_posicion())
print(autito.mover(10))
print(autito.obtener_posicion())
print(autito.mover(20))
print(autito.obtener_posicion())
print(autito.mover(60))
print(autito.obtener_posicion())
print(autito.mover(100))
print(autito.obtener_posicion())
print(autito.mover(100))
print(autito.obtener_posicion())