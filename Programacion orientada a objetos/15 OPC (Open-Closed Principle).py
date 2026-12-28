'''El principio de abierto/cerrado (OCP, por sus siglas en inglés) dice que una clase, 
módulo o función debe estar abierta para extenderse, pero cerrada para modificarse. En la 
práctica, significa que puedes agregar comportamientos nuevos sin tocar el código que ya 
funciona y está probado.'''

#El buen diseño de software no consiste solamente en conseguir que el programa funcione, 
# sino en conseguir que pueda cambiar sin convertirse en un problema.

class Notificador():
    def __init__(self,usuario,mensaje):
        self.usuario = usuario
        self.mensaje = mensaje

    def notificar(self): #crear una clase padre que nos obligue a decirle al desarrollador
        #que tiene que crear la clase 'Notificar'
        raise NotImplementedError #Si implementamos todo en esta clase, despues tenemos que 
    #modificar todo el codigo con cada cambio que querramos hacer

#Supongamos que queremos crear notificacion por correo electronico: creamos una subclase
class NotificadorEmail(Notificador):
    def Notificar(self):
        print(f'Enviando mensaje por mail a {self.usuario.email}')

class NotificadorSMS(Notificador):
    def Notificar(self):
        print(f'Enviando SMS a {self.usuario.sms}')
        #Asi debemos trabajar, descomponiendo el problema en partes mas pequeñas e ir 
        #resolviendolas cada una por separado, este principio nos ayuda de esta forma 

class NotificadorWhatsApp(Notificador):
    def Notificar(self):
        print(f'Enviando WhatsApp a {self.usuario.whatsapp}')
# Este principio no es para no tener muchas funciones (eso es SRP, cada clase debe cumplir una 
# unica responsabilidad) sino 'si yo se, que en un futuro voy a agregarle mas funcionalidades  
# a algo, tengo que dejar un sistema que este abierto para agregarle funciones, pero no para  
# modificarlo', 
# El codigo debe ser EXTENSIBLE (significa que puedes agregarle nuevas funciones o 
# comportamientos sin tener que modificar el código que ya existe y funciona)

# Como vemos, el codigo esta abierto a que agreguemos nueva funcionalidad (este caso es twitter),
# pero esta cerrado a modificaciones, porque no estamos modificando la clase 'Notificador',
# pero aun asi estamos agregando funcionalidad
class NotificadorTwitter(Notificador):
    def Notificar(self):
        print(f'Enviando Twit a {self.twitter}')
