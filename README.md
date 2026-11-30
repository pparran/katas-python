# Katas de Python

Proyecto final del módulo de Python del Bootcamp de **Data & Analytics de thePower Tech School**.

Una **kata** es un ejercicio corto de programación pensado para practicar una técnica concreta, igual que las katas de las artes marciales repiten un movimiento hasta dominarlo. El objetivo de este proyecto es resolver las katas del enunciado oficial ([docs/EnunciadoDataProjectPython.pdf](docs/EnunciadoDataProjectPython.pdf)) y demostrar los fundamentos de Python: tipos de datos, estructuras de datos, condicionales, bucles, funciones (parámetros por defecto, `*args`, `lambda`, recursividad, `map`, `filter`, `reduce`), clases y excepciones propias, módulos de la librería estándar y buenas prácticas.

Todos los ejercicios están en un único archivo, [katas.py](katas.py). Cada uno lleva delante un comentario con su enunciado literal del PDF.

## Requisitos

- Python 3.10 o superior.
- Solo la librería estándar. `pytest` se usa únicamente para los tests.

## Cómo ejecutarlo

```bash
# Demo completa: ejecuta los 40 ejercicios con datos de ejemplo, sin pedir nada
python katas.py

# Menú para probar los ejercicios que piden datos por teclado (8, 11, 31, 38, 39 y 41)
python katas.py --interactivo

# Tests (opcional)
pip install -r requirements.txt
pytest
```

La demo muestra cada ejercicio con un separador `--- Ejercicio N ---`, la entrada usada y el resultado. Los casos de error (lista vacía, división por cero, saldo insuficiente…) también aparecen, con la excepción capturada y su mensaje.

## Pasos seguidos durante el proyecto

### 1. Planteamiento

