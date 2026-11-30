from ordenamiento import ordenar_ranking


def generar_reporte(resultados):
    if not resultados:
        return None

    ranking = ordenar_ranking(resultados)
    total = len(ranking)
    suma = 0
    por_clasificacion = {"Deficiente": 0, "Regular": 0, "Bueno": 0, "Excelente": 0}
    por_tecnica = {"zero-shot": 0, "few-shot": 0, "chain-of-thought": 0}
    alertas = []
    ranking_reporte = []
    posicion = 1

    for resultado in ranking:
        suma += resultado["puntaje"]
        por_clasificacion[resultado["clasificacion"]] += 1
        por_tecnica[resultado["tecnica"]] += 1
        if resultado["alerta_uso_responsable"]:
            alertas.append(resultado["id"])
        fila = resultado.copy()
        fila["posicion"] = posicion
        ranking_reporte.append(fila)
        posicion += 1

    mejor = ranking[0]
    peor = ranking[-1]
    # Si varios comparten el menor puntaje, usar el menor ID también aquí.
    for resultado in ranking:
        if resultado["puntaje"] == peor["puntaje"] and resultado["id"] < peor["id"]:
            peor = resultado

    return {
        "resumen": {
            "total_prompts": total,
            "promedio_puntaje": round(suma / total, 2),
            "mejor_prompt": {"id": mejor["id"], "puntaje": mejor["puntaje"]},
            "peor_prompt": {"id": peor["id"], "puntaje": peor["puntaje"]},
            "por_clasificacion": por_clasificacion,
            "por_tecnica": por_tecnica,
            "alertas_uso_responsable": alertas
        },
        "ranking": ranking_reporte
    }
