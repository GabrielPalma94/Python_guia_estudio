class Estudiante:
    def __init__(self,nombre,edad,grado):
        self.nombre = nombre
        self.edad = edad
        self.grado = grado
    def estudiar(self):
        print('Estudiando...')

nombre = input('Digame su nombre: ')
edad = input('Digame su edad: ')
grado = input('Digame su grado: ')

estudiante = Estudiante(nombre,edad,grado)

print(f'''
    Datos del estudiante: \n\n
    nombre: {estudiante.nombre} \n
    edad: {estudiante.edad}\n
    grado: {estudiante.grado} ''')

while True:
    estudiar = input('Que hace el estudiante?: ')
    if (estudiar.lower() == 'estudiar'):
        estudiante.estudiar()
        break