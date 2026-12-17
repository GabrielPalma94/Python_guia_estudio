def two_sum(numeros,objetivo):
    lista = []
    for i in range(len(numeros)):
        for j in range(i+1,len(numeros)):
            if numeros[i] + numeros[j] == objetivo:
                lista.append((i,j))
    return lista
print(two_sum([1,2,3,4,5,6,7,8,9,0],8))
print(two_sum([11,12,10,9,8,7,6,5,4],20))