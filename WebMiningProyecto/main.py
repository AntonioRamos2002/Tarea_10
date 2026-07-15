from crawler import descargar_paginas
from utilidades import limpiar_texto
from indexador import crear_indice
from buscador import buscar_palabra
from estadisticas import generar_estadisticas

documentos = {}
documentos_limpios = {}
indice = {}

while True:

    print("\n==============================")
    print("   WEB MINING - BUSCADOR")
    print("==============================")
    print("1. Descargar páginas")
    print("2. Buscar palabra")
    print("3. Generar estadísticas")
    print("4. Salir")

    opcion = input("\nSeleccione una opción: ")

    # ---------------------------------

    if opcion == "1":

        print("\nDescargando páginas...\n")

        documentos = descargar_paginas()

        documentos_limpios = {}

        for titulo, texto in documentos.items():
            documentos_limpios[titulo] = limpiar_texto(texto)

        indice = crear_indice(documentos_limpios)

        print("\nProceso terminado.")
        print("Páginas descargadas:", len(documentos))
        print("Palabras indexadas:", len(indice))

    # ---------------------------------

    elif opcion == "2":

        if not indice:
            print("\nPrimero descarga las páginas.")
            continue

        palabra = input("\nPalabra a buscar: ")

        resultado = buscar_palabra(indice, palabra)

        if resultado:

            print("\nLa palabra aparece en:\n")

            for doc in resultado:
                print("•", doc)

        else:

            print("\nNo se encontró.")

    # ---------------------------------

    elif opcion == "3":

        if not documentos_limpios:

            print("\nPrimero descarga las páginas.")
            continue

        generar_estadisticas(documentos_limpios)

    # ---------------------------------

    elif opcion == "4":

        print("\nGracias por usar el programa.")
        break

    # ---------------------------------

    else:

        print("\nOpción inválida.")