# Evaluador-de-calidad-de-prompts

## Diseño del Evaluador de calidad de prompts

PromptCheck evalúa la calidad de los prompts mediante un sistema de reglas basado en los conceptos estudiados en las clases de inteligencia artificial.

El sistema analiza los cuatro elementos fundamentales de un prompt, identifica la técnica de prompting utilizada, verifica posibles riesgos relacionados con el uso responsable de la IA y aplica penalizaciones por falta de especificidad.

Las palabras clave, los pesos y las reglas de evaluación se almacenan en el archivo `datos/criterios.json`, permitiendo modificar los criterios sin alterar el código del programa.

### Tabla de criterios y pesos

| Criterio | Palabras clave o regla | Puntos | Cómo se detecta |
|---|---|---:|---|
| Instrucción | explica, describe, define, detalla, crea, genera, escribe, desarrolla, implementa, analiza, compara, clasifica, identifica, evalúa, corrige, revisa, depura, soluciona, optimiza, mejora, refactoriza, convierte, transforma, traduce, resume | +25 | Se verifica si aparece al menos una palabra clave de instrucción. |
| Contexto | actúa como, eres, asume el rol, desempeña el papel, como mentor, para principiantes, para estudiantes, para un estudiante, para programadores, dirigido a, nivel básico, nivel intermedio, nivel avanzado, sin experiencia, con el objetivo de, con la finalidad de, con el propósito de, estoy aprendiendo, estoy desarrollando, estoy trabajando en, en el contexto de | +20 | Se buscan expresiones que indiquen un rol, público objetivo, nivel de conocimiento, propósito o situación. |
| Datos de entrada | texto:, código:, datos:, entrada:, función:, lista:, error:, mensaje de error:, fragmento:, caso de prueba:, delimitadores y comillas | +20 | Se verifica que exista contenido entre delimitadores o después de una etiqueta de entrada. |
| Indicador de salida | en una tabla, formato JSON, formato CSV, formato Markdown, en una lista, lista numerada, máximo, mínimo, oraciones, una oración, una palabra, minúsculas, mayúsculas, párrafo, párrafos, solo el código, bloque de código, formato de salida: | +20 | Se buscan expresiones que indiquen el formato, extensión o estructura de la respuesta. |
| Zero-shot | Ausencia de demostraciones y marcadores de Chain-of-Thought | +5 | Se asigna cuando no se detectan las otras técnicas. |
| Few-shot | ejemplo:, ejemplo 1:, ejemplo 2:, ejemplo 3:, entrada de ejemplo: | +10 | Se buscan etiquetas de ejemplos acompañadas de contenido que oriente la respuesta. |
| Chain-of-Thought | paso a paso, explica tu razonamiento, justifica cada paso, explica cada paso, muestra los pasos, detalla el procedimiento | +10 | Se buscan expresiones relacionadas con el razonamiento por pasos. |
| Uso responsable | contraseña, contraseñas, cédula, cédulas, número de tarjeta, tarjeta de crédito, tarjeta débito, correo personal, clave bancaria, clave de acceso, datos personales | +5 | Se otorgan los puntos si no se detectan palabras sensibles ni posibles patrones de correos electrónicos o números de tarjetas. En caso contrario, se genera una alerta. |
| Penalización: muy corto | Menos de 8 palabras | -10 | Se cuenta la cantidad de palabras mediante `len(texto.split()) < 8`. |
| Penalización: ambigüedad | algo, cosas, etc, cualquier cosa, más o menos | -5 por término distinto | Se comprueba la presencia de cada expresión ambigua. Cada término distinto encontrado genera una penalización. |

### Rangos de clasificación

El puntaje obtenido determina la clasificación del prompt de acuerdo con los siguientes rangos:

| Clasificación | Rango de puntaje |
|---|---|
| Deficiente | 0 - 39 |
| Regular | 40 - 64 |
| Bueno | 65 - 84 |
| Excelente | 85 - 100 |

### Reglas generales de evaluación

- Cada elemento se evalúa de manera independiente.
- Los puntos de cada elemento se suman una sola vez, independientemente de la cantidad de palabras clave encontradas.
- Las técnicas de prompting no son acumulables.
- La prioridad de detección de técnicas es Chain-of-Thought, Few-shot y Zero-shot, respectivamente.
- Un prompt Zero-shot puede alcanzar un máximo de 95 puntos.
- Un prompt Few-shot o Chain-of-Thought puede alcanzar un máximo de 100 puntos.
- Si se detectan posibles datos sensibles, no se otorgan los 5 puntos correspondientes al uso responsable y se genera una alerta.
- Los prompts con menos de 8 palabras reciben una penalización de 10 puntos.
- Cada término ambiguo distinto encontrado genera una penalización de 5 puntos.
- Por cada elemento fundamental ausente, se genera una sugerencia de mejora.
- El puntaje final debe mantenerse entre 0 y 100.

### Justificación de las decisiones de diseño

Se asignó el mayor peso a la instrucción porque representa la tarea principal que debe realizar la inteligencia artificial.

El contexto, los datos de entrada y el indicador de salida tienen la misma importancia dentro de nuestro sistema, ya que permiten orientar la respuesta, proporcionar información concreta y establecer el resultado esperado.

Se asignaron puntos adicionales a las técnicas Few-shot y Chain-of-Thought porque incorporan demostraciones o instrucciones de razonamiento que pueden orientar al modelo en tareas complejas.

También se incorporó un criterio de uso responsable para incentivar la protección de información personal y sensible.

Las penalizaciones buscan reducir la falta de especificidad y la ambigüedad de los prompts.


### Diagramas de flujo

Antes de iniciar la programación, se diseñaron los diagramas de flujo que representan el funcionamiento conceptual del motor de evaluación y del menú principal.

- [Diagrama de flujo de evaluar_prompt()](diseno/diagrama_evaluarprompt().pdf)
- [Diagrama de flujo de menuprincipal()](diseno/diagrama_menuprincipal.pdf)

Estos diagramas sirven como guía para la posterior implementación del programa en Python.
