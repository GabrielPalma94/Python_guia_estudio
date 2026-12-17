def invertir_lista(lista:list):
    lista_invertida = []
    for i in range(len(lista) - 1, -1, -1):
        lista_invertida.append(lista[i])
    return lista_invertida,lista
print(invertir_lista([1,2,33,4,5]))
print(invertir_lista([]))