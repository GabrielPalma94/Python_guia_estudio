def interseccion_sin_duplicados(lista1:list,lista2:list):
    interseccion=[]
    ordenada = []
    for elemento in lista1:
        if elemento in lista2:
            interseccion.append(elemento)
    ordenada = sorted(interseccion,key=interseccion.count,reverse=True)
    ordenada = list(dict.fromkeys(ordenada))
    return ordenada
print(interseccion_sin_duplicados([1,2,3,8,9,0,1],[1,2,4,5,6,1,2,7,0]))