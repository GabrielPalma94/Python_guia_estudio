'''Firma: fizzbuzz(n: int) -> list[str].
Devuelve las representaciones de los números de 1 a n, ambos incluidos. Para múltiplos de 3 usa "Fizz", de 5 "Buzz" y de ambos "FizzBuzz".
Ejemplo: fizzbuzz(5) devuelve ["1", "2", "Fizz", "4", "Buzz"].
Casos: para n <= 0, devuelve []; prueba también n = 15.
Variante: recibe los dos divisores como parámetros positivos.'''

while True:
    try:
        n = int(input('Ingrese el numero hasya donde sera la lista:'))
        break
    except ValueError:
        print('Ingrese un numero valido')
while True:
    try:
        divisor1 = int(input('Ingrese el primer divisor (mayor a cero):'))
        if divisor1 <= 0:
            print('Ingrese un numero positivo')
            raise ValueError
        break
    except ValueError:
        print('Ingrese un numero valido')

while True:
    try:
        divisor2 = int(input('Ingrese el segundo divisor (mayor a cero):'))
        if divisor2 <= 0:
            print('Ingrese un numero positivo')
            raise ValueError
        break
    except ValueError:
        print('Ingrese un numero valido')
if n <= 0:
    print([])
else:
    resultado = []
    for i in range(1, n + 1):
        if i % divisor1 == 0 and i % divisor2 == 0:
            resultado.append("FizzBuzz")
        elif i % divisor1 == 0:
            resultado.append("Fizz")
        elif i % divisor2 == 0:
            resultado.append("Buzz")
        else:
            resultado.append(str(i))
    print(resultado)