class Nodo:

    def __init__(self, valor):
        self.valor = valor
        self.siguiente = None

def desde_lista(valores: list[int]):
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

def a_lista(cabeza: Nodo | None):
    resultado = []
    actual = cabeza
    while actual is not None:
        resultado.append(actual.valor)
        actual = actual.siguiente
    return resultado

def insertar_en(cabeza: Nodo | None, posicion: int, valor: int):
    if posicion < 0:
        raise IndexError("Posición inexistente")
    nuevo = Nodo(valor)
    # Insertar al principio
    if posicion == 0:
        nuevo.siguiente = cabeza
        return nuevo
    # Buscar el nodo anterior
    actual = cabeza
    for _ in range(posicion - 1):
        if actual is None:
            raise IndexError("Posición inexistente")
        actual = actual.siguiente
    if actual is None:
        raise IndexError("Posición inexistente")
    # Conectar el nuevo nodo
    nuevo.siguiente = actual.siguiente
    actual.siguiente = nuevo
    return cabeza

cabeza = desde_lista([10, 20, 30])
cabeza = insertar_en(cabeza, 1, 99)
print(a_lista(cabeza))
# [10, 99, 20, 30]
cabeza = insertar_en(cabeza, 0, 5)
print(a_lista(cabeza))
# [5, 10, 99, 20, 30]
cabeza = insertar_en(cabeza, 5, 40)
print(a_lista(cabeza))
# [5, 10, 99, 20, 30, 40]