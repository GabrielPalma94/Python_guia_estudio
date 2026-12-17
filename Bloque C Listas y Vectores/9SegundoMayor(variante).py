def tercer_mayor(lista:list):
    if len(lista) <= 2:
        return None
    
    maximo = lista[0]
    for i in range(len(lista)):
        if lista[i] > maximo:
            maximo = lista[i]
    
    lista2 = [n for n in lista if n != maximo]
    
    if len(lista2) == 0 :
        raise ValueError("No hay un segundo número máximo")
    
    maximo2 = lista2[0]
    for i in range(len(lista2)):
        if lista2[i] > maximo2:
            maximo2 = lista2[i]
    lista3 = [n for n in lista2 if n != maximo2]
    if len(lista3) == 0:
        raise ValueError("No hay un tercer número máximo")
    maximo3 = lista3[0]
    for i in range(len(lista3)):
        if lista3[i] > maximo3:
            maximo3 = lista3[i]    
    return maximo3
print(tercer_mayor([1,2,31,4,5,6,7,8,9]))
