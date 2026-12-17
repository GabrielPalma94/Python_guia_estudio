def encontrar_maximo(lista:list):
    diccionario = {}
    if len(lista) == 0:
        print(ValueError)
    else:
        maximo = lista[0]
        for i in range(len(lista)):
            if lista[i] > maximo:
                maximo = lista[i]
                diccionario[maximo] = i+1
    return (f'El maximo es: {maximo} y su posicion es: {diccionario[maximo]}')

print(encontrar_maximo([1,2,3,24,5,6,7,8,9]))