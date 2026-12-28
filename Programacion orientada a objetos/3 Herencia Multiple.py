class Persona:
    def __init__(self,nombre,edad,nacionalidad):
        self.nombre = nombre
        self.edad = edad
        self.nacionalidad = nacionalidad
    def hablar(self):
        print(f'Hola, soy {self.nombre} estoy hablando...')

class Estudiante(Persona): 
#la clase 'Estudiante' hereda 'nombre','edad' y 'nacionalidad' de clase 'Persona'
    def __init__(self,nombre,edad,nacionalidad,notas,universidad):
        super().__init__(nombre,edad,nacionalidad)
        self.notas = notas
        self.universidad = universidad

class Empleado(Persona):
#clase 'Empleado' hereda de clase 'Persona': 'nombre','edad','nacionalidad'
    def __init__(self,nombre,edad,nacionalidad,trabajo,salario):
        super().__init__(nombre,edad,nacionalidad)
        self.trabajo = trabajo
        self.salario = salario

roberto = Empleado('Roberto',34,'Mexicano','Desarrollador',20000)
print(roberto.edad)
roberto.hablar()

andres = Estudiante('Gabriel',19,'Mexicano',8.5,'UNAM')
print(andres.universidad)
andres.hablar()

class Artista:
#Es una clase totalmente diferente e independiente de las anteriores
    def __init__(self,habilidad):
        self.habilidad = habilidad

    def mostrar_habilidad(self):
        return f'Mi habilidad es: {self.habilidad}'

class EmpleadoArtista(Persona,Artista):
#La clase 'EmpleadoArtista' hereda atributos y metodos de 'Persona' y de 'Artista'
    def __init__(self, nombre, edad, nacionalidad,habilidad,salario,empresa):
        Persona.__init__(self,nombre,edad,nacionalidad)
        Artista.__init__(self,habilidad)
        self.salario = salario
        self.empresa = empresa
    
    def presentarse(self):
#usar 'self.mostrar_habilidad()' solo accede a la clase actual, si la modificamos
#en cambio, usar 'super().mostrar_habiliadad()' accede SIEMPRE a la de clase padre
        return f'Hola soy {self.nombre}, {self.mostrar_habilidad()} y yo trabajo en {self.empresa}'


juan = EmpleadoArtista('Juan',28,'Colombiano','Cantar',10000,'Blackrock')
print(juan.presentarse())

herencia = issubclass(EmpleadoArtista,Persona)
herencia2 = issubclass(Artista,Persona)
instancia = isinstance(juan,EmpleadoArtista)
print(herencia,herencia2,instancia)