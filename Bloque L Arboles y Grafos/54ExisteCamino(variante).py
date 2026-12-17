from collections import deque
grafo = { 
    'api':['auth','pagos'],
    'auth':['db'],
    'pagos':['db','api'],
    'db':[]
}
def camino_mas_corto(grafo:dict[str,list[str]],origen:str,destino:str):
    if origen not in grafo or destino not in grafo:
        raise ValueError('El origen o destino no existen en el grafo')
    if origen == destino:
        return [origen]
    cola = deque([(origen,[origen])])
    visitados = {origen}
    while cola:
        actual,camino =cola.popleft()
        for vecino in grafo[actual]:
            if vecino not in visitados:
                visitados.add(vecino)
                nuevo_camino = camino + [vecino]
                if vecino == destino:
                    return nuevo_camino
                cola.append((vecino,nuevo_camino))
    return None
print(camino_mas_corto(grafo,'api','db'))
print(camino_mas_corto(grafo,'db','api'))
print(camino_mas_corto(grafo,'pagos','auth'))