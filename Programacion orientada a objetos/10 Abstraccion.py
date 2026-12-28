'''En su nivel mas basico, es manejar la complejidad ocultando todos los detalles innecesarios 
al programador o al usuario y dandole solo las funcionalidades relevantes. 
Estamos hablando de crear una interfaz simple que oculte la interfaz compleja
Para cualquier ejemplo: No necesitas saber como funciona internamente, solamente tienes que saber 
como usarlo'''
class Auto():
    def __init__(self):
        self._estado = 'apagado'
    
    def encender(self):
        self._estado = 'encendido'
        print('El auto esta encendido')

    def conducir(self):
        if self._estado == 'apagado':
            self.encender()
        print('Conduciendo el auto')

mi_auto = Auto()
mi_auto.conducir() #En este caso ya hay abstraccion, porque el usuario no sabe que primero el 
#auto debe estar encendido, nosotros lo encendemos y despues aplicamos lo que el ususario pide 
#al final, que es conducir. Le ocultamos todo el anterior codigo para que solo aplique 'conducir'

'''Tenemos este concepto de abstraccion que se refiere a esto de forma muy general 
(como concepto de POO), y despues tenemos "clases abstractas", es mas tecnico y especializado'''

