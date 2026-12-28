'''DIP (Dependency Inversion Principle): Principio de Inversion de Dependencias'
establece que los módulos de alto nivel (la lógica principal de tu negocio) no 
deben depender de los módulos de bajo nivel (detalles técnicos como bases de datos o APIs); 
ambos deben depender de abstracciones (interfaces o contratos)
1er regla: Los modulos de alto nivel no tienen que depender de los de bajo nivel, sino que ambos 
deben depender de las abstracciones
2da regla: Las abstracciones (como una clase ABC o Protocol en Python) no deben depender de los 
detalles técnicos; son los detalles los que deben adaptarse a la abstracción'''

#El diccionario tendra sus metodos y toda la logica que necesite para verificar que funciona 
#class Diccionario:
#    def verificar_palabra(self,palabra):
        #Logica para verificar palabras
#        pass

#class CorrectorOrtografico:
#    def __init__(self):
#        self.diccionario = Diccionario()
    # El problema es que el diccionario esta fuertisimamente ligado al diccionario, esto significa
    # que si queremos cambiar algo en Diccionario(), deberiamos cambiar tambien CorrectorOrtografico()
    # porque si el codigo del primero cambia, el codigo del segundo tambien cambia, esto viola 
    # este principio DIP, pues CorrectorOrtografico() es mas importante que Diccionario()
    
#    def corregir_texto(self,texto):
        #usamos el diccionario (sus metodos y logica) para corregir el texto 
#        pass 

from abc import ABC,abstractmethod

class VerificadorOrtografico(ABC):

    @abstractmethod
    def verificar_palabra(self, palabra):
        pass 

#de este modo Diccionario() hereda todo de VerificadorOrtografico(), la segunda sera la clase base
class Diccionario(VerificadorOrtografico):

    def verificar_palabra(self, palabra):
         #Logica para verificar palabras si esta en el diccionario 
         pass

class CorrectorOrtografico:
    def __init__(self,verificador):
        self.verificador = verificador

    def corregir_texto(self,texto):
        #Usamos el verificador para corregir texto (no usamos el diccionario, sino el verificador)
        pass
    
# Ahora CorrectorOrtografico() esta dependiendo de la abstraccion del VerificadorOrtografico()
# antes, CorrectorOrtografico() dependia del Diccionario() y usabamos el diccionario para 
# corregir el texto, ahora CorrectorOrtografico() esta dependiendo de la abstraccion de 
# VerificadorOrtografico() y de como el verificador (que en este caso es el diccionario) se encargue
# de verificarlo pueda corregir el texto, no estamos dependiendo de la implementacion concreta 
# de Diccionario(), esto significa que podriamos cambiar la forma en que verificamos las palabras
# simplemente creando una implementacion diferente del verificador ortografico 

corrector = CorrectorOrtografico(Diccionario())