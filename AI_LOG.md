# AI_LOG · Team Challenge Hundir la flota

Este registro no cuenta para la nota. Sirve para ver dónde vais solos y dónde os apoyáis. Si no habéis usado IA en una parte, dejad el nivel en 0: también es un dato útil.

**Grupo:** Beatriz Martinez

**Herramientas usadas:** ChatGPT

> El repositorio es público: no pongáis datos personales ni contraseñas en los prompts que copiéis aquí.

## Resumen por módulo

Niveles: **0** sin IA · **1** consulta puntual, el código es nuestro · **2** la IA escribe partes y las adaptamos · **3** casi todo lo escribe la IA

| Módulo | Quién lo ha llevado | Nivel de IA (0-3) | Nº de prompts | ¿Lo podríais repetir sin IA? (sí / en parte / no) |
|---|---|---|---|---|
| `variables.py` |Beatriz|0|0|Si|
| `clases.py` |Beatriz|2|4|En parte|
| `funciones.py` |Beatriz|1|2|Si|
| `main.py` |Beatriz|1|2|Si|
| `README.md` |Beatriz|3|1|Si|

## Registro de prompts

Copiad este bloque por cada prompt que haya influido en vuestro código.

El registro recoge las consultas más relevantes que han influido realmente. No se incluyen las consultas generales de aprendizaje o revisión general de sintaxis

### clases.py · Prompt 1

- Objetivo: Repasar la programación orientada a objetos.
- Prompt resumido: ¿Puedes recordarme cómo funcionan las clases, los objetos, los atributos, los métodos y el constructor en Python?
- Respuesta relevante: Explicación de los conceptos y del funcionamiento de self y _init_.
- Cambios: Apliqué estos conceptos a la clase Tablero.
- Comprobación: Revisé la estructura de los objetos y sus atributos.
- Decisión propia: Utilizar una única clase para ambos jugadores.

### clases.py · Prompt 2

- Objetivo: Revisar el método recibir_disparo().
- Prompt resumido: ¿Puedes revisar si la lógica de mi método es correcta y si estoy actualizando bien los dos arrays?
- Respuesta relevante: Corrección de los valores devueltos y revisión de las comprobaciones.
- Cambios: Ajusté los return y la validación de los límites.
- Comprobación: Revisión de los posibles resultados del disparo.
- Decisión propia: Mantener la validación de coordenadas dentro del método como medida de seguridad.

### clases.py · Prompt 3

- Objetivo: Comprobar si quedan barcos en el tablero.
- Prompt resumido: ¿Cómo puedo comprobar con NumPy si existe alguna casilla que todavía contenga un barco?
- Respuesta relevante: Utilizar una máscara booleana y el método any().
- Cambios: Separé la lógica utilizando una variable auxiliar y un if.
- Comprobación: Revisión del funcionamiento de las máscaras booleanas.
- Decisión propia: Priorizar un código fácil de entender frente a una solución más compacta.

### clases.py · Prompt 4

- Objetivo: Implementar la colocación aleatoria de los barcos.
- Prompt resumido: ¿Cómo implementarías la colocación aleatoria de los barcos teniendo en cuenta su eslora, orientación, límites y posibles solapamientos?
- Respuesta relevante: Propuesta basada en bucles y una lista auxiliar de coordenadas.
- Cambios: Adapté el código y separé las comprobaciones de filas y columnas.
- Comprobación: Revisión de la lógica de las cuatro orientaciones.
- Decisión propia: Validar todas las coordenadas antes de colocar cada barco.

### funciones.py · Prompt 1

- Objetivo: Gestionar la introducción de coordenadas incorrectas.
- Prompt resumido: ¿Cómo puedo utilizar try/except para evitar que el programa falle si el usuario introduce letras en lugar de números?
- Respuesta relevante: Capturar ValueError durante la conversión a enteros.
- Cambios: Adapté la validación al formato de entrada del juego.
- Comprobación: Revisión de distintos ejemplos de coordenadas.
- Decisión propia: Separar la función de validación de la función que solicita las coordenadas.


### main.py · Prompt 1

- Objetivo: Revisar la gestión de los turnos.
- Prompt resumido: ¿Qué cambiarías en la estructura de mi programa principal para gestionar correctamente los turnos y finalizar la partida?
- Respuesta relevante: Simplificar los bucles y utilizar una variable para controlar el turno.
- Cambios: Reorganicé el código del bucle principal.
- Comprobación: Revisión de las condiciones de cambio de turno y victoria.
- Decisión propia: Utilizar los mismos mensajes para ambos jugadores.

### README.md · Prompt 1

- Objetivo: Redactar la documentación del proyecto.
- Prompt resumido: ¿Cómo redactarías un README breve que cumpla los requisitos del enunciado?
- Respuesta relevante: Propuesta de descripción, instalación, ejecución y tabla de símbolos.
- Cambios: Simplifiqué el contenido.
- Comprobación: Comparación con los requisitos de la guía.
- Decisión propia: Mantener únicamente la información necesaria.
