cadena = input('Ingrese un texto: ')
resultado = ""
for i in range(len(cadena) - 1, -1, -1):
    resultado += cadena[i]
print(resultado)