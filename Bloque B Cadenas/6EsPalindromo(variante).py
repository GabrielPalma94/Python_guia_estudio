import re
texto = input("Ingrese el texto a evaluar: ")
texto2 = texto.lower()
texto_limpio = re.sub(r'[\W]+', '', texto2)
if texto_limpio == texto_limpio[::-1]:
    print(True)
else:
    print(False)