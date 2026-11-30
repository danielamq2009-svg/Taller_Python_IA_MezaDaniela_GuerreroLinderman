def leer_texto(mensaje):
    while True:
        try:
            texto = input(mensaje).strip()
        except (EOFError, KeyboardInterrupt):
            print("\nEntrada interrumpida.")
            return None
        if texto:
            return texto
        print("El campo no puede estar vacío.")


def leer_entero(mensaje, minimo=1, maximo=None):
    while True:
        try:
            numero = int(input(mensaje))
        except ValueError:
            print("Ingresa un número entero.")
        except (EOFError, KeyboardInterrupt):
            print("\nEntrada interrumpida.")
            return None
        else:
            if numero < minimo or (maximo is not None and numero > maximo):
                print("Número fuera del rango permitido.")
            else:
                return numero


def leer_prompt():
    print("Escribe el prompt. Escribe FIN en una línea aparte para terminar.")
    lineas = []
    while True:
        try:
            linea = input()
        except (EOFError, KeyboardInterrupt):
            print("\nEntrada interrumpida.")
            return None
        if linea == "FIN":
            texto = "\n".join(lineas)
            if texto.strip():
                return texto
            print("El prompt no puede estar vacío.")
        else:
            lineas.append(linea)


def confirmar(mensaje):
    while True:
        respuesta = leer_texto(mensaje + " (s/n): ")
        if respuesta is None:
            return False
        if respuesta.lower() in ("s", "si", "sí"):
            return True
        if respuesta.lower() in ("n", "no"):
            return False
        print("Responde s o n.")


def buscar_prompt(prompts, id_prompt):
    for prompt in prompts:
        if prompt["id"] == id_prompt:
            return prompt
    return None
