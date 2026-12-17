def aplanarlista_anidada(diccionario:dict,ruta=''):
    resultado = []
    for clave,valor in diccionario.items():
        if isinstance(valor, dict):
            nueva_ruta = f'{ruta}{clave}.'
            resultado.extend(aplanarlista_anidada(valor,nueva_ruta))
        else:
            resultado.append(f'{ruta}{clave}')
    return resultado
print(aplanarlista_anidada({'a':{'b':1},'c':2}))