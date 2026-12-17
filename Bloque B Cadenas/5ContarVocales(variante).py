import re 
texto = input("Ingrese un texto: ")
vocales = r'[aeiouAEIOUáéíóúü]'
texto_analizado = re.findall(vocales, texto,flags=re.IGNORECASE)
print(f"El texto contiene {len(texto_analizado)} vocales.")