class Celular: #las clases generalmente van con el primer caracter en mayuscula
    def __init__(self,marca,modelo,camara):
        self.marca = marca
        self.modelo = modelo
        self.camara = camara
    '''Los nombres que van junto con self (self.marca), 
    no son los mismos que insertamos como valores para los atributos ("marca" de self.marca no es 
    el mismo valor que "=marca", pueden llamarse diferente dentro del atributo, 
    pero generalmente se hace asi), y los comentarios multilinea deben ir identados porque sino 
    causaran problemas'''
    def llamar(self): #Nunca nos olvidemos del 'self, va dentro de todos los atributos y metodos
        print(f'Estas haciendo una llamada desde un: {self.modelo}')
    
    def cortar(self):
        print(f'Cortaste la llamada desde tu: {self.modelo}')

celular1 = Celular('Samsung','S23','48MP')
celular2 = Celular('Apple','Iphone 15 Pro','96MP')

celular1.llamar()
celular2.llamar()