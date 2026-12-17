'''Firma: sumar_digitos(numero: int) -> int.
Recibe un entero no negativo y devuelve la suma de sus dígitos. Primera versión: usa operaciones aritméticas, sin convertirlo a texto.
Ejemplos: sumar_digitos(2048) == 14; sumar_digitos(0) == 0.
Variante: aceptar números negativos y sumar los dígitos de su valor absoluto.'''

def sumar_digitos(numero: int) -> int:
    # Tomamos el valor absoluto del número para manejar negativos
    numero = abs(numero)
    
    suma = 0
    while numero > 0:
        suma += numero % 10  # Sumamos el último dígito
        numero //= 10        # Eliminamos el último dígito
    
    return suma
print(sumar_digitos(2048))  # Debería imprimir 14
print(sumar_digitos(0))     # Debería imprimir 0