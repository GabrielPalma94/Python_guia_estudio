class Pila:
    def __init__(self):
        self.elementos=[]
    def push(self,valor):
        self.elementos.append(valor)
    def pop(self):
        if self.is_empty():
            raise IndexError("La pila está vacía")
        return self.elementos.pop()
    def peek(self):
        if self.is_empty():
            raise IndexError("La pila está vacía")
        return self.elementos[-1]
    def is_empty(self):
        return len(self.elementos) == 0
    def size(self):
        return len(self.elementos)
class Historial:
    def __init__(self):
        self.acciones = Pila()
    def realizar_accion(self, accion):
        self.acciones.push(accion)
        print(f"Acción realizada: {accion}")
    def deshacer_accion(self):
        if self.acciones.is_empty():
            print("No hay acciones para deshacer.")
            return None
        accion = self.acciones.pop()
        print(f"Deshaciendo accion: {accion}")
        return accion 
    def mostrar_ultima_accion(self):
        if self.acciones.is_empty():
            print("No hay acciones registradas.")
            return None
        return self.acciones.peek()
historial = Historial()
historial.realizar_accion("Escribir Hola")
historial.realizar_accion("Cambiar color de fondo")
historial.realizar_accion("Eliminar párrafo")

print('ultima acción realizada:', historial.mostrar_ultima_accion())

historial.deshacer_accion()
historial.deshacer_accion()