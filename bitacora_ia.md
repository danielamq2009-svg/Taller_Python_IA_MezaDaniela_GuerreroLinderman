# Bitácora de IA — PromptCheck

**Integrantes:** Daniela Meza Quintero y Linderman Guerrero Ballesteros.

**Herramienta:** ChatGPT.

### Entrada 1 – Comprender estructuras de datos (ID 19)

- Integrante asignado: Linderman Guerrero Ballesteros.
- Herramienta: ChatGPT.
- Prompt completo (copiado tal cual): Explica por qué utilizar listas, diccionarios, tuplas y conjuntos en un programa de Python.
- Elementos del prompt: Instrucción: sí | Contexto: no | Datos de entrada: no | Indicador de salida: no.
- Técnica: zero-shot.
- Puntaje que le dio PromptCheck: **35/100 (Deficiente)**.
- Resumen de la respuesta de la IA:

  Según lo que necesite el programa, las listas permiten guardar varios elementos en orden y también modificarlos. Los diccionarios representan cada elemento con claves y valores. Las tuplas sirven para datos fijos sin modificarse. Los conjuntos evitan duplicados.

- Cómo se verificó la respuesta (prueba con un caso): Se creó una lista de diccionarios, una tupla de cuatro encabezados y un conjunto al que se añadió el ID 1 dos veces. El conjunto conservó un solo elemento. Se contrastó con importar_prompts() en archivos.py.
- Qué aceptamos, qué cambiamos y qué descartamos, y por qué: La explicación es coherente con el código. La versión inicial es general: no solicita ejemplos ni un formato. La explicación sirve como punto de partida para la comparación del apartado Prompt mejorado.

### Entrada 2 – Verificar detección de etiquetas (ID 20)

- Integrante asignado: Daniela Meza Quintero.
- Herramienta: ChatGPT.
- Prompt completo (copiado tal cual): 

  Actúa como tutor de Python para estudiantes de nivel básico. Evalúa si los siguientes textos contienen datos de entrada después de una etiqueta.

  Ejemplo 1:

  Entrada: Código: print(5)

  Salida: True

  Ejemplo 2:

  Entrada: Código:

  Salida: False

  Datos: "Código: Responde en una tabla".

  Clasifica el último caso y justifica la respuesta en un párrafo.

- Elementos del prompt: Instrucción: sí | Contexto: sí | Datos de entrada: sí | Indicador de salida: sí.
- Técnica: few-shot.
- Puntaje que le dio PromptCheck: **100/100 (Excelente)**.
- Resumen de la respuesta de la IA:

  La IA explicó que el último ejemplo no tiene un código como dato de entrada, sino una instrucción para responder en una tabla. Por eso la respuesta debería ser False. No es suficiente con encontrar la palabra Código: para saber si realmente hay código.

- Cómo se verificó la respuesta (prueba con un caso): Se probó detectar_etiquetas() con Código: print(5), Código: sin contenido y Código: Responde en una tabla. Los resultados fueron True, False y True. También se probó detectar_datos() con el último caso y devolvió True.
- Qué aceptamos, qué cambiamos y qué descartamos, y por qué: La explicación ayuda a entender el error. Conservamos la función porque sigue las reglas que definimos, pero no asumir que siempre detecta datos reales. No se cambió el código.

### Entrada 3 – Comprender ordenamiento burbuja (ID 21)

- Integrante asignado: Daniela Meza Quintero.
- Herramienta: ChatGPT.
- Prompt completo (copiado tal cual): 

  Actúa como profesor de Python para principiantes. Explica paso a paso cómo funciona el algoritmo de ordenamiento burbuja de mayor a menor, aplicando un desempate por el identificador menor.

  Datos: ID 3 con 80 puntos, ID 1 con 80 puntos e ID 2 con 100 puntos.

  Presenta cada comparación y cada intercambio en una tabla.

- Elementos del prompt: Instrucción: sí | Contexto: sí | Datos de entrada: sí | Indicador de salida: sí.
- Técnica: Chain-of-Thought.
- Puntaje que le dio PromptCheck: **100/100 (Excelente)**.
- Resumen de la respuesta de la IA:

  El algoritmo compara dos elementos que están uno al lado del otro. Si el siguiente tiene más puntos, los cambia de posición. Si tienen el mismo puntaje, primero va el que tiene el ID menor. Repite las comparaciones hasta que todo queda ordenado.

