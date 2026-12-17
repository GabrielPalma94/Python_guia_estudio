def subcadena_sin_repetidos(texto: str) -> int:
    posiciones = {}
    inicio = 0
    maximo = 0
    mejor_inicio = 0
    for fin in range(len(texto)):
        caracter = texto[fin]

        if caracter in posiciones and posiciones[caracter] >= inicio:
            inicio = posiciones[caracter] + 1

        posiciones[caracter] = fin

        longitud = fin - inicio + 1

        if longitud > maximo:
            maximo = longitud
            mejor_inicio = inicio

    return texto[mejor_inicio:mejor_inicio + maximo], maximo
print(subcadena_sin_repetidos("abcabcbb"))
print(subcadena_sin_repetidos(""))
print(subcadena_sin_repetidos("hola mundo hola"))
