def eliminar_duplicados(lista:list):
    lista[:] = list(dict.fromkeys(lista))
    return lista
'''Esto es posible porque desde python 3.7 los diccionarios mantienen el orden de inserción de los elementos'''
print(eliminar_duplicados([3,1,3,2,1]))