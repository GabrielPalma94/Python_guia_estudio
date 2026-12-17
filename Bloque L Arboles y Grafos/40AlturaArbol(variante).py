class NodoArbol():
    def __init__(self,valor:int,izquierdo: 'NodoArbol|None'=None,derecho:'NodoArbol|None' = None):
        self.valor = valor
        self.izquierda = izquierdo
        self.derecha = derecho
raiz = NodoArbol(50)
raiz.izquierda = NodoArbol(30)
raiz.izquierda.izquierda = NodoArbol(20)
raiz.izquierda.derecha = NodoArbol(40)
raiz.derecha = NodoArbol(70)
raiz.derecha.derecha = NodoArbol(90)

def contar_hojas(raiz:NodoArbol | None):
    if raiz is None:
        return 0
    if raiz.izquierda is None and raiz.derecha is None:
        return 1
    hojas_izquierda = contar_hojas(raiz.izquierda)
    hojas_derecha = contar_hojas(raiz.derecha)
    return hojas_derecha+hojas_izquierda

print(contar_hojas(raiz))

raiz2 = NodoArbol(100)
raiz2.izquierda = NodoArbol(90)
raiz2.derecha = NodoArbol(80)
raiz2.izquierda.izquierda = NodoArbol(70)
raiz2.izquierda.derecha = NodoArbol(60)
raiz2.izquierda.derecha.izquierda = NodoArbol(61)
raiz2.izquierda.derecha.derecha= NodoArbol(62)
raiz2.izquierda.izquierda.izquierda = NodoArbol(50)
raiz2.izquierda.izquierda.derecha = NodoArbol(40)
raiz2.izquierda.izquierda.derecha.derecha = NodoArbol(30)

print(contar_hojas(raiz2))
