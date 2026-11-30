def ordenar_ranking(resultados):
    ranking = resultados.copy()
    cantidad = len(ranking)
    # Ordenamiento burbuja: comparar elementos vecinos.
    for i in range(cantidad - 1):
        for j in range(cantidad - 1 - i):
            actual = ranking[j]
            siguiente = ranking[j + 1]
            if actual["puntaje"] < siguiente["puntaje"] or (
                actual["puntaje"] == siguiente["puntaje"] and actual["id"] > siguiente["id"]
            ):
                ranking[j], ranking[j + 1] = ranking[j + 1], ranking[j]
    return ranking
