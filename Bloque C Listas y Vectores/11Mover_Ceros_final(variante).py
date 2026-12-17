def mover_ceros_final(lista:list):
    z = 0
    for i in range(len(lista)):
        if lista[i] == 0:
            z +=1
    lista2=[n for n in lista if n != 0]
    for i in range(z):
        lista2.append(0)
    return lista2
print(mover_ceros_final([1, 0, 2, 0, 3, 0, 4]))
print(mover_ceros_final([0, 0, 0, 0]))
print(mover_ceros_final([-1,-2,-3,-4]))