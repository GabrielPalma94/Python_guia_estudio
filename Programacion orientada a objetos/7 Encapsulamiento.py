'''El encapsulamiento consiste en proteger los elementos de una clase
Podemos proteger metodos, podemos proteger variables...'''
class MiClase:
    def __init__(self):
        #La forma de darle a entender a Python que es un atributo privado, es con el unico 
        #guion bajo del principio del nombre '_atributo_privado'
        self._atributo_privado = 'valor'
        '''se puede acceder al atributo privado con 'objeto = MiClase() 
        print(objeto._atributo_privado)' pero con el primer guion bajo, los desarrolladores
        "saben" que NO deben acceder (pero pueden)'''
        #Con dos guiones bajos al principio del nombre, se hace 'muy privado'
        self.__atributo_privado2 = 'valor'#ya no se puede acceder al atributo porque es muy privado
        '''el encapsulamiento mejor la legibilidad del codigo, incluso el mantenimiento y la 
        evolucion, para acceder a un atributo privado se usa "getter" y "setter"
        el getter es un metodo que tenemos que usar para acceder a un atributo privado
        el setter es un metodo que tenemos que usar para modificar o establecer el valor de un 
        atributo privado'''
    def _hablar(self):
        return 'Hola, estoy hablando'
    def __hablar2(self):
        return 'Hola, estoy hablando'
objeto = MiClase()
print(objeto._hablar()) #este metodo se imprime porque 'solo es privado'
# print(objeto.__hablar2()) este genera error porque el metodo es 'muy privado' 
# debido al doble guion bajo

class Persona:
    def __init__(self,nombre,edad,nombre2,edad2):
        #los guiones bajos en estas propiedades indican que no hay que acceder del mismo modo que 
        #los publicos (no usar "print(objeto.metododeclase)" despues de asignar valores al objeto), 
        #sino con setter y getter
        self._nombre = nombre
        self._edad = edad
        #un guion bajo es 'privado', doble guion bajo es 'muy privado'
        self.__nombre2 = nombre2
        self.__edad2 = edad2
    
    #para crear un getter, por convencion se usa el termino 'get_' por delante del metodo
    def get_nombre(self):
        return self._nombre
    
    #en el segundo caso, usamos doble guion bajo para acceder a propiedades 'muy privadas'
    def get_nombre2(self):
        return self.__nombre2

    #ahora creamos un setter para el primer nombre
    def set_nombre(self,new_nombre): #estamos creando una funcion que le asigna un nuevo nombre a 
        self._nombre = new_nombre #la variable _nombre

    #ahora creamos un setter para nombre2
    def set_nombre2(self,nuevo_nombre):
        self.__nombre2 = nuevo_nombre

#primero creamos el objeto con los valores
dalto =Persona('Lucas',21,'Lucas2',23)

#despues creamos 'nombre' y le asignamos el getter
nombre = dalto.get_nombre()#la funcion 'get_nombre' accede a la propiedad que tecnicamente es 
#privada y la almacena en nombre
print(nombre) #y despues solo la imprimimos

#lo mismo para propiedades 'muy privadas' (doble guion bajo)
nombre2 = dalto.get_nombre2()
print(nombre2)

#ahora usamos el setter para cambiar el primer nombre del objeto 'dalto' porque 
#solo es 'privado'
dalto.set_nombre('Pepito')
#lo imprimimos
nombre = dalto.get_nombre()
print(nombre)

#ahora usamos el setter para modificar el nombre2 porque es 'muy privado'
dalto.set_nombre2('Pepito2')
nombre2 = dalto.get_nombre2()
print(nombre2)