def parejasumaobjetivo(lista:list,objetivo:int):
    lista2 = []
    lista3=[]
    for i in range(len(lista)):
        for j in range(i+1,len(lista)):
            if lista[i] + lista[j] == objetivo:
                lista2.append((i,j))
    lista3 = list(set(tuple(sorted(t)) for t in lista2))
    return lista3
