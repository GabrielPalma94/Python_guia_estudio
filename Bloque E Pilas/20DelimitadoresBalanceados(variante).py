pila =[]
parejas ={')':'(',']':'[','}':'{' }

cadena = input('Ingrese el texto a analizar: ')
valido = True
for indice,c in enumerate(cadena):
    if c in '([{':
        pila.append(c)
    elif c in ')]}':
        if not pila:
            valido = False
            break
        u = pila.pop()
        if u != parejas[c]:
            valido = False
            print(f'Error en el caracter {c} en la posición {indice}')
            break
if pila:
    valido = False
print(valido)