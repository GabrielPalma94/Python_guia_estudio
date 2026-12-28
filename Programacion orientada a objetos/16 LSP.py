'''LSP: Liskov Substitution Principle (Principio de Sustitución de Liskov), establece que una 
clase hija debe poder reemplazar a su clase padre en cualquier parte del programa sin que el 
sistema falle ni cambie su comportamiento esperado.
Ejemplo: Si la clase B es una subclase de A, la clase A deberia poder utilizarse en todos los
lugares en donde B pueda utilizarse'''


#class Ave:
#    def volar (self):
#        return 'Estoy Volando'

#class Pinguino(Ave):
#    def volar(self):
#        return 'No puedo Volar'

#def hacer_volar(ave = Ave):
#    return ave.volar()
# Aqui hay un problema en el codigo: porque estariamos no pudiendo aplicar a una subclase algo 
# de A (Pinguino es subclase de Ave), y todo lo que A pueda hacer, la subclase lo debe poder hacer
#print(hacer_volar(Pinguino()))

#Para mejorar esto, hay hacer uso del principio LSP, podriamos introducir una nueva clase Ave
# y tener 2 subclases separadas que nos permitan recategorizar esto de otra forma  

#de esta forma lo estamos recategorizando, todo lo que tengan las Aves, lo tendran tambien las 
#AvesVoladoras y las AvesNoVoladoras, asi en este clase podemos definir todas las caracteristicas
#en comun, todas las que tengan las Aves, excepto, las que tenemos en una subdivision 
class Ave:
    pass 

#Asi todo lo que tengan las aves voladoras, lo tendran en esta subdivision (volar, despegar, 
#aterrizar), y hacer incluso una clase para aves nadadoras (como ejemplo), siguiendo este principio
#y hacer un codigo mas legible 
class AveVoladora(Ave):
    def volar(self):
        return 'Estoy Volando'

class AveNoVoladora(Ave):
    pass
