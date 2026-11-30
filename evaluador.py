# Única variable global de estado: cuenta las evaluaciones de la sesión.
evaluaciones_sesion = 0


def normalizar(texto):
    texto = texto.lower()
    for signo in ".,;:!?¿¡()[]{}\"'`/\\-_=+<>|":
        texto = texto.replace(signo, " ")
    return " " + " ".join(texto.split()) + " "


def detectar_palabras(texto, palabras_clave):
    texto_normal = normalizar(texto)
    for palabra in set(palabras_clave):
        if normalizar(palabra) in texto_normal:
            return True
    return False


def detectar_etiquetas(texto, etiquetas):
    texto = texto.lower()
    for etiqueta in etiquetas:
        if etiqueta.lower() in texto:
            contenido = texto.split(etiqueta.lower(), 1)[1]
            if contenido.strip():
                return True
    return False


def detectar_datos(texto, configuracion):
    if detectar_etiquetas(texto, configuracion["palabras_clave"]):
        return True
    for delimitador in configuracion["delimitadores"]:
        partes = texto.split(delimitador)
        # Revisar pares de delimitadores cerrados con contenido.
        for i in range(1, len(partes) - 1, 2):
            if partes[i].strip():
                return True
    return False


def identificar_tecnica(texto, tecnicas):
    for tecnica in tecnicas["prioridad"]:
        if tecnica == "chain-of-thought":
            if detectar_palabras(texto, tecnicas[tecnica]["palabras_clave"]):
                return tecnica
        elif tecnica == "few-shot":
            if detectar_etiquetas(texto, tecnicas[tecnica]["palabras_clave"]):
                return tecnica
        elif tecnica == "zero-shot":
            return tecnica
    return "zero-shot"


def detectar_datos_sensibles(texto, configuracion):
    if detectar_palabras(texto, configuracion["palabras_clave"]):
        return True
    for palabra in texto.split():
        palabra = palabra.strip(".,;:!?¿¡()[]{}\"'")
        if configuracion["detectar_correo"] and palabra.count("@") == 1:
            partes = palabra.split("@")
            if partes[0] and "." in partes[1] and not partes[1].startswith(".") and not partes[1].endswith("."):
                return True
        numero = palabra.replace("-", "")
        if numero.isdigit() and configuracion["longitud_minima_tarjeta"] <= len(numero) <= configuracion["longitud_maxima_tarjeta"]:
            return True
    return False


def calcular_penalizaciones(texto, configuracion, sugerencias):
    descuento = 0
    if len(texto.split()) < configuracion["minimo_palabras"]:
        descuento += configuracion["puntaje_muy_corto"]
        sugerencias.append(configuracion["sugerencia_muy_corto"])

    ambiguas = []
    for palabra in configuracion["palabras_ambiguas"]:
        if palabra not in ambiguas and detectar_palabras(texto, [palabra]):
            descuento += configuracion["puntaje_ambiguedad"]
            ambiguas.append(palabra)
    if ambiguas:
        sugerencias.append(configuracion["sugerencia_ambiguedad"] + " Términos: " + ", ".join(ambiguas))
    return descuento


def clasificar_prompt(puntaje, clasificaciones):
    for nombre, rango in clasificaciones.items():
        if rango[0] <= puntaje <= rango[1]:
            if nombre not in ("Deficiente", "Regular", "Bueno", "Excelente"):
                raise ValueError("Nombre de clasificación no permitido.")
            return nombre
    raise ValueError("Los rangos no cubren el puntaje calculado.")


def sumar_puntos(*pesos):
    total = 0
    for peso in pesos:
        total += peso
    return total


def evaluar_prompt(texto, criterios):
    global evaluaciones_sesion
    puntaje_elementos = 0
    elementos = {}
    sugerencias = []

    for nombre, configuracion in criterios["elementos"].items():
        if nombre == "datos_entrada":
            detectado = detectar_datos(texto, configuracion)
        else:
            detectado = detectar_palabras(texto, configuracion["palabras_clave"])
        elementos[nombre] = detectado
        if detectado:
            puntaje_elementos += configuracion["peso"]
        else:
            sugerencias.append(configuracion["sugerencia"])

    tecnica = identificar_tecnica(texto, criterios["tecnicas"])
    peso_tecnica = criterios["tecnicas"][tecnica]["peso"]
    alerta = detectar_datos_sensibles(texto, criterios["uso_responsable"])
    peso_uso = 0
    if alerta:
        sugerencias.append(criterios["uso_responsable"]["sugerencia"])
    else:
        peso_uso = criterios["uso_responsable"]["peso"]

    puntaje = sumar_puntos(puntaje_elementos, peso_tecnica, peso_uso)
    descuento = calcular_penalizaciones(texto, criterios["penalizaciones"], sugerencias)
    puntaje -= descuento
    if puntaje < 0:
        puntaje = 0
    elif puntaje > 100:
        puntaje = 100

    resultado = {
        "puntaje": puntaje,
        "clasificacion": clasificar_prompt(puntaje, criterios["clasificaciones"]),
        "tecnica": tecnica,
        "elementos": elementos,
        "sugerencias": sugerencias,
        "alerta_uso_responsable": alerta
    }
    evaluaciones_sesion += 1
    return resultado


def evaluar_todos(prompts, criterios):
    resultados = []
    try:
        # Comprobar que existan las secciones y criterios mínimos.
        for nombre in ("instruccion", "contexto", "datos_entrada", "indicador_salida"):
            criterios["elementos"][nombre]
        for prompt in prompts:
            resultado = evaluar_prompt(prompt["texto"], criterios)
            resultado["id"] = prompt["id"]
            resultado["titulo"] = prompt["titulo"]
            resultados.append(resultado)
    except (KeyError, TypeError, ValueError, AttributeError, IndexError) as error:
        print(f"Configuración de criterios inválida: {error}")
        return None
    return resultados
