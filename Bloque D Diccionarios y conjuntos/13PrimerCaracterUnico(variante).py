def primer_Caracter_unico(cadena):
    d = {}
    for c in cadena:
        if c not in d:
            d[c] = 1
        else:
            d[c] += 1
    for i,c in enumerate(cadena):
        if d[c] == 1:
            return i+1
    return None
print(primer_Caracter_unico("abacabad"))
print(primer_Caracter_unico("Hola mundo Hoa mundo"))

def primer_Caracter_unico2(cadena):
    d = {}
    for c in cadena:
        if c not in d:
            d[c] = 1
        else:
            d[c] += 1
    for i in range(len(cadena)):
        if d[cadena[i]] == 1:
            return i+1
    return None
print(primer_Caracter_unico2("abacabad"))
print(primer_Caracter_unico2("Hola mundo Hoa mundo"))