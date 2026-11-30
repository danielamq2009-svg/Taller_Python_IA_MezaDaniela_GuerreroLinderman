# Bitácora de IA — PromptCheck

**Integrantes:** Daniela Meza Quintero y Linderman Guerrero Ballesteros.

**Herramienta:** ChatGPT.

### Entrada 1 – Comprender estructuras de datos (ID 19)

- Integrante que la hizo: Linderman Guerrero Ballesteros.
- Herramienta: ChatGPT.
- Prompt completo (copiado tal cual): Explica por qué utilizar listas, diccionarios, tuplas y conjuntos en un programa de Python.
- Elementos del prompt: Instrucción: sí | Contexto: no | Datos de entrada: no | Indicador de salida: no.
- Técnica: zero-shot.
- Puntaje que le dio PromptCheck: **35/100 (Deficiente)**.
- Resumen de la respuesta de la IA:

  Según lo que necesite el programa, las listas permiten guardar varios elementos en orden y también modificarlos. Los diccionarios representan cada elemento con claves y valores. Las tuplas sirven para datos fijos sin modificarse. Los conjuntos evitan duplicados.

- Cómo verificamos la respuesta (lo probamos con un caso): Se creó una lista de diccionarios, una tupla de cuatro encabezados y un conjunto al que se añadió el ID 1 dos veces. El conjunto conservó un solo elemento. Se contrastó con importar_prompts() en archivos.py.
- Qué aceptamos, qué cambiamos y qué descartamos, y por qué: La explicación es coherente con el código. La versión inicial es general: no solicita ejemplos ni un formato. Se propone aceptarla como punto de partida y mejorarla en la entrada 4.

### Entrada 2 – Verificar detección de etiquetas (ID 20)

- Integrante que la hizo: Daniela Meza Quintero (por confirmar).
- Herramienta: ChatGPT.
- Prompt completo (copiado tal cual): 

```text
Actúa como tutor de Python para estudiantes de nivel básico. Evalúa si los siguientes textos contienen datos de entrada después de una etiqueta.

Ejemplo 1:

Entrada: Código: print(5)

Salida: True

Ejemplo 2:

Entrada: Código:

Salida: False

Datos: "Código: Responde en una tabla".

Clasifica el último caso y justifica la respuesta en un párrafo.
```
- Elementos del prompt: Instrucción: sí | Contexto: sí | Datos de entrada: sí | Indicador de salida: sí.
- Técnica: few-shot.
- Puntaje que le dio PromptCheck: **100/100 (Excelente)**.
- Resumen de la respuesta de la IA:

  La IA explicó que el último ejemplo no tiene un código como dato de entrada, sino una instrucción para responder en una tabla. Por eso la respuesta debería ser False. No es suficiente con encontrar la palabra Código: para saber si realmente hay código.

- Cómo verificamos la respuesta (lo probamos con un caso): Se probó detectar_etiquetas() con Código: print(5), Código: sin contenido y Código: Responde en una tabla. Los resultados fueron True, False y True. También se probó detectar_datos() con el último caso y devolvió True.
- Qué aceptamos, qué cambiamos y qué descartamos, y por qué: La explicación ayuda a entender el error. Se propone conservar la función porque sigue las reglas que definimos, pero no asumir que siempre detecta datos reales. No se cambió el código.

### Entrada 3 – Comprender ordenamiento burbuja (ID 21)

- Integrante que la hizo: Daniela Meza Quintero (por confirmar).
- Herramienta: ChatGPT.
- Prompt completo (copiado tal cual): 

```text
Actúa como profesor de Python para principiantes. Explica paso a paso cómo funciona el algoritmo de ordenamiento burbuja de mayor a menor, aplicando un desempate por el identificador menor.

Datos: ID 3 con 80 puntos, ID 1 con 80 puntos e ID 2 con 100 puntos.

Presenta cada comparación y cada intercambio en una tabla.
```
- Elementos del prompt: Instrucción: sí | Contexto: sí | Datos de entrada: sí | Indicador de salida: sí.
- Técnica: Chain-of-Thought.
- Puntaje que le dio PromptCheck: **100/100 (Excelente)**.
- Resumen de la respuesta de la IA:

  El algoritmo compara dos elementos que están uno al lado del otro. Si el siguiente tiene más puntos, los cambia de posición. Si tienen el mismo puntaje, primero va el que tiene el ID menor. Repite las comparaciones hasta que todo queda ordenado.

- Cómo verificamos la respuesta (lo probamos con un caso): Se ejecutó ordenar_ranking() con tres diccionarios: ID 3 con 80 puntos, ID 1 con 80 e ID 2 con 100. El resultado fue ID 2, ID 1 e ID 3, en ese orden.
- Qué aceptamos, qué cambiamos y qué descartamos, y por qué: Se propone aceptar la explicación porque el resultado coincide con la prueba. No fue necesario cambiar el algoritmo ni usar sort() o sorted(), ya que el código ordena con los ciclos for.

