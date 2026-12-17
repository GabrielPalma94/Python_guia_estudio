def detectar_duplicados(lista:list):
    d = {}
    lista2 = []
    for c in lista:
        if c not in d:
            d.update({c:1})        
        else:
            d[c] += 1
    for c in d:
        if d[c] > 1:
            lista2.append(c)
    lista3 = set(lista2)
    return lista3
print(detectar_duplicados([1,2,3,4,5,6,7,8,9,10,1,2,3]))