1. Descargué el enunciado oficial en `docs/` y extraje su texto (con `pdftotext`) para copiar cada enunciado **literalmente** en la cabecera de su ejercicio.
2. Al revisar la numeración vi que el PDF salta del 34 al 36. Decidí **mantener la numeración original** para que cada ejercicio del código coincida con el del PDF (ver [Decisiones](#decisiones-en-los-puntos-ambiguos)).
3. Separé los ejercicios en dos tipos:
   - **Funciones**: reciben datos y devuelven un resultado con `return`, sin `print`. Se pueden probar con tests.
   - **Programas interactivos** (los que usan `input()`): la lógica va en una función pura y testeable, y aparte hay una función `ejercicio_XX_interactivo()` que solo pide los datos, llama a la función pura y muestra el resultado.

### 2. Estructura del archivo `katas.py`

1. Docstring del módulo e imports (`argparse`, `math`, `re`, `string`, `sys`, `unicodedata`, `datetime`, `functools.reduce`).
2. **Excepciones propias**, todas heredando de `Exception`: `ListaVaciaError`, `EdadFueraDeRangoError`, `NombreNoEncontradoError`, `SaldoInsuficienteError` y `SinCuentaCorrienteError`.
3. **Funciones auxiliares** reutilizadas en varios ejercicios (validar listas de números, extraer palabras sin puntuación, quitar tildes). Así no se repite código.
4. Los **ejercicios 1 a 41**, en orden, cada uno con su bloque de cabecera.
5. **Programa principal**: `demo()`, `menu_interactivo()` y `main()`, que con `argparse` elige el modo. Sin argumentos se ejecuta la demo de principio a fin sin pedir nada.

Normas de código aplicadas: PEP 8 (`snake_case` para funciones y variables y `PascalCase` para clases), nombres y comentarios en español, docstring y *type hints* en todas las funciones, y validación de entradas con mensajes de error claros. El estilo se comprueba con `ruff`.

### 3. Cómo se abordó cada bloque

- **Básicos (1, 3, 5, 6, 25, 27, 28, 29, 30, 32)**: diccionarios de frecuencias con `dict.get`, comprensiones de listas, tuplas como valor de retorno (5), recursividad con caso base (6) y `set` para detectar duplicados en una sola pasada (28).
- **`map`, `filter`, `reduce` y `lambda` (2, 4, 7, 9, 12–24, 26, 33)**: se usan siempre que el enunciado los pide. Ejemplos: `map` con dos listas para restar o sumar elemento a elemento (4, 33), `filter` con `isinstance` para quedarse con los enteros (20) y `reduce` para construir un número a partir de sus dígitos (17), multiplicar (22), concatenar (23) y restar en cadena (24).
- **Excepciones (8, 10, 11, 26, 31, 36, 37, 39, 40)**: `try/except/else/finally` en la división (8), una excepción propia para la lista vacía, con una versión que la maneja y devuelve `None` (10), y `raise ... from None` para dar mensajes claros (11). En la demo, todas las excepciones se capturan con `try/except`.
- **POO (34 y 36)**: la clase `Arbol` con sus cinco métodos y la clase `UsuarioBanco`, que valida las cantidades, la cuenta corriente y el saldo con excepciones propias. Cada caso de uso del enunciado está en una función (`caso_uso_arbol`, `caso_uso_banco`).
- **`*args` (37)**: `procesar_texto(texto, opcion, *args)` usa un diccionario `opción -> (función, nº de argumentos)` para llamar a la función correcta y comprobar que se han pasado los argumentos necesarios.
- **Programas interactivos (8, 11, 31, 38, 39, 41)**: función pura más una función `_interactivo`. El 11 repite la pregunta hasta recibir una edad válida y el 38 propone la hora actual con `datetime`.
- **Módulos**: `functools.reduce`, `math.pi` (40), `datetime` (38), `re` (37), `unicodedata` (para quitar tildes) y `argparse` (menú).

### 4. Verificación

- `python katas.py` se ejecuta entero sin errores y sin pedir datos (además, un test lo comprueba bloqueando `input()`).
- `pytest`: 61 tests en verde, al menos uno por cada función no interactiva, incluidos casos límite como la lista vacía, la división por cero, el nombre no encontrado, el saldo insuficiente, los índices no válidos o los datos fuera de rango.
- `python -m py_compile katas.py` y `ruff check` / `ruff format` sin avisos.
- Revisé que están las cabeceras de los 40 ejercicios del PDF (más la nota del 35) y que se usan `map`, `filter`, `reduce` y `lambda` donde el enunciado lo pide.

### Decisiones en los puntos ambiguos

| Punto | Decisión |
|---|---|
| **Ejercicio 35** | No existe en el PDF (salta del 34 al 36). Se respeta la numeración original y se deja una cabecera explicándolo. |
| **`quitar_rama` (34)** | La posición es **base 0**, como los índices de Python. En el caso de uso, al quitar la posición 2 de `[2, 1, 1]` queda `[2, 1]`, que es el resultado esperado. Los índices negativos o inexistentes lanzan `IndexError`. |
| **`transferir_dinero` (36)** | Según el enunciado, el dinero va **desde `otro_usuario` hacia `self`**: `alicia.transferir_dinero(bob, 80)` significa que Bob paga y Alicia cobra. Primero se retira del emisor, así que, si falla, no se mueve dinero. |
| **Caso de uso del banco** | Bob tiene 50 + 20 = **70**, así que no puede transferir 80: se lanza `SaldoInsuficienteError`, se captura y se muestra el motivo. Después Alicia retira 50 y se queda con 50. |
| **Tramos horarios (38)** | Día de 6 a 13 h, tarde de 14 a 20 h y noche de 21 a 5 h. Si no se escribe nada, se usa la hora actual. |
| **Calificaciones (39)** | Los límites son "menor que" (`< 70`, `< 80`, `< 90`), así que las notas con decimales también funcionan (69,5 es "insuficiente"). Fuera de 0–100 se lanza un error. |
| **Cupón (41)** | El cupón es un importe en euros. Solo se aplica si es mayor que 0 y el precio nunca baja de 0. |
| **Frecuencias (1)** | Se cuentan todos los caracteres salvo los espacios, en minúsculas ("H" y "h" son la misma letra). |
| **Letras (13)** | "a" y "A" cuentan como la misma letra. Se ignora lo que no es letra y el resultado sale ordenado alfabéticamente para que sea siempre el mismo. |
| **Impares (19)** | "Filtrar los impares" se interpreta como **quedarse** con ellos, que es lo que hace `filter()`. |
| **Anagramas (30)** | No se distinguen mayúsculas y se ignoran los espacios. Como el enunciado dice "en diferente orden", una palabra no es anagrama de sí misma. |
| **Lambdas con nombre (15, 19, 26, 33)** | El enunciado pide "una función lambda". PEP 8 prefiere `def` para funciones con nombre, así que se desactiva solo ese aviso (`# noqa: E731`) y se explica en el código. |

### Dificultades encontradas

- **La numeración del PDF**: al extraer el texto con `pypdf` se perdían los números de la lista. Con `pdftotext -layout` aparecieron y se pudo confirmar que falta el 35.
- **`map` con listas de distinta longitud** se detiene en la más corta sin avisar. En el ejercicio 4 se valida antes que las longitudes coincidan.
- **`reduce` y el valor inicial**: en la diferencia total (24) no se puede empezar en 0, porque saldría `0 - a - b...`. Se empieza por el primer elemento. En el producto (22) se empieza en 1, que es el elemento neutro.
- **`bool` es un subtipo de `int`** (`isinstance(True, int)` es `True`), así que hubo que excluirlo a mano al filtrar enteros o validar números.
- **Reemplazar palabras completas (37)**: con `str.replace`, cambiar "sol" también modificaría "solar". Se usa una expresión regular con límites de palabra (`\b`).
- **Hacer testeables los programas con `input()`**: separar la lógica de la entrada por teclado permite probar todo con `pytest` y que la demo no se quede esperando.

## Tabla de ejercicios

| Nº | Título corto | Conceptos |
|---|---|---|
| 1 | Frecuencia de letras | `dict`, bucle `for`, `str` |
| 2 | Doble de cada valor | `map`, `lambda` |
| 3 | Palabras que contienen otra | comprensión de listas, `in` |
| 4 | Diferencia entre dos listas | `map` con dos iterables, validación |
| 5 | Media y aprobado/suspenso | parámetro por defecto, tupla |
| 6 | Factorial | recursividad |
| 7 | Tuplas a strings | `map` anidado, `join` |
| 8 | Dividir dos números | `input`, `try/except/else/finally` |
| 9 | Mascotas permitidas | `filter`, `set` |
| 10 | Promedio con excepción propia | excepción propia, `raise` |
| 11 | Validar la edad | `input`, `while`, excepciones |
| 12 | Longitud de cada palabra | `map(len, ...)` |
| 13 | Letras en mayúscula y minúscula | `set`, `sorted`, `map` |
| 14 | Palabras que empiezan por una letra | `filter`, `startswith` |
| 15 | Sumar 3 a cada número | `lambda`, `map` |
| 16 | Palabras más largas que n | `filter` |
| 17 | Dígitos a número | `reduce` |
| 18 | Estudiantes con nota ≥ 90 | lista de diccionarios, `filter` |
| 19 | Filtrar impares | `lambda`, `filter`, `%` |
| 20 | Solo los enteros | `filter`, `isinstance` |
| 21 | Cubo de un número | `lambda`, `**` |
| 22 | Producto total | `reduce` |
| 23 | Concatenar palabras | `reduce` |
| 24 | Diferencia total | `reduce` |
| 25 | Contar caracteres | `len`, parámetro opcional |
| 26 | Resto de una división | `lambda`, `%`, `ZeroDivisionError` |
| 27 | Promedio | `sum`, `len` |
| 28 | Primer duplicado | `set`, bucle con `return` |
| 29 | Enmascarar con `#` | slicing, `str()` |
| 30 | Anagramas | `sorted`, normalización |
| 31 | Buscar nombre o lanzar excepción | `input`, excepción propia |
| 32 | Puesto de un empleado | lista de diccionarios |
| 33 | Sumar dos listas | `lambda`, `map` |
| 34 | Clase `Arbol` | POO: atributos y métodos |
| 35 | *(no existe en el PDF)* | — |
| 36 | Clase `UsuarioBanco` | POO, excepciones propias |
| 37 | Procesar texto | `*args`, `re`, diccionario de funciones |
| 38 | Día, tarde o noche | `if/elif/else`, `datetime` |
| 39 | Calificación en texto | `if/elif/else`, validación de rango |
| 40 | Área de figuras | `math.pi`, desempaquetado de tuplas |
| 41 | Precio final con cupón | `input`, `if/elif/else` |

## Estructura del repositorio

```
katas-python/
├── README.md               # este documento
├── katas.py                # todos los ejercicios (entregable principal)
├── tests/
│   └── test_katas.py       # tests con pytest de las funciones no interactivas
├── docs/
│   └── EnunciadoDataProjectPython.pdf   # enunciado oficial
├── requirements.txt        # pytest (solo para los tests)
├── pyproject.toml          # configuración de ruff y pytest
├── .gitattributes
└── .gitignore
```
