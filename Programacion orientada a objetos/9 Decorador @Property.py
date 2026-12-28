'''Los decoradores @Property son literalmente "getters" y "setters"'''
class Persona:
    def __init__(self,nombre,edad):
        self.__nombre = nombre
        self.__edad = edad

    #añadimos el decorador @Property y ya no es necesario agregar los parentesis para llamar 
    #como funcion al getter, asi es como funcona el getter, incluso con 
    #propiedades 'muy privadas' (funciona con uno o dos guiones bajos)
    @property 
    def nombre(self): #ya no es necesario tener un nombre diferente (get_nombre), podemos usar el
        #getter y ponerle el nombre de la propiedad en la clase original (nombre)
        return self.__nombre

    #ahora creamos el setter, pero con decoradores, se pone el nombre del valor y se modifica
    #creamos dos decoradores (el primero y este) y no estamos creando dos metodos en una clase
    #y de este modo evitamos la sobrecarga de metodos, solo usamos 2 decoradores diferentes
    #  
    @nombre.setter
    def nombre(self,nombre):
        self.__nombre = nombre

    #ahora hacemos uso del 'deleter' que sirve para limpiar y forma parte de los decoradores
    # de @Property
    @nombre.deleter
    def nombre(self):
        del self.__nombre


dalto =Persona('Lucas',21)

# de este modo parece que estamos accediendo a un atributo, pero realmente estamos accediendo
# a un getter
nombre = dalto.nombre #ya no es necesario el parentesis gracias a '@Property'
print(nombre)

# y ahora hacemos uso del decorador setter, modificamos el nombre (sin importar si son 1 o 2 
# guiones bajos)
dalto.nombre = 'Pepe'
nombre = dalto.nombre 
print(nombre)

# y ahora borramos el nombre, nos da un error si corremos el 'print' porque ya no
del dalto.nombre
# nombre = dalto.nombre
# 'print(nombre)' esto nos daria un error porque ya no existe el nombre en el objeto dalto

print('Buena noche')