'''El decorador toma una funcion como entrada, le agrega una funcionalidad extra 
y devuelve como salida, la funcion modificada, lo mejor es que no cambia el codigo
original de la funcion: sun utilizados para el manejo de excepciones, validacion de entradas,
medicion del tiempo de ejecucion, etc
No es que el decorador modifique la funcion y te devuelve la funcion modificada, funciona tomando 
una funcion y le agrega funcionalidad (codigo), antes o despues de ejecutarla (o ambas)'''
def decorador(funcion):
    def funcion_modificada():
        print('Antes de llamar a la funcion')
        funcion()
        print('Despues de llamar a la funcion')
    return funcion_modificada
def saludo():
    print('Hola Gabriel')

#Para llamar al decorador tenemos que asignar la funciona a una variable, como en este
#caso es 'saludo_modificado', y despues asignar los parentesis para llamar a la funcion
#si solo llamamos al decorador sin asignarlo a una funcion, no funciona
# saludo_modificado =decorador(saludo)
# saludo_modificado()

#Esto es lo que hace un decorador, agregar codigo antes y/o despues: DECORAMOS la funcion


#para no asignar la funciona a una variable, solo 'llamamos' al decorador con '@'
#y es exactamente lo mismo que la anterior llamada a la funcion con 'saludo_modificado'
@decorador
def saludo():
    print('Hola Gabriel, como estas?')
saludo()
#segun las convenciones, esta es la mejor forma de hacer decoradores (con @)

