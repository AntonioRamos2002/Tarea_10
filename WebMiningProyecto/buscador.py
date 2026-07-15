def buscar_palabra(indice, palabra):

    palabra = palabra.lower()

    if palabra in indice:
        return indice[palabra]

    return []