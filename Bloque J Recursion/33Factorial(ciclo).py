def factorial(n:int):
    if n < 0:
        return ValueError('No existen valores negativos')
    resultado = 1
    for i in range(1, n + 1):
        resultado *= i
    return resultado
print(factorial(5))