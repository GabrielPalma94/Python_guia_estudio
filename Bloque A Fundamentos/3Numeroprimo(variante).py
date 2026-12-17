'''Firma: es_primo(numero: int) -> bool.
Un primo es un entero mayor que 1 cuyos divisores positivos son únicamente 1 y él mismo.
Ejemplos: es_primo(7) devuelve True; es_primo(9) devuelve False.
Casos: negativos, 0 y 1 devuelven False; 2 devuelve True.
Variante: después de una solución correcta, investiga hasta qué divisor necesitas comprobar y justifica ese límite.'''

def es_primo(numero: int) -> bool:
    lista1 = []
    lista2 = []
    if numero <= 1:
        return False
    else:
        for i in range(2, numero + 1):
            if i not in lista2:
                lista1.append(i)
                for j in range(i * i, numero + 1, i):
                    lista2.append(j)
    if numero in lista1:
        return True
    else:
        return False
print(es_primo(103))  # True
print(es_primo(33))    # False