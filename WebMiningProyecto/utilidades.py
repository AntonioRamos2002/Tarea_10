import re

STOPWORDS = {
    "el","la","los","las","un","una","unos","unas",
    "de","del","y","o","en","con","por","para",
    "que","es","son","se","al","como","más","su",
    "sus","a","e","u","lo","le","les","ya","también"
}

def limpiar_texto(texto):
    # Convertir a minúsculas
    texto = texto.lower()

    # Eliminar signos y números
    texto = re.sub(r'[^a-záéíóúñü\s]', ' ', texto)

    # Separar palabras
    palabras = texto.split()

    # Quitar stopwords
    palabras = [p for p in palabras if p not in STOPWORDS]

    return palabras