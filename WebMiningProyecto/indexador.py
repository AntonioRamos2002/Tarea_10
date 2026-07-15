from collections import defaultdict

def crear_indice(documentos_limpios):

    indice = defaultdict(list)

    for documento, palabras in documentos_limpios.items():

        for palabra in set(palabras):

            indice[palabra].append(documento)

    return indice