'''Firma: invertir_cadena(texto: str) -> str.
Devuelve el texto en orden inverso, conservando mayúsculas, espacios y signos.
Ejemplos: "backend" produce "dnekcab"; "Hola!" produce "!aloH".
Casos: "" devuelve ""; un carácter queda igual; "a b" produce "b a".
Primera versión: usa un ciclo, sin [::-1] ni reversed().
Variante: escribe otra versión usando las herramientas de Python y compara sus costos.'''

def invertir_cadena(texto: str) -> str:
    texto_invertido = texto[::-1]
    return texto_invertido
print(invertir_cadena('Hola mundo'))