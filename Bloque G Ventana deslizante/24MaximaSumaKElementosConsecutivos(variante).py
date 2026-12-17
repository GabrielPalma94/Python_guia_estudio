def maximasumakelementos(lista:list,k:int):
    max_suma = float('-inf')
    i = 0
    if k <= 0 or k > len(lista):
        raise ValueError("k debe ser mayor que 0 y menor o igual al tamaño de la lista.")
    else:
        while i+k<= len(lista):
            suma = sum(lista[i:i+k])
            if suma > max_suma:
                max_suma = suma
                mejor_inicio = i
            i += 1
    return f"La suma máxima de {k} elementos consecutivos es {max_suma}, y comienza en el índice {mejor_inicio}."
print(maximasumakelementos([1,2,3,4,5,1,2],3))


def maximasumakelementos2(lista:list,k:int):
    suma_actual = sum(lista[:k])
    max_suma = suma_actual
    mejor_inicio = 0
    i = 1
    while i+k <= len(lista):
        suma_actual -= lista[i-1]
        suma_actual += lista[i+k-1]
        if suma_actual > max_suma:
            max_suma = suma_actual
            mejor_inicio = i
        i += 1
    return f"La suma máxima de {k} elementos consecutivos es {max_suma}, y comienza en el índice {mejor_inicio}."
print(maximasumakelementos2([1,2,3,4,5,1,2],3))