from collections import Counter
import pandas as pd
import matplotlib.pyplot as plt
import os

def generar_estadisticas(documentos_limpios):

    contador = Counter()

    for palabras in documentos_limpios.values():
        contador.update(palabras)

    # Crear carpeta resultados
    os.makedirs("resultados", exist_ok=True)

    # ----------------------------
    # Tabla de frecuencias
    # ----------------------------
    tabla = pd.DataFrame(
        contador.items(),
        columns=["Palabra", "Frecuencia"]
    )

    tabla = tabla.sort_values(
        by="Frecuencia",
        ascending=False
    )

    tabla.to_csv(
        "resultados/frecuencias.csv",
        index=False,
        encoding="utf-8-sig"
    )

    # ----------------------------
    # Tabla documentos
    # ----------------------------
    tabla_docs = pd.DataFrame({
        "Documento": documentos_limpios.keys(),
        "Número de palabras":
            [len(x) for x in documentos_limpios.values()]
    })

    tabla_docs.to_csv(
        "resultados/documentos.csv",
        index=False,
        encoding="utf-8-sig"
    )

    # ----------------------------
    # Gráfica 1
    # ----------------------------
    top10 = tabla.head(10)

    plt.figure(figsize=(10,5))
    plt.bar(top10["Palabra"], top10["Frecuencia"])
    plt.xticks(rotation=45)
    plt.title("Top 10 palabras")
    plt.tight_layout()
    plt.savefig("resultados/grafica1.png")

    # ----------------------------
    # Gráfica 2
    # ----------------------------
    plt.figure(figsize=(8,5))
    plt.bar(
        tabla_docs["Documento"],
        tabla_docs["Número de palabras"]
    )
    plt.title("Palabras por documento")
    plt.tight_layout()
    plt.savefig("resultados/grafica2.png")

    # ----------------------------
    # Gráfica 3
    # ----------------------------
    plt.figure(figsize=(8,8))
    plt.pie(
        tabla_docs["Número de palabras"],
        labels=tabla_docs["Documento"],
        autopct="%1.1f%%"
    )
    plt.title("Distribución del contenido")
    plt.savefig("resultados/grafica3.png")

    print("\n========== MÉTRICAS ==========")
    print("Documentos:", len(documentos_limpios))
    print("Palabras únicas:", len(contador))
    print("Palabras totales:", sum(contador.values()))
    print("Palabra más frecuente:", contador.most_common(1)[0][0])
    print("Frecuencia:", contador.most_common(1)[0][1])

    print("\nResultados guardados en la carpeta 'resultados'")