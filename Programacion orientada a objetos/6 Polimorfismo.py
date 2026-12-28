'''El polimorfismo basicamente es por ejemplo: hacer que cuando le demos un metodo a un objeto,
se comporte diferente, entendiendo que sus propiedades son diferentes'''
class Gato:
    def sonido(self):
        return 'Miau'

class Perro:
    def sonido(self):
        return 'Guau'
def hacer_sonido(animal):
    print(animal.sonido())

perro = Perro()
gato = Gato()

#es polimorfismo porque se usa el mismo metodo ('sonido') para diferentes objetos
hacer_sonido(perro)#este es un tipo de polimorfismo donde cambia el parametro 
hacer_sonido(gato)#este es un tipo de polimorfismo donde cambia el parametro


#aqui tambien es polimorfismo, porque el mismo metodo, funciona para diferentes argumentos
print(perro.sonido())
print(gato.sonido())

#Polimorfismo: <<misma funcion, diferente dato, y funciona igual>>
#polimorfismo: "misma interfaz (función, método u operador),
#diferentes tipos de datos, y cada uno ejecuta su propio comportamiento"


#estudiar: 'duck typing', 'enlaces dinamicos', 'enlaces estaticos', 'tipo real', 'tipo declarado'