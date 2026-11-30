import csv
import json


def importar_prompts(ruta="datos/prompts.csv"):
    prompts = []
    ids = set()
    campos = ("id", "titulo", "tema", "texto")

    try:
        with open(ruta, "r", encoding="utf-8-sig", newline="") as archivo:
            lector = csv.reader(archivo, delimiter=";", strict=True)
            encabezados = next(lector, None)
            if encabezados is None or tuple(encabezados) != campos:
                print("El CSV debe tener los encabezados id;titulo;tema;texto.")
                return None

            numero_fila = lector.line_num + 1
            for fila in lector:
                if len(fila) != 4:
                    print(f"Fila {numero_fila}: cantidad incorrecta de campos.")
                elif not fila[0].strip() or not fila[1].strip() or not fila[2].strip() or not fila[3].strip():
                    print(f"Fila {numero_fila}: información incompleta.")
                else:
                    try:
                        id_prompt = int(fila[0])
                    except ValueError:
                        print(f"Fila {numero_fila}: ID no numérico.")
                    else:
                        if id_prompt <= 0 or id_prompt in ids:
                            print(f"Fila {numero_fila}: ID inválido o repetido.")
                        else:
                            prompts.append({"id": id_prompt, "titulo": fila[1].strip(),
                                            "tema": fila[2].strip(), "texto": fila[3]})
                            ids.add(id_prompt)
                numero_fila = lector.line_num + 1

    except FileNotFoundError:
        print("No se encontró el archivo de prompts.")
        return None
    except (OSError, UnicodeError, csv.Error) as error:
        print(f"No se pudo leer el CSV: {error}")
        return None
    else:
        return prompts


def guardar_prompts(prompts, ruta="datos/prompts.csv"):
    try:
        with open(ruta, "w", encoding="utf-8", newline="") as archivo:
            escritor = csv.writer(archivo, delimiter=";")
            escritor.writerow(("id", "titulo", "tema", "texto"))
            for prompt in prompts:
                escritor.writerow((prompt["id"], prompt["titulo"], prompt["tema"], prompt["texto"]))
    except (OSError, UnicodeError, csv.Error) as error:
        print(f"No se pudo guardar el CSV: {error}")
        return False
    return True


def cargar_criterios(ruta="datos/criterios.json"):
    try:
        with open(ruta, "r", encoding="utf-8-sig") as archivo:
            criterios = json.load(archivo)
    except FileNotFoundError:
        print("No se encontró el JSON de criterios.")
        return None
    except json.JSONDecodeError:
        print("El JSON de criterios está dañado.")
        return None
    except (OSError, UnicodeError) as error:
        print(f"No se pudo leer el JSON: {error}")
        return None
    else:
        return criterios


def guardar_reporte(reporte, ruta="datos/reporte_prompts.json"):
    try:
        with open(ruta, "w", encoding="utf-8") as archivo:
            json.dump(reporte, archivo, ensure_ascii=False, indent=4)
    except (OSError, UnicodeError) as error:
        print(f"No se pudo exportar el reporte: {error}")
        return False
    finally:
        print("Proceso de exportación finalizado.")
    return True


def registrar_historial(accion, ruta="datos/historial.txt"):
    try:
        with open(ruta, "a", encoding="utf-8") as archivo:
            archivo.write(accion + "\n")
    except (OSError, UnicodeError) as error:
        print(f"No se pudo registrar el historial: {error}")
        return False
    return True


def leer_historial(ruta="datos/historial.txt"):
    try:
        with open(ruta, "r", encoding="utf-8") as archivo:
            contenido = archivo.read()
    except FileNotFoundError:
        print("Todavía no existe el historial.")
        return None
    except (OSError, UnicodeError) as error:
        print(f"No se pudo leer el historial: {error}")
        return None
    return contenido
