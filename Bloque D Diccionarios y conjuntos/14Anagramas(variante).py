def anagramas(cadena1:str,cadena2:str):
    diccionario1 = {}
    diccionario2 = {}
    # Convertir ambas cadenas a minúsculas y eliminar espacios
    cadena1 = cadena1.replace(" ", "").lower()
    cadena2 = cadena2.replace(" ", "").lower()
    for c in cadena1:
        if c not in diccionario1:
            diccionario1[c] = 1
        else:
            diccionario1[c] += 1
    for c in cadena2:
        if c not in diccionario2:
            diccionario2[c] = 1
        else:
            diccionario2[c] += 1
    return diccionario1 == diccionario2
print(anagramas("Roma", "Amor"))  # True
print(anagramas("Roma Con", "Amor con "))  # True