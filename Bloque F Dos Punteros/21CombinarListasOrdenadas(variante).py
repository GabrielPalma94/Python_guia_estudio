def combinar_listas_ordenadas(lista1:list,lista2:list):
    lista_combinada = lista1+lista2
    lista_combinada2=set(lista_combinada)
    lista_combinada3 = list(lista_combinada2)
    n = len(lista_combinada2)
    for i in range(n):
        for j in range(0, n-i-1):
            if lista_combinada3[j] > lista_combinada3[j+1]:
                lista_combinada3[j], lista_combinada3[j+1] = lista_combinada3[j+1], lista_combinada[j]
    return lista_combinada3
print(combinar_listas_ordenadas([1,2,3,4,5,6],[2,5,6,7,8,9]))