- Cómo se verificó la respuesta (prueba con un caso): Se ejecutó ordenar_ranking() con tres diccionarios: ID 3 con 80 puntos, ID 1 con 80 e ID 2 con 100. El resultado fue ID 2, ID 1 e ID 3, en ese orden.
- Qué aceptamos, qué cambiamos y qué descartamos, y por qué: La explicación coincide con el resultado de la prueba. No fue necesario cambiar el algoritmo ni usar sort() o sorted(), ya que el código ordena con los ciclos for.

### Entrada 4 – Comprender el manejo de excepciones (ID 22)

- Integrante asignado: Linderman Guerrero Ballesteros.
- Herramienta: ChatGPT.
- Prompt completo (copiado tal cual): Explica las diferencias entre try, except, else y finally en Python para estudiantes de nivel básico. Utiliza como referencia la lectura de archivos CSV y JSON. Presenta la respuesta en una tabla con la función y un ejemplo de cada instrucción.
- Elementos del prompt: Instrucción: sí | Contexto: sí | Datos de entrada: no | Indicador de salida: sí.
- Técnica: zero-shot.
- Puntaje que le dio PromptCheck: **75/100 (Bueno)**.
- Resumen de la respuesta de la IA:

  El try sirve para intentar ejecutar un código que puede dar un error. El except permite manejar el error sin que se cierre el programa. El else se ejecuta cuando no ocurre una excepción en el try y el finally se ejecuta al final, haya ocurrido un error o no.

- Cómo se verificó la respuesta (prueba con un caso): Se probó importar_prompts() con un CSV que no existe y cargar_criterios() con un JSON dañado. En ambos casos el programa mostró un mensaje y devolvió None. Con un JSON válido devolvió los criterios. También se probó guardar_reporte() con una ruta válida y otra inválida; en ambos casos se mostró el mensaje final de exportación.
- Qué aceptamos, qué cambiamos y qué descartamos, y por qué: La explicación ayuda a entender cómo funciona el manejo de errores en archivos.py. No se necesitó cambiar el código porque las funciones respondieron como se esperaba en las pruebas.

## Error encontrado en la IA

Cuando ChatGPT generó el código de detectar_etiquetas(), la función quedó buscando una etiqueta y cualquier texto después de ella. Esto puede dar un resultado incorrecto, porque no todo lo que viene después de Código: es un fragmento de código.

En la prueba de la entrada 2, al escribir Código: Responde en una tabla, la función devolvió True cuando lo esperado era False. Se comprobó ejecutando detectar_etiquetas() y detectar_datos(). Por ahora se conserva la regla original y se reconoce esta limitación.

## Prompt mejorado — ID 19

### Versión original (ID 19)

Explica por qué utilizar listas, diccionarios, tuplas y conjuntos en un programa de Python.

**Puntaje:** 35/100 (Deficiente).

### Versión mejorada del mismo prompt (ID 19)

Actúa como tutor de Python para estudiantes de nivel básico que están desarrollando un evaluador de calidad de prompts.

Datos: el programa almacena los prompts en listas de diccionarios, utiliza conjuntos para evitar identificadores repetidos y tuplas para almacenar encabezados fijos.

Explica paso a paso por qué se utiliza cada estructura, cuáles son sus características y qué problemas resuelve dentro del programa.

Presenta la respuesta en una tabla con cuatro columnas: estructura, definición, aplicación y justificación.

**Puntaje:** 100/100 (Excelente).

| Versión del ID 19 | Puntaje | Clasificación |
|---|---:|---|
| Original | 35/100 | Deficiente |
| Mejorada | 100/100 | Excelente |

El puntaje aumentó 65 puntos porque agregamos el contexto del programa, los datos de entrada, una explicación paso a paso y un formato de salida en tabla. La versión original permanece en el CSV; la nueva versión se evaluó por separado para esta comparación, sin agregar otro ID.

## Declaración de uso responsable de inteligencia artificial

Declaramos que utilizamos ChatGPT como apoyo en la revisión de requisitos, diseño de criterios, corrección del banco CSV, generación de los siete archivos Python, explicación de funciones y preparación de la documentación, incluido el guion del video y el formato de la declaración. Reconocemos que la IA nos apoyó con una revisión y guía completa del proyecto y que nuestra responsabilidad fue ejecutar, comprender y poder explicar el código, corregir errores y verificar los resultados.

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


