'''Una clase abstracta es una clase que no podemos instanciar, 
es como crear una plantilla para poder crear clases a partir de esa plantilla, es semejante a 
herencia pero un poco mas complejo: una clase abstracta es una especie de receta para todo
lo demas'''
# IMPLEMENTACION: implementar un metodo es definir como va a funcionar. Es justamente definir 
# el conjunto de instrucciones que va a realizar un metodo
from abc import ABC, abstractmethod
#'ABC' es una clase, es una especie de clase de una clase, define como se comporta una clase
#'abstractmethod' es un decorador, nos permite indicarle a la clase que usamos un 'metodo abstracto'
# Un 'método abstracto' es un método que se declara en una clase base (o clase padre), 
# pero que no tiene implementación (o solo tiene una estructura vacía) y obliga a todas las 
# clases hijas a escribir su propio código para ese método
class Persona(ABC):
    @abstractmethod
    def __init__(self,nombre,edad,sexo,actividad):
        self.nombre = nombre
        self.edad = edad
        self.sexo = sexo
        self.actividad = actividad
    
    @abstractmethod
    def hacer_actividad(self):
        pass #este es un metodo abstracto, porque dependiendo su actividad, va a adecuarse a cada uno

    def presentarse(self):
        print(f'Hola, me llamo: {self.nombre} y tengo {self.edad} años')
#De la linea 13 a la 26 es una PLANTILLA, que nos permite crear 'personas'

'''En este caso, asignar valores a las propiedades de la clase "nombre,edad,sexo,actividad" nos 
generaria error:
-> dalto = Persona('Lucas',21,'masculino','programacion') #sale error porque es clase abstracta
para que funcione, debemos eliminar la herencia "ABC" dentro de la clase Persona'''

class Estudiante(Persona): #esta es una implementacion del metodo Persona
    def __init__(self, nombre, edad, sexo, actividad):
        super().__init__(nombre, edad, sexo, actividad)
    
    def hacer_actividad(self):
        print(f'Estoy estudiando: {self.actividad}')

'''Si creamos un objeto:
-> dalto = Estudiante('Lucas',21,'masculino','programacion') #deja de marcar error
porque la plantilla nos obliga a hacer una implementacion del metodo "trabajar", hacer si o si 
una implementacion de ese metodo abstracto'''

dalto = Estudiante('Lucas',21,'masculino','programacion')
dalto.presentarse()
dalto.hacer_actividad()

class Trabajador(Persona):
    def __init__(self, nombre, edad, sexo, actividad):
        super().__init__(nombre, edad, sexo, actividad)

    def hacer_actividad(self):
        print(f'Actualmente estoy trabajando en el rubo de: {self.actividad}')

pedrito = Trabajador('Pedrito',25,'No Binario','programacion')
pedrito.presentarse()
pedrito.hacer_actividad()

'''Esta es la magia de las clases abstractas, "Estudiante" estudia y hace las cosas de una forma,
"Trabajador" trabaja y hace las cosas de otra forma, sirve para crear diferentes implementaciones
con una plantilla unica
Podria pensarse que todo es lo mismo que solo "heredar" de una clase anterior y llevar a cabo 
estas implementaciones, pero hay algunos casos en que las clases abstractas nos dan algunas 
ventajas: cuando queremos hacer autodocumentacion, cuando usas clases abstractas y metodos abstractos
estas definiendo una especie de "contrato" (obligas a usar los metodos abstractos definidos en la 
clase abstracta), evitas algunos errores que PODRIAN suceder si no tienes la clase como abstracta,
son una herramienta espectacular para el polimorfismo ya que cuando forzas la abstraccion entonces 
aseguras a las subclases a tener los mismos metodos (asi aseguras el polimorfismo)
Las clases abstractas alimentan el polimorfismo y la "seguridad"''' 