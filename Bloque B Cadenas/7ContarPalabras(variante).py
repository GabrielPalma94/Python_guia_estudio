texto = input("Ingrese el texto a evaluar: ")
palabras = texto.split()
diccionario_palabras = {}
for palabra in palabras:
    if palabra not in diccionario_palabras:
        diccionario_palabras[palabra] = 1
    else:
        diccionario_palabras[palabra] += 1

print(diccionario_palabras)