### Entrada 4 – Mejorar explicación de estructuras de datos (ID 22)

- Integrante que la hizo: Linderman Guerrero Ballesteros (por confirmar).
- Herramienta: ChatGPT.
- Prompt completo (copiado tal cual): 

```text
Actúa como tutor de Python para estudiantes de nivel básico que están desarrollando un evaluador de calidad de prompts.

Datos: el programa almacena los prompts en listas de diccionarios, utiliza conjuntos para evitar identificadores repetidos y tuplas para almacenar encabezados fijos.

Explica paso a paso por qué se utiliza cada estructura, cuáles son sus características y qué problemas resuelve dentro del programa.

Presenta la respuesta en una tabla con cuatro columnas: estructura, definición, aplicación y justificación.
```
- Elementos del prompt: Instrucción: sí | Contexto: sí | Datos de entrada: sí | Indicador de salida: sí.
- Técnica: Chain-of-Thought.
- Puntaje que le dio PromptCheck: **100/100 (Excelente)**.
- Resumen de la respuesta de la IA:

  La IA explicó para qué sirve cada estructura usando nuestro programa como ejemplo. La lista guarda todos los prompts, cada diccionario guarda el ID, título, tema y texto, la tupla guarda los encabezados del CSV y el conjunto ayuda a que no se repitan los ID. Con la tabla es más fácil entender para qué usamos cada una.

- Cómo verificamos la respuesta (lo probamos con un caso): Se revisó importar_prompts() en archivos.py y se compararon las estructuras con las de la entrada 1. Se ejecutó PromptCheck con ambos prompts: la primera versión obtuvo 35 puntos y la mejorada 100.
- Qué aceptamos, qué cambiamos y qué descartamos, y por qué: Se propone usar la segunda versión porque explica qué programa estamos haciendo, da información concreta y pide una tabla. Se descartó dejar el prompt tan general como el primero. No se modificó el código del evaluador.

## Error encontrado en la IA

Cuando ChatGPT generó el código de detectar_etiquetas(), la función quedó buscando una etiqueta y cualquier texto después de ella. Esto puede dar un resultado incorrecto, porque no todo lo que viene después de Código: es un fragmento de código.

En la prueba de la entrada 2, al escribir Código: Responde en una tabla, la función devolvió True cuando lo esperado era False. Lo comprobamos ejecutando detectar_etiquetas() y detectar_datos(). Por ahora se conserva la regla original y se reconoce esta limitación.

## Prompt mejorado

### Prompt original — Entrada 1 (ID 19)

```text
Explica por qué utilizar listas, diccionarios, tuplas y conjuntos en un programa de Python.
```

**Puntaje:** 35/100 (Deficiente).

### Prompt mejorado — Entrada 4 (ID 22)

```text
Actúa como tutor de Python para estudiantes de nivel básico que están desarrollando un evaluador de calidad de prompts.

Datos: el programa almacena los prompts en listas de diccionarios, utiliza conjuntos para evitar identificadores repetidos y tuplas para almacenar encabezados fijos.

Explica paso a paso por qué se utiliza cada estructura, cuáles son sus características y qué problemas resuelve dentro del programa.

Presenta la respuesta en una tabla con cuatro columnas: estructura, definición, aplicación y justificación.
```

**Puntaje:** 100/100 (Excelente).

| Versión | Puntaje | Clasificación |
|---|---:|---|
| Original | 35/100 | Deficiente |
| Mejorada | 100/100 | Excelente |

El puntaje aumentó 65 puntos porque la segunda versión agregó contexto, datos de entrada, una respuesta en tabla y una explicación paso a paso.

## Declaración de uso responsable de inteligencia artificial

Declaramos que utilizamos ChatGPT como apoyo en la revisión de requisitos, diseño de criterios, corrección del banco CSV, generación de los siete archivos Python, explicación de funciones y preparación de la documentación. Reconocemos que la IA nos apoyó con una revisión y guía completa del proyecto y que nuestra responsabilidad fue ejecutar, comprender y poder explicar el código, corregir errores y verificar los resultados.

| Parte del proyecto | Porcentaje aproximado de apoyo de IA |
|---|---:|
| Diseño de reglas y diagramas | 40 % |
| Banco de prompts | 10 % |
| Código de los módulos | 70 % |

Confirmamos que no compartimos datos personales ni sensibles en los ejercicios de programación; nuestros nombres se proporcionaron para preparar la documentación.


**Firmado por:**

Integrante 1: Daniela Meza Quintero  
Integrante 2: Linderman Guerrero Ballesteros 

Fecha: 29/11/2026

