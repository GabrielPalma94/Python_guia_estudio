class Nodo:
    def __init__(self, valor):
        self.valor = valor
        self.siguiente = None
def desde_lista(valores):
    cabeza = None
    actual = None
    for valor in valores:
        nuevo = Nodo(valor)
        if cabeza is None:
            cabeza = nuevo
            actual = nuevo
        else:
            actual.siguiente = nuevo
            actual = nuevo
    return cabeza
def a_lista(cabeza):
    resultado = []
    actual = cabeza
    while actual is not None:
        resultado.append(actual.valor)
        actual = actual.siguiente
    return resultado
def invertir_enlazada(cabeza):
    if cabeza is None or cabeza.siguiente is None:
        return cabeza
    nueva_cabeza = invertir_enlazada(cabeza.siguiente)
    cabeza.siguiente.siguiente = cabeza
    cabeza.siguiente = None
    return nueva_cabeza
# Pruebas
cabeza = desde_lista([1, 2, 3, 4, 5])
cabeza = invertir_enlazada(cabeza)
print(a_lista(cabeza))
# [5, 4, 3, 2, 1]
# Lista vacía
print(invertir_enlazada(None))
# None
# Un solo nodo
cabeza = desde_lista([10])
cabeza = invertir_enlazada(cabeza)
print(a_lista(cabeza))
# [10]
