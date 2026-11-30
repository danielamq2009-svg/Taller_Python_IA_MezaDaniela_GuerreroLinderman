from validaciones import leer_texto, leer_entero, leer_prompt, confirmar, buscar_prompt


def mostrar_menu():
    print("\n========== PromptCheck ==========")
    print("1. Importar o recargar prompts")
    print("2. Listar prompts de 5 en 5")
    print("3. Agregar un prompt")
    print("4. Editar un prompt")
    print("5. Eliminar un prompt")
    print("6. Evaluar todos los prompts")
    print("7. Ver detalle de evaluación")
    print("8. Ver ranking")
    print("9. Exportar reporte JSON")
    print("10. Ver historial")
    print("11. Salir")
    return


def listar_prompts(prompts):
    if not prompts:
        print("No hay prompts disponibles.")
        return
    lector = iter(prompts)
    mostrados = 0
    while mostrados < len(prompts):
        print("\n--- Listado de prompts ---")
        for i in range(5):
            prompt = next(lector, None)
            if prompt is None:
                break
            print(f'ID: {prompt["id"]} | {prompt["titulo"]} | {prompt["tema"]}')
            print(prompt["texto"])
            print("-" * 30)
            mostrados += 1
        if mostrados < len(prompts):
            if not confirmar("¿Mostrar los siguientes cinco?"):
                return
    print("Fin del listado.")
    return


def pedir_datos(id_prompt):
    titulo = leer_texto("Título: ")
    if titulo is None:
        return None
    tema = leer_texto("Tema: ")
    if tema is None:
        return None
    texto = leer_prompt()
    if texto is None:
        return None
    return {"id": id_prompt, "titulo": titulo, "tema": tema, "texto": texto}


def agregar_prompt(prompts):
    id_prompt = leer_entero("ID del nuevo prompt: ")
    if id_prompt is None:
        return None
    if buscar_prompt(prompts, id_prompt) is not None:
        print("El ID ya existe.")
        return None
    prompt = pedir_datos(id_prompt)
    if prompt is None:
        return None
    nuevos = prompts.copy()
    nuevos.append(prompt)
    return nuevos


def editar_prompt(prompts):
    id_prompt = leer_entero("ID del prompt a editar: ")
    if id_prompt is None:
        return None
    anterior = buscar_prompt(prompts, id_prompt)
    if anterior is None:
        print("El ID no existe.")
        return None
    print(f'Prompt actual: {anterior["titulo"]}\n{anterior["texto"]}')
    nuevo = pedir_datos(id_prompt)
    if nuevo is None:
        return None
    nuevos = prompts.copy()
    for i in range(len(nuevos)):
        if nuevos[i]["id"] == id_prompt:
            nuevos[i] = nuevo
            break
    return nuevos


def eliminar_prompt(prompts):
    id_prompt = leer_entero("ID del prompt a eliminar: ")
    if id_prompt is None:
        return None
    prompt = buscar_prompt(prompts, id_prompt)
    if prompt is None:
        print("El ID no existe.")
        return None
    print(f'Prompt seleccionado: {prompt["titulo"]}\n{prompt["texto"]}')
    if not confirmar("¿Confirmas la eliminación?"):
        print("Eliminación cancelada.")
        return None
    nuevos = prompts.copy()
    nuevos.remove(prompt)
    return nuevos


def mostrar_detalle(resultados, id_prompt):
    resultado = buscar_prompt(resultados, id_prompt)
    if resultado is None:
        print("No hay evaluación para ese ID. Evalúa primero el banco.")
        return
    print(f'\n{resultado["titulo"]} — {resultado["puntaje"]}/100')
    print("Clasificación:", resultado["clasificacion"])
    print("Técnica:", resultado["tecnica"])
    for elemento, detectado in resultado["elementos"].items():
        print(elemento + ":", "Detectado" if detectado else "No detectado")
    print("Alerta de uso responsable:", "Sí" if resultado["alerta_uso_responsable"] else "No")
    print("Sugerencias:")
    if not resultado["sugerencias"]:
        print("Sin sugerencias.")
    for sugerencia in resultado["sugerencias"]:
        print("-", sugerencia)
    return


def mostrar_ranking(ranking):
    if not ranking:
        print("Evalúa primero el banco de prompts.")
        return
    posicion = 1
    for resultado in ranking:
        print(f'{posicion}. ID {resultado["id"]} | {resultado["titulo"]} | '
              f'{resultado["puntaje"]}/100 | {resultado["clasificacion"]}')
        posicion += 1
    return
