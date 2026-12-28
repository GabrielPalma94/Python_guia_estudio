#MRO Method Resolution Order (Orden de Resolucion de Metodos)
#Es el orden Exacto en que python busca un metodo o atributo dentro de una jerarquia 
#de clases cuando usas herencia (especialmente 'herencia multiple')
#se puede saber mediante el metodo '.mro()', aqui entra en juego 'super()' 
class A:
    def hablar(self):
        print('Hola desde A')

class B(A):
    def hablar(self):
        print('Hola desde B')

class C(A):
    def hablar(self):
        print('Hola desde C')

class D(B,C):
    pass

d = D()
d.hablar()
#el metodo hablar le da jerarquia a la clase B porque esta antes que C (de izquierda a derecha),
#si borramos el metodo 'hablar()' de la clase B, le da jerarquia a la clase C,
#y si al final borramos el metodo 'hablar()' de C entonces busca jerarquicamente hasta llegar a A
#queda asi la jerarquia D > B > C > A
#Si cambiasemos la 'ramificacion' y B hereda de A, pero C de una clase F, primero termina el camino
#con B y A, antes de iniciar el de C y F

print(D.mro())
#hay que modificar y experimentar con las herencias para ver como funciona, el metodo '.mro()' 
#nos ayuda mucho con esto 

d1=D()
B.hablar(d1)
#esto es para llamar el metodo 'hablar()' (de la clase B) desde la clase D
