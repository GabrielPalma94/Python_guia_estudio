def eliminarduplicadoslistaordenada(lista:list):
    diccionario={}
    lista2=[]
    for i in lista:
        if i not in diccionario:
            diccionario[i]=1
        else:
            diccionario[i]+=1
    for i in diccionario:
        if diccionario[i]>=2:
            lista2.append(i)
            lista2.append(i)
    return lista2
print(eliminarduplicadoslistaordenada([1,1,1,2,2,3,3,3,3]))