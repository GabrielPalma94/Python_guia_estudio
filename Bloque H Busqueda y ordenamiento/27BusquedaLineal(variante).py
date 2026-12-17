def busqueda_lineal(lista:list[int],objetivo:int):
    indices=[]
    for indice, valor in enumerate(lista):
        if valor == objetivo:
            indices.append(indice)
    return indices
print(busqueda_lineal([4,2,7,2],2))
print(busqueda_lineal([4,2],9))
