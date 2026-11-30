import archivos
import validaciones
import evaluador
import ordenamiento
import reportes
import menu


def aplicar_cambio(prompts, nuevos, accion):
    if nuevos is None:
        archivos.registrar_historial(accion + ": no realizada")
        return prompts, False
    if archivos.guardar_prompts(nuevos):
        print("Cambios guardados. Vuelve a evaluar el banco.")
        archivos.registrar_historial(accion + ": completada")
        return nuevos, True
    archivos.registrar_historial(accion + ": error al guardar")
    return prompts, False


def menuprincipal():
    print("Bienvenido a PromptCheck.")
    prompts = archivos.importar_prompts()
    if prompts is None:
        prompts = []
        archivos.registrar_historial("Importar (inicio): error")
    else:
        archivos.registrar_historial(f"Importar (inicio): {len(prompts)} prompts")
    resultados = []

    while True:
        menu.mostrar_menu()
        opcion = validaciones.leer_entero("Selecciona una opción: ", 1, 11)
        if opcion is None or opcion == 11:
            print("Evaluaciones realizadas en esta sesión:", evaluador.evaluaciones_sesion)
            print("Hasta pronto.")
            return

        if opcion == 1:
            nuevos = archivos.importar_prompts()
            if nuevos is not None:
                prompts = nuevos
                resultados = []
                print(f"Se importaron {len(prompts)} prompts.")
                archivos.registrar_historial(f"Importar: {len(prompts)} prompts")
            else:
                archivos.registrar_historial("Importar: error")

        elif opcion == 2:
            menu.listar_prompts(prompts)

        elif opcion in (3, 4, 5):
            if opcion == 3:
                nuevos = menu.agregar_prompt(prompts)
                accion = "Agregar"
            elif opcion == 4:
                nuevos = menu.editar_prompt(prompts)
                accion = "Editar"
            else:
                nuevos = menu.eliminar_prompt(prompts)
                accion = "Eliminar"
            prompts, cambiado = aplicar_cambio(prompts, nuevos, accion)
            if cambiado:
                resultados = []

        elif opcion == 6:
            resultados = []
            if not prompts:
                print("No hay prompts disponibles.")
                archivos.registrar_historial("Evaluar: banco vacío")
            else:
                criterios = archivos.cargar_criterios()
                if criterios is not None:
                    evaluados = evaluador.evaluar_todos(prompts, criterios)
                    if evaluados is not None:
                        resultados = evaluados
                        print(f"Se evaluaron {len(resultados)} prompts.")
                        archivos.registrar_historial(f"Evaluar: {len(resultados)} prompts")
                    else:
                        archivos.registrar_historial("Evaluar: criterios inválidos")
                else:
                    archivos.registrar_historial("Evaluar: error de criterios")

        elif opcion == 7:
            id_prompt = validaciones.leer_entero("ID del prompt: ")
            if id_prompt is not None:
                if validaciones.buscar_prompt(prompts, id_prompt) is None:
                    print("El ID no existe.")
                else:
                    menu.mostrar_detalle(resultados, id_prompt)

        elif opcion == 8:
            menu.mostrar_ranking(ordenamiento.ordenar_ranking(resultados))

        elif opcion == 9:
            reporte = reportes.generar_reporte(resultados)
            if reporte is None:
                print("Evalúa primero el banco de prompts.")
                archivos.registrar_historial("Exportar: sin evaluaciones")
            elif archivos.guardar_reporte(reporte):
                print("Reporte guardado en datos/reporte_prompts.json.")
                archivos.registrar_historial("Exportar: completada")
            else:
                archivos.registrar_historial("Exportar: error al guardar")

        elif opcion == 10:
            historial = archivos.leer_historial()
            if historial is not None:
                print(historial if historial.strip() else "El historial está vacío.")


if __name__ == "__main__":
    menuprincipal()
