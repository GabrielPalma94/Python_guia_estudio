'''"__init__" es un metodo especial, porque arranca con 2 guiones bajos y termina con 2 
guiones bajos, no podemos redefinirlo porque es un metodo especial, los metodos especiales 
tienen sus caracteristicas'''

'''Los metodos especiales son funciones que tienen un nombre especial reservado: inician con 2 
guiones bajos y terminan con 2 guiones bajos
Son creados con la unica finalidad de que podamos crear funcionalidades especiales que con 
metodos normales no podriamos'''

class Persona:
    def __init__(self,nombre,edad): # __init__ es una constructor que ya conocemos
        self.nombre = nombre
        self.edad = edad

    def __str__(self): #Lo que hace es devolvernos una representacion del objeto en una 
        #cadena de texto 
        return f'Persona(nombre = {self.nombre}, edad = {self.edad})'

    #si quisieramos reconstruir el objeto, usamos __repr__
    def __repr__(self): #este metodo hace lo mismo que '__str__' solo que este metodo actua como 
        #la representacion de 
        return f'Persona("{self.nombre}", {self.edad})'

    #Esto esta relacionado con la sobrecarga de operadores
    def __add__(self, otro):
        nuevo_valor = self.edad + otro.edad
        return Persona(self.nombre + otro.nombre, nuevo_valor)



dalto = Persona('Lucas',21)

print(dalto) # Esto es posible gracias a "__str__", sin ella, no es posible la impresion, y le 
# da instruccion de como debe imprimirse 

#En Python, repr() devuelve una cadena con la representación técnica e inequívoca de un objeto, 
# mientras que eval() toma una cadena de texto con código Python válido y la ejecuta como 
# una expresión, devolviendo el resultado. A menudo se estudian juntas porque son funciones 
# complementarias: repr() intenta generar texto que, si se le pasa a eval(), reconstruye el 
# objeto original.
repre = repr(dalto)
resultado = eval(repre)
print(resultado) 
print(repre)
print(resultado.edad)

#Investigar 'sobrecarga de operadores'

#creamos un nuevo objeto para usar el metodo __add__ 
pedro = Persona('Pedro',30)
maria = Persona('Maria',18)
nueva_persona = dalto + pedro + maria

print(nueva_persona.nombre) # usa el operador '+' para unir nombres de los objetos
print(nueva_persona.edad) #usa el operador '+' para sumar las edades (porque son int)

nueva_persona2 = dalto + (pedro*maria) #no funciona, investigar porque no funciona 
print(nueva_persona2.edad) 