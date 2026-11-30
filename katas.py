"""Katas de Python - Proyecto Lógica (thePower Tech School, Data & Analytics).

Este archivo contiene los 40 ejercicios del enunciado oficial
(docs/EnunciadoDataProjectPython.pdf), numerados igual que en el PDF.
El PDF salta del ejercicio 34 al 36: el número 35 no existe y se respeta
la numeración original.

Uso:
    python katas.py                -> demo no interactiva de todos los ejercicios
    python katas.py --interactivo  -> menú para probar los ejercicios que usan input()

Solo se usa la librería estándar de Python (3.10 o superior).
"""

from __future__ import annotations

import argparse
import math
import re
import string
import sys
import unicodedata
from datetime import datetime
from functools import reduce

# Alias de tipo para "un número" (entero o decimal). Hace las firmas más legibles.
Numero = int | float


# =============================================================================
# Excepciones propias
# =============================================================================
# Se definen al principio porque varios ejercicios las comparten.
# Todas heredan de Exception, como pide el enunciado del curso.


class ListaVaciaError(Exception):
    """Se lanza cuando una operación necesita una lista con al menos un elemento."""


class EdadFueraDeRangoError(Exception):
    """Se lanza cuando la edad introducida no está entre 0 y 120."""


class NombreNoEncontradoError(Exception):
    """Se lanza cuando un nombre buscado no está en la lista."""


class SaldoInsuficienteError(Exception):
    """Se lanza cuando un usuario no tiene saldo suficiente para una operación."""


class SinCuentaCorrienteError(Exception):
    """Se lanza cuando se opera con un usuario que no tiene cuenta corriente."""


# =============================================================================
# Funciones auxiliares (reutilizadas por varios ejercicios)
# =============================================================================


def _es_numero(valor: object) -> bool:
    """Indica si un valor es int o float, excluyendo bool.

    En Python, True y False son subclases de int (True == 1), así que
    isinstance(True, int) devuelve True. Por eso se excluyen explícitamente.

    Args:
        valor: Cualquier objeto.

    Returns:
        True si es un número (int o float) y no es un booleano.
    """
    return isinstance(valor, (int, float)) and not isinstance(valor, bool)


def _validar_lista_numeros(numeros: list[Numero], permitir_vacia: bool = True) -> None:
    """Comprueba que el argumento es una lista de números.

    Args:
        numeros: Lista a validar.
        permitir_vacia: Si es False, una lista vacía lanza ListaVaciaError.

    Raises:
        TypeError: Si no es una lista o algún elemento no es numérico.
        ListaVaciaError: Si la lista está vacía y no se permite.
    """
    if not isinstance(numeros, list):
        raise TypeError(f"Se esperaba una lista y se recibió {type(numeros).__name__}.")
    if not permitir_vacia and not numeros:
        raise ListaVaciaError("La lista está vacía: no se puede calcular nada.")
    for elemento in numeros:
        if not _es_numero(elemento):
            raise TypeError(f"Todos los elementos deben ser números; {elemento!r} no lo es.")


def _extraer_palabras(texto: str) -> list[str]:
    """Divide un texto en palabras y les quita los signos de puntuación de los extremos.

    Ejemplo: "Hola, mundo." -> ["Hola", "mundo"]

    Args:
        texto: Frase o texto a dividir.

    Returns:
        Lista de palabras sin puntuación (se descartan las que quedan vacías).
    """
    if not isinstance(texto, str):
        raise TypeError("Se esperaba un texto (str).")
    # strip() con string.punctuation quita comas, puntos, etc. solo del principio y del final,
    # así "Hola," se queda en "Hola" pero "e-mail" conserva su guion interno.
    palabras = (palabra.strip(string.punctuation + "¿¡«»") for palabra in texto.split())
    return [palabra for palabra in palabras if palabra]


def _quitar_tildes(texto: str) -> str:
    """Devuelve el texto en minúsculas y sin tildes ("Círculo" -> "circulo").

    Args:
        texto: Texto a normalizar.

    Returns:
        Texto normalizado.
    """
    # NFD separa cada letra de su tilde ("í" -> "i" + tilde); luego se descartan las tildes
    # (categoría Unicode "Mn", marcas diacríticas).
    descompuesto = unicodedata.normalize("NFD", texto.strip().lower())
    return "".join(c for c in descompuesto if unicodedata.category(c) != "Mn")


# =============================================================================
# Ejercicio 1
# Enunciado: Escribe una función que reciba una cadena de texto como parámetro y
# devuelva un diccionario con las frecuencias de cada letra en la cadena. Los
# espacios no deben ser considerados.
# =============================================================================


def frecuencia_letras(texto: str) -> dict[str, int]:
    """Cuenta cuántas veces aparece cada carácter de un texto, sin contar espacios.

    Se pasa todo a minúsculas para que "H" y "h" cuenten como la misma letra.

    Args:
        texto: Cadena de texto a analizar.

    Returns:
        Diccionario {carácter: número de apariciones}, en orden de primera aparición.
    """
    if not isinstance(texto, str):
        raise TypeError("Se esperaba un texto (str).")
    frecuencias: dict[str, int] = {}
    for caracter in texto.lower():
        if caracter.isspace():  # ignora espacios, tabuladores y saltos de línea
            continue
        # get(caracter, 0) devuelve 0 la primera vez que aparece el carácter
        frecuencias[caracter] = frecuencias.get(caracter, 0) + 1
    return frecuencias


# =============================================================================
# Ejercicio 2
# Enunciado: Dada una lista de números, obtén una nueva lista con el doble de cada
# valor. Usa la función map()
# =============================================================================


def doblar_valores(numeros: list[Numero]) -> list[Numero]:
    """Devuelve una lista nueva con el doble de cada número.

    Args:
        numeros: Lista de números.

    Returns:
        Lista con cada valor multiplicado por 2.
    """
    _validar_lista_numeros(numeros)
    # map aplica la lambda a cada elemento; list() materializa el resultado.
    return list(map(lambda x: x * 2, numeros))


# =============================================================================
# Ejercicio 3
# Enunciado: Escribe una función que tome una lista de palabras y una palabra
# objetivo como parámetros. La función debe devolver una lista con todas las
# palabras de la lista original que contengan la palabra objetivo.
# =============================================================================


def palabras_que_contienen(palabras: list[str], objetivo: str) -> list[str]:
    """Filtra las palabras que contienen la palabra objetivo (sin distinguir mayúsculas).

    Args:
        palabras: Lista de palabras.
        objetivo: Texto que debe aparecer dentro de cada palabra.

    Returns:
        Lista con las palabras que contienen el objetivo, en su orden original.
    """
    if not isinstance(objetivo, str) or not objetivo:
        raise ValueError("La palabra objetivo debe ser un texto no vacío.")
    objetivo_min = objetivo.lower()
    return [palabra for palabra in palabras if objetivo_min in palabra.lower()]


# =============================================================================
# Ejercicio 4
# Enunciado: Genera una función que calcule la diferencia entre los valores de dos
# listas. Usa la función map()
# =============================================================================


def diferencia_listas(lista1: list[Numero], lista2: list[Numero]) -> list[Numero]:
    """Resta elemento a elemento: [a1 - b1, a2 - b2, ...].

    Args:
        lista1: Lista de minuendos.
        lista2: Lista de sustraendos (misma longitud que lista1).

    Returns:
        Lista con las diferencias.

    Raises:
        ValueError: Si las listas no tienen la misma longitud.
    """
    _validar_lista_numeros(lista1)
    _validar_lista_numeros(lista2)
    # map con dos iterables recorre ambas listas en paralelo, pero se para en la más corta
    # sin avisar. Por eso se comprueba antes que tengan la misma longitud.
    if len(lista1) != len(lista2):
        raise ValueError("Las dos listas deben tener la misma longitud.")
    return list(map(lambda a, b: a - b, lista1, lista2))


# =============================================================================
# Ejercicio 5
# Enunciado: Ecribe una función que tome una lista de números como parámetro y un
# valor opcional nota_aprobado, que por defecto es 5. La función debe calcular la
# media de los números en la lista y determinar si la media es mayor o igual que
# nota aprobado. Si es así, el estado será "aprobado", de lo contrario, será
# "suspenso". La función debe devolver una tupla que contenga la media y el estado.
# =============================================================================


def evaluar_notas(notas: list[Numero], nota_aprobado: Numero = 5) -> tuple[float, str]:
    """Calcula la media de las notas y si está aprobada.

    Args:
        notas: Lista de notas numéricas.
        nota_aprobado: Nota mínima para aprobar (por defecto 5).

    Returns:
        Tupla (media, estado), con estado "aprobado" o "suspenso".

    Raises:
        ListaVaciaError: Si no hay notas.
    """
    _validar_lista_numeros(notas, permitir_vacia=False)
    media = sum(notas) / len(notas)
    estado = "aprobado" if media >= nota_aprobado else "suspenso"
    return media, estado


# =============================================================================
# Ejercicio 6
# Enunciado: Escribe una función que calcule el factorial de un número de manera
# recursiva.
# =============================================================================


def factorial(n: int) -> int:
    """Calcula n! de forma recursiva.

    Idea: n! = n * (n-1)!, y el caso base es 0! = 1. Cada llamada reduce n en 1
    hasta llegar al caso base; entonces las llamadas "se deshacen" multiplicando.

    Args:
        n: Entero mayor o igual que 0.

    Returns:
        El factorial de n.

    Raises:
        ValueError: Si n no es un entero no negativo.
    """
    if not isinstance(n, int) or isinstance(n, bool) or n < 0:
        raise ValueError("El factorial solo existe para enteros mayores o iguales que 0.")
    if n <= 1:  # caso base: 0! = 1! = 1 (sin él la recursión no terminaría nunca)
        return 1
    return n * factorial(n - 1)  # caso recursivo


# =============================================================================
# Ejercicio 7
# Enunciado: Genera una función que convierta una lista de tuplas a una lista de
# strings. Usa la función map()
# =============================================================================


def tuplas_a_strings(tuplas: list[tuple], separador: str = " ") -> list[str]:
    """Convierte cada tupla en un string uniendo sus elementos con un separador.

    Ejemplo: [(1, "a"), ("b", 2.5)] -> ["1 a", "b 2.5"]

    Args:
        tuplas: Lista de tuplas.
        separador: Texto que se pone entre los elementos (por defecto un espacio).

    Returns:
        Lista de strings.
    """
    if not all(isinstance(t, tuple) for t in tuplas):
        raise TypeError("Todos los elementos de la lista deben ser tuplas.")
    # map interior: convierte cada elemento de la tupla a str (join solo acepta strings).
    # map exterior: aplica esa conversión a cada tupla de la lista.
    return list(map(lambda t: separador.join(map(str, t)), tuplas))


# =============================================================================
# Ejercicio 8
# Enunciado: Escribe un programa que pida al usuario dos números e intente
# dividirlos. Si el usuario ingresa un valor no numérico o intenta dividir por
# cero, maneja esas excepciones de manera adecuada. Asegúrate de mostrar un
# mensaje indicando si la división fue exitosa o no.
# =============================================================================


def intentar_division(texto_dividendo: str, texto_divisor: str) -> tuple[bool, str]:
    """Convierte dos textos a número e intenta dividirlos.

    Es la lógica pura del ejercicio (no usa input), para poder probarla.

    Args:
        texto_dividendo: Texto con el dividendo (por ejemplo, lo que escribe el usuario).
        texto_divisor: Texto con el divisor.

    Returns:
        Tupla (exito, mensaje).
    """
    try:
        # float() lanza ValueError si el texto no es un número ("hola", "")
        dividendo = float(texto_dividendo.replace(",", "."))
        divisor = float(texto_divisor.replace(",", "."))
        resultado = dividendo / divisor  # lanza ZeroDivisionError si divisor == 0
    except ValueError:
        return False, "Error: alguno de los valores no es numérico. La división no se ha realizado."
    except ZeroDivisionError:
        return False, "Error: no se puede dividir entre cero. La división no se ha realizado."
    else:
        # else solo se ejecuta si el bloque try NO lanzó ninguna excepción
        return True, f"División realizada con éxito: {dividendo:g} / {divisor:g} = {resultado:g}"


def ejercicio_08_interactivo() -> None:
    """Pide dos números por teclado y muestra el resultado de dividirlos."""
    try:
        dividendo = input("Introduce el dividendo: ")
        divisor = input("Introduce el divisor: ")
        exito, mensaje = intentar_division(dividendo, divisor)
        print(mensaje)
    finally:
        # finally se ejecuta SIEMPRE, haya ido bien o mal (incluso con Ctrl+C)
        print("Fin del intento de división.")


# =============================================================================
# Ejercicio 9
# Enunciado: Escribe una función que tome una lista de nombres de mascotas como
# parámetro y devuelva una nueva lista excluyendo ciertas mascotas prohibidas en
# España. La lista de mascotas a excluir es ["Mapache", "Tigre", "Serpiente Pitón",
# "Cocodrilo", "Oso"].Usa la función filter()
# =============================================================================

MASCOTAS_PROHIBIDAS: tuple[str, ...] = ("Mapache", "Tigre", "Serpiente Pitón", "Cocodrilo", "Oso")


def filtrar_mascotas_permitidas(mascotas: list[str]) -> list[str]:
    """Quita de la lista las mascotas prohibidas en España (sin distinguir mayúsculas).

    Args:
        mascotas: Lista de nombres de mascotas.

    Returns:
        Nueva lista sin las mascotas prohibidas.
    """
    # Se usa un set para que comprobar "está prohibida" sea inmediato (O(1)).
    prohibidas = {m.casefold() for m in MASCOTAS_PROHIBIDAS}
    return list(filter(lambda m: m.strip().casefold() not in prohibidas, mascotas))


# =============================================================================
# Ejercicio 10
# Enunciado: Escribe una función que reciba una lista de números y calcule su
# promedio. Si la lista está vacía, lanza una excepción personalizada y maneja el
# error adecuadamente.
# =============================================================================


def promedio_con_excepcion(numeros: list[Numero]) -> float:
    """Calcula el promedio; si la lista está vacía lanza ListaVaciaError.

    Args:
        numeros: Lista de números.

    Returns:
        El promedio.

    Raises:
        ListaVaciaError: Si la lista está vacía.
    """
    if not numeros:
        raise ListaVaciaError("No se puede calcular el promedio de una lista vacía.")
    _validar_lista_numeros(numeros)
    return sum(numeros) / len(numeros)


def promedio_seguro(numeros: list[Numero]) -> float | None:
    """Versión que maneja el error: devuelve None en lugar de propagar la excepción.

    Args:
        numeros: Lista de números.

    Returns:
        El promedio, o None si la lista está vacía.
    """
    try:
        return promedio_con_excepcion(numeros)
    except ListaVaciaError:
        return None


# =============================================================================
# Ejercicio 11
# Enunciado: Escribe un programa que pida al usuario que introduzca su edad. Si el
# usuario ingresa un valor no numérico o un valor fuera del rango esperado (por
# ejemplo, menor que 0 o mayor que 120), maneja las excepciones adecuadamente.
# =============================================================================

EDAD_MINIMA = 0
EDAD_MAXIMA = 120


def validar_edad(texto: str) -> int:
    """Convierte un texto en una edad válida.

    Args:
        texto: Lo que ha escrito el usuario.

    Returns:
        La edad como entero.

    Raises:
        ValueError: Si el texto no es un número entero.
        EdadFueraDeRangoError: Si la edad no está entre 0 y 120.
    """
    try:
        edad = int(texto.strip())
    except ValueError:
        # "raise ... from None" sustituye el mensaje técnico de Python por uno claro
        raise ValueError(f"'{texto}' no es un número entero válido.") from None
    if not EDAD_MINIMA <= edad <= EDAD_MAXIMA:
        raise EdadFueraDeRangoError(
            f"La edad {edad} está fuera de rango ({EDAD_MINIMA}-{EDAD_MAXIMA})."
        )
    return edad


def ejercicio_11_interactivo() -> None:
    """Pide la edad hasta que el usuario introduzca un valor válido."""
    while True:
        try:
            edad = validar_edad(input("Introduce tu edad: "))
        except (ValueError, EdadFueraDeRangoError) as error:
            print(f"Error: {error} Inténtalo de nuevo.")
        else:
            print(f"Edad registrada: {edad} años.")
            break


# =============================================================================
# Ejercicio 12
# Enunciado: Genera una función que al recibir una frase devuelva una lista con la
# longitud de cada palabra. Usa la función map()
# =============================================================================


def longitudes_palabras(frase: str) -> list[int]:
    """Devuelve la longitud de cada palabra (sin contar los signos de puntuación).

    Args:
        frase: Frase a analizar.

    Returns:
        Lista con la longitud de cada palabra, en orden.
    """
    # len es una función, así que se le puede pasar directamente a map (sin lambda).
    return list(map(len, _extraer_palabras(frase)))


# =============================================================================
# Ejercicio 13
# Enunciado: Genera una función la cual, para un conjunto de caracteres, devuelva
# una lista de tuplas con cada letra en mayúsculas y minúsculas. Las letras no
# pueden estar repetidas .Usa la función map()
# =============================================================================


def letras_mayus_minus(caracteres: str | list[str] | set[str]) -> list[tuple[str, str]]:
    """Devuelve [(MAYÚSCULA, minúscula), ...] para cada letra distinta, en orden alfabético.

    "a" y "A" cuentan como la misma letra. Se ignoran los caracteres que no son
    letras (números, espacios, signos).

    Args:
        caracteres: Texto, lista o set de caracteres.

    Returns:
        Lista de tuplas ordenada alfabéticamente (orden determinista).
    """
    # 1) Set por comprensión: pasa a minúscula y elimina duplicados de golpe.
    # 2) sorted: los sets no tienen orden fijo, así que se ordena para que el
    #    resultado sea siempre el mismo.
    letras_unicas = sorted({c.lower() for c in caracteres if c.isalpha()})
    return list(map(lambda letra: (letra.upper(), letra), letras_unicas))


# =============================================================================
# Ejercicio 14
# Enunciado: Crea una función que retorne las palabras de una lista de palabras
# que comience con una letra en especifico. Usa la función filter()
# =============================================================================


def palabras_que_empiezan_por(palabras: list[str], letra: str) -> list[str]:
    """Devuelve las palabras que empiezan por la letra indicada (sin distinguir mayúsculas).

    Args:
        palabras: Lista de palabras.
        letra: Un único carácter.

    Returns:
        Lista filtrada.
    """
    if not isinstance(letra, str) or len(letra) != 1:
        raise ValueError("Debes indicar exactamente una letra.")
    letra = letra.lower()
    return list(filter(lambda p: p.lower().startswith(letra), palabras))


# =============================================================================
# Ejercicio 15
# Enunciado: Crea una función lambda que sume 3 a cada número de una lista dada.
# =============================================================================

# El enunciado pide expresamente una lambda con nombre. PEP 8 (regla E731) prefiere
# "def" para funciones con nombre; se desactiva el aviso solo en estas líneas.
sumar_tres = lambda numeros: list(map(lambda x: x + 3, numeros))  # noqa: E731


# =============================================================================
# Ejercicio 16
# Enunciado: Escribe una función que tome una cadena de texto y un número entero n
# como parámetros y devuelva una lista de todas las palabras que sean más largas
# que n. Usa la función filter()
# =============================================================================


def palabras_mas_largas_que(texto: str, n: int) -> list[str]:
    """Devuelve las palabras del texto con más de n caracteres.

    Args:
        texto: Texto de entrada.
        n: Longitud mínima (estricta: la palabra debe tener MÁS de n letras).

    Returns:
        Lista de palabras.
    """
    if not isinstance(n, int) or isinstance(n, bool) or n < 0:
        raise ValueError("n debe ser un entero mayor o igual que 0.")
    return list(filter(lambda palabra: len(palabra) > n, _extraer_palabras(texto)))


# =============================================================================
# Ejercicio 17
# Enunciado: Crea una función que tome una lista de dígitos y devuelva el número
# correspondiente. Por ejemplo, [5,7,2] corresponde al número quinientos setenta y
# dos (572). Usa la función reduce()
# =============================================================================


def digitos_a_numero(digitos: list[int]) -> int:
    """Convierte [5, 7, 2] en 572.

    reduce va acumulando: empieza en 0 y, para cada dígito, "desplaza" lo que lleva
    una posición a la izquierda (multiplica por 10) y suma el dígito nuevo:
        0*10 + 5 = 5  ->  5*10 + 7 = 57  ->  57*10 + 2 = 572

    Args:
        digitos: Lista de enteros entre 0 y 9.

    Returns:
        El número formado.
    """
    if not digitos:
        raise ListaVaciaError("La lista de dígitos está vacía.")
    if not all(isinstance(d, int) and not isinstance(d, bool) and 0 <= d <= 9 for d in digitos):
        raise ValueError("Todos los elementos deben ser dígitos enteros entre 0 y 9.")
    return reduce(lambda acumulado, digito: acumulado * 10 + digito, digitos, 0)


# =============================================================================
# Ejercicio 18
# Enunciado: Escribe un programa en Python que cree una lista de diccionarios que
# contenga información de estudiantes (nombre, edad, calificación) y use la función
# filter para extraer a los estudiantes con una calificación mayor o igual a 90.
# Usa la función filter()
# =============================================================================


def crear_estudiantes() -> list[dict[str, str | int]]:
    """Crea la lista de estudiantes de ejemplo.

    Returns:
        Lista de diccionarios con las claves "nombre", "edad" y "calificacion".
    """
    return [
        {"nombre": "Ana", "edad": 21, "calificacion": 95},
        {"nombre": "Luis", "edad": 23, "calificacion": 78},
        {"nombre": "Marta", "edad": 22, "calificacion": 90},
        {"nombre": "Pedro", "edad": 24, "calificacion": 64},
        {"nombre": "Lucía", "edad": 20, "calificacion": 88},
    ]


def estudiantes_destacados(
    estudiantes: list[dict[str, str | int]], nota_minima: Numero = 90
) -> list[dict[str, str | int]]:
    """Devuelve los estudiantes con calificación mayor o igual que nota_minima.

    Args:
        estudiantes: Lista de diccionarios de estudiantes.
        nota_minima: Calificación mínima (por defecto 90).

    Returns:
        Lista filtrada de estudiantes.
    """
    return list(filter(lambda e: e["calificacion"] >= nota_minima, estudiantes))


# =============================================================================
# Ejercicio 19
# Enunciado: Crea una función lambda que filtre los números impares de una lista
# dada.
# =============================================================================

# "Filtrar los impares" se interpreta como quedarse con ellos (igual que hace filter()).
# n % 2 != 0 también funciona con negativos: -3 % 2 == 1 en Python.
filtrar_impares = lambda numeros: list(filter(lambda n: n % 2 != 0, numeros))  # noqa: E731


# =============================================================================
# Ejercicio 20
# Enunciado: Para una lista con elementos tipo integer y string obtén una nueva
# lista sólo con los valores int. Usa la función filter()
# =============================================================================


def solo_enteros(elementos: list[int | str]) -> list[int]:
    """Devuelve solo los elementos de tipo int (los booleanos no cuentan).

    Args:
        elementos: Lista mezclada de int y str.

    Returns:
        Lista solo con los int.
    """
    # Se comprueba el TIPO, no el contenido: "5" es un str y se descarta.
    return list(filter(lambda x: isinstance(x, int) and not isinstance(x, bool), elementos))


# =============================================================================
# Ejercicio 21
# Enunciado: Crea una función que calcule el cubo de un número dado mediante una
# función lambda
# =============================================================================


def calcular_cubo(numero: Numero) -> Numero:
    """Calcula numero ** 3 usando una lambda.

    Args:
        numero: Número a elevar al cubo.

    Returns:
        El cubo del número.
    """
    if not _es_numero(numero):
        raise TypeError("Se esperaba un número.")
    cubo = lambda x: x**3  # noqa: E731 (el enunciado pide una lambda)
    return cubo(numero)


# =============================================================================
# Ejercicio 22
# Enunciado: Dada una lista numérica, obtén el producto total de los valores de
# dicha lista.Usa la función reduce() .
# =============================================================================


def producto_total(numeros: list[Numero]) -> Numero:
    """Multiplica todos los números de la lista.

    El valor inicial de reduce es 1 (el neutro de la multiplicación), así que una
    lista vacía devuelve 1, igual que math.prod([]).

    Args:
        numeros: Lista de números.

    Returns:
        El producto de todos los valores.
    """
    _validar_lista_numeros(numeros)
    return reduce(lambda acumulado, x: acumulado * x, numeros, 1)


# =============================================================================
# Ejercicio 23
# Enunciado: Concatena una lista de palabras.Usa la función reduce() .
# =============================================================================


def concatenar_palabras(palabras: list[str], separador: str = " ") -> str:
    """Une las palabras en un único texto con reduce.

    Args:
        palabras: Lista de palabras.
        separador: Texto entre palabras (por defecto un espacio; "" las pega).

    Returns:
        El texto concatenado ("" si la lista está vacía).
    """
    if not palabras:
        return ""
    # Sin valor inicial, reduce empieza con la primera palabra: así no queda un
    # separador sobrante al principio.
    return reduce(lambda texto, palabra: f"{texto}{separador}{palabra}", palabras)


# =============================================================================
# Ejercicio 24
# Enunciado: Calcula la diferencia total en los valores de una lista. Usa la
# función reduce() .
# =============================================================================


def diferencia_total(numeros: list[Numero]) -> Numero:
    """Calcula a - b - c - ... de izquierda a derecha.

    Ejemplo: [100, 20, 5] -> (100 - 20) - 5 = 75

    Args:
        numeros: Lista de números (al menos uno).

    Returns:
        La diferencia acumulada.
    """
    _validar_lista_numeros(numeros, permitir_vacia=False)
    # Sin valor inicial: el primer elemento es el punto de partida. Si se pusiera 0,
    # el resultado sería 0 - 100 - 20 - 5, que no es lo que se pide.
    return reduce(lambda acumulado, x: acumulado - x, numeros)


# =============================================================================
# Ejercicio 25
# Enunciado: Crea una función que cuente el número de caracteres en una cadena de
# texto dada.
# =============================================================================


def contar_caracteres(texto: str, contar_espacios: bool = True) -> int:
    """Cuenta los caracteres de un texto.

    Args:
        texto: Cadena a medir.
        contar_espacios: Si es False, no cuenta los espacios en blanco.

    Returns:
        Número de caracteres.
    """
    if not isinstance(texto, str):
        raise TypeError("Se esperaba un texto (str).")
    if contar_espacios:
        return len(texto)
    return sum(1 for c in texto if not c.isspace())


# =============================================================================
# Ejercicio 26
# Enunciado: Crea una función lambda que calcule el resto de la división entre dos
# números dados.
# =============================================================================

# Si b es 0, Python lanza ZeroDivisionError (se captura en la demo y en los tests).
resto_division = lambda a, b: a % b  # noqa: E731


# =============================================================================
# Ejercicio 27
# Enunciado: Crea una función que calcule el promedio de una lista de números.
# =============================================================================


def calcular_promedio(numeros: list[Numero]) -> float:
    """Calcula el promedio (media aritmética) de una lista de números.

    Args:
        numeros: Lista de números (al menos uno).

    Returns:
        El promedio.

    Raises:
        ListaVaciaError: Si la lista está vacía.
    """
    _validar_lista_numeros(numeros, permitir_vacia=False)
    return sum(numeros) / len(numeros)


# =============================================================================
# Ejercicio 28
# Enunciado: Crea una función que busque y devuelva el primer elemento duplicado
# en una lista dada.
# =============================================================================


def primer_duplicado(elementos: list) -> object | None:
    """Devuelve el primer elemento que aparece por segunda vez, o None si no hay.

    "Primer duplicado" = el que se repite antes al recorrer la lista.
    En [3, 1, 2, 1, 3] es el 1 (su 2ª aparición, posición 3, llega antes que la del 3).

    Args:
        elementos: Lista (de elementos "hashables": números, textos, tuplas...).

    Returns:
        El primer duplicado o None.
    """
    vistos = set()  # set: comprobar si ya lo hemos visto es inmediato
    for elemento in elementos:
        if elemento in vistos:
            return elemento
        vistos.add(elemento)
    return None


# =============================================================================
# Ejercicio 29
# Enunciado: Crea una función que convierta una variable en una cadena de texto y
# enmascare todos los caracteres con el carácter '#', excepto los últimos cuatro.
# =============================================================================


def enmascarar(valor: object, visibles: int = 4) -> str:
    """Convierte el valor a texto y sustituye por '#' todo salvo los últimos caracteres.

    Ejemplo: 1234567890 -> "######7890"

    Args:
        valor: Cualquier variable (número, texto...).
        visibles: Cuántos caracteres finales se dejan a la vista (por defecto 4).

    Returns:
        Texto enmascarado. Si tiene 4 caracteres o menos, se devuelve tal cual.
    """
    texto = str(valor)
    ocultos = max(len(texto) - visibles, 0)
    # texto[-4:] toma los 4 últimos; si visibles fuera 0, texto[ocultos:] devuelve "".
    return "#" * ocultos + texto[ocultos:]


# =============================================================================
# Ejercicio 30
# Enunciado: Crea una función que determine si dos palabras son anagramas, es decir,
# si están formadas por las mismas letras pero en diferente orden.
# =============================================================================


def son_anagramas(palabra1: str, palabra2: str) -> bool:
    """Indica si dos palabras son anagramas (sin distinguir mayúsculas ni espacios).

    Truco: si se ordenan las letras de dos anagramas, quedan iguales
    ("Roma" -> a,m,o,r y "amor" -> a,m,o,r).
    Como el enunciado exige "diferente orden", una palabra no se considera
    anagrama de sí misma.

    Args:
        palabra1: Primera palabra.
        palabra2: Segunda palabra.

    Returns:
        True si son anagramas.
    """
    limpia1 = palabra1.replace(" ", "").lower()
    limpia2 = palabra2.replace(" ", "").lower()
    if not limpia1 or limpia1 == limpia2:
        return False
    return sorted(limpia1) == sorted(limpia2)


# =============================================================================
# Ejercicio 31
# Enunciado: Crea una función que solicite al usuario ingresar una lista de nombres
# y luego solicite un nombre para buscar en esa lista. Si el nombre está en la
# lista, se imprime un mensaje indicando que fue encontrado, de lo contrario, se
# lanza una excepción.
# =============================================================================


def buscar_nombre(nombres: list[str], nombre: str) -> str:
    """Busca un nombre en la lista (sin distinguir mayúsculas ni espacios sobrantes).

    Args:
        nombres: Lista de nombres.
        nombre: Nombre a buscar.

    Returns:
        Mensaje indicando que se ha encontrado.

    Raises:
        NombreNoEncontradoError: Si el nombre no está en la lista.
    """
    buscado = nombre.strip().casefold()
    for candidato in nombres:
        if candidato.strip().casefold() == buscado:
            return f"El nombre '{candidato.strip()}' ha sido encontrado en la lista."
    raise NombreNoEncontradoError(f"El nombre '{nombre.strip()}' no está en la lista.")


def ejercicio_31_interactivo() -> None:
    """Pide una lista de nombres separados por comas y un nombre a buscar."""
    texto = input("Introduce nombres separados por comas: ")
    nombres = [n.strip() for n in texto.split(",") if n.strip()]
    nombre = input("¿Qué nombre quieres buscar? ")
    try:
        print(buscar_nombre(nombres, nombre))
    except NombreNoEncontradoError as error:
        # La función "lanza" la excepción; aquí, en el programa, se captura para
        # mostrar un mensaje claro en lugar de que el programa se cierre.
        print(f"Excepción capturada: {error}")


# =============================================================================
# Ejercicio 32
# Enunciado: Crea una función que tome un nombre completo y una lista de empleados,
# busque el nombre completo en la lista y devuelve el puesto del empleado si está
# en la lista, de lo contrario, devuelve un mensaje indicando que la persona no
# trabaja aquí.
# =============================================================================


def buscar_puesto(nombre_completo: str, empleados: list[dict[str, str]]) -> str:
    """Devuelve el puesto del empleado o un mensaje si no trabaja aquí.

    Args:
        nombre_completo: Nombre y apellidos a buscar (sin distinguir mayúsculas).
        empleados: Lista de diccionarios {"nombre": ..., "puesto": ...}.

    Returns:
        El puesto, o "<nombre> no trabaja aquí."
    """
    buscado = " ".join(nombre_completo.split()).casefold()  # normaliza espacios dobles
    for empleado in empleados:
        if " ".join(empleado["nombre"].split()).casefold() == buscado:
            return empleado["puesto"]
    return f"{nombre_completo.strip()} no trabaja aquí."


# =============================================================================
# Ejercicio 33
# Enunciado: Crea una función lambda que sume elementos correspondientes de dos
# listas dadas.
# =============================================================================

# map con dos listas las recorre en paralelo: suma el 1º con el 1º, el 2º con el 2º...
# Nota: map se detiene en la lista más corta (los elementos sobrantes se ignoran).
sumar_listas = lambda lista1, lista2: list(map(lambda a, b: a + b, lista1, lista2))  # noqa: E731


# =============================================================================
# Ejercicio 34
# Enunciado: Crea la clase Arbol , define un árbol genérico con un tronco y ramas
# como atributos. Los métodos disponibles son: crecer_tronco , nueva_rama ,
# crecer_ramas , quitar_rama e info_arbol . El objetivo es implementar estos
# métodos para manipular la estructura del árbol.
# Código a seguir:
# 1. Inicializar un árbol con un tronco de longitud 1 y una lista vacía de ramas.
# 2. Implementar el método crecer_tronco para aumentar la longitud del tronco en
#    una unidad.
# 3. Implementar el método nueva_rama para agregar una nueva rama de longitud 1 a
#    la lista de ramas.
# 4. Implementar el método crecer_ramas para aumentar en una unidad la longitud de
#    todas las ramas existentes.
# 5. Implementar el método quitar_rama para eliminar una rama en una posición
#    específica.
# 6. Implementar el método info_arbol para devolver información sobre la longitud
#    del tronco, el número de ramas y las longitudes de las mismas.
# Caso de uso:
# 1. Crear un árbol.
# 2. Hacer crecer el tronco del árbol una unidad.
# 3. Añadir una nueva rama al árbol.
# 4. Hacer crecer todas las ramas del árbol una unidad.
# 5. Añadir dos nuevas ramas al árbol.
# 6. Retirar la rama situada en la posición 2.
# 7. Obtener información sobre el árbol.
# =============================================================================


class Arbol:
    """Árbol genérico con un tronco y una lista de ramas.

    Atributos:
        tronco: Longitud del tronco.
        ramas: Lista con la longitud de cada rama.
    """

    def __init__(self) -> None:
        """Crea un árbol con tronco de longitud 1 y sin ramas."""
        self.tronco: int = 1
        self.ramas: list[int] = []

    def crecer_tronco(self) -> None:
        """Aumenta en 1 la longitud del tronco."""
        self.tronco += 1

    def nueva_rama(self) -> None:
        """Añade una rama nueva de longitud 1."""
        self.ramas.append(1)

    def crecer_ramas(self) -> None:
        """Aumenta en 1 la longitud de todas las ramas existentes."""
        # Se crea una lista nueva con cada longitud + 1 (no se modifica mientras se recorre).
        self.ramas = [longitud + 1 for longitud in self.ramas]

    def quitar_rama(self, posicion: int) -> None:
        """Elimina la rama de la posición indicada.

        La posición es BASE 0, como los índices de Python: la primera rama es la 0.

        Args:
            posicion: Índice (base 0) de la rama a quitar.

        Raises:
            IndexError: Si no existe una rama en esa posición.
        """
        # Se rechazan negativos a propósito: en Python ramas[-1] es la última,
        # pero en el contexto del árbol "posición -1" no tiene sentido.
        if not isinstance(posicion, int) or not 0 <= posicion < len(self.ramas):
            if not self.ramas:
                raise IndexError("El árbol no tiene ramas que quitar.")
            raise IndexError(
                f"No hay ninguna rama en la posición {posicion} "
                f"(posiciones válidas: 0 a {len(self.ramas) - 1}, base 0)."
            )
        self.ramas.pop(posicion)

    def info_arbol(self) -> dict[str, int | list[int]]:
        """Devuelve la información del árbol.

        Returns:
            Diccionario con "longitud_tronco", "numero_ramas" y "longitudes_ramas".
        """
        return {
            "longitud_tronco": self.tronco,
            "numero_ramas": len(self.ramas),
            "longitudes_ramas": list(self.ramas),  # copia, para no exponer la lista interna
        }


def caso_uso_arbol() -> dict[str, int | list[int]]:
    """Ejecuta el caso de uso del enunciado y devuelve la info final.

    Returns:
        La info del árbol: tronco 2 y ramas [2, 1].
    """
    arbol = Arbol()  # 1. tronco 1, ramas []
    arbol.crecer_tronco()  # 2. tronco 2
    arbol.nueva_rama()  # 3. ramas [1]
    arbol.crecer_ramas()  # 4. ramas [2]
    arbol.nueva_rama()  # 5. ramas [2, 1]
    arbol.nueva_rama()  #    ramas [2, 1, 1]
    arbol.quitar_rama(2)  # 6. posición 2 en base 0 = la tercera rama -> ramas [2, 1]
    return arbol.info_arbol()  # 7.


# =============================================================================
# Ejercicio 35
# Enunciado: este ejercicio NO EXISTE en el PDF oficial. El enunciado salta
# directamente del ejercicio 34 al 36. Se respeta la numeración original para que
# cada ejercicio coincida con su número en el PDF.
# =============================================================================


# =============================================================================
# Ejercicio 36
# Enunciado: Crea la clase UsuarioBanco ,representa a un usuario de un banco con su
# nombre, saldo y si tiene o no cuenta corriente. Proporciona métodos para realizar
# operaciones como retirar dinero, transferir dinero desde otro usuario y agregar
# dinero al saldo.
# Código a seguir:
# 1. Inicializar un usuario con su nombre, saldo y si tiene o no cuenta corriente
#    mediante True y False .
# 2. Implementar el método retirar_dinero para retirar dinero del saldo del
#    usuario. Lanzará un error en caso de no poder hacerse.
# 3. Implementar el método transferir_dinero para realizar una transferencia desde
#    otro usuario al usuario actual. Lanzará un error en caso de no poder hacerse.
# 4. Implementar el método agregar_dinero para agregar dinero al saldo del usuario.
# Caso de uso:
# 1. Crear dos usuarios: "Alicia" con saldo inicial de 100 y "Bob" con saldo
#    inicial de 50, ambos con cuenta corriente.
# 2. Agregar 20 unidades de saldo de "Bob".
# 3. Hacer una transferencia de 80 unidades desde "Bob" a "Alicia".
# 4. Retirar 50 unidades de saldo a "Alicia".
# =============================================================================


class UsuarioBanco:
    """Usuario de un banco con nombre, saldo y cuenta corriente (sí/no)."""

    def __init__(self, nombre: str, saldo: Numero, cuenta_corriente: bool) -> None:
        """Crea el usuario.

        Args:
            nombre: Nombre del titular.
            saldo: Saldo inicial (no puede ser negativo).
            cuenta_corriente: True si tiene cuenta corriente.

        Raises:
            ValueError: Si el nombre está vacío o el saldo es negativo o no numérico.
        """
        if not isinstance(nombre, str) or not nombre.strip():
            raise ValueError("El nombre no puede estar vacío.")
        if not _es_numero(saldo) or saldo < 0:
            raise ValueError("El saldo inicial debe ser un número mayor o igual que 0.")
        self.nombre = nombre.strip()
        self.saldo = saldo
        self.cuenta_corriente = bool(cuenta_corriente)

    def __repr__(self) -> str:
        """Representación legible del usuario."""
        return (
            f"UsuarioBanco({self.nombre!r}, saldo={self.saldo}, "
            f"cuenta_corriente={self.cuenta_corriente})"
        )

    # Métodos auxiliares "privados" (el guion bajo indica uso interno de la clase)
    @staticmethod
    def _validar_cantidad(cantidad: Numero) -> None:
        """Comprueba que la cantidad es un número mayor que 0."""
        if not _es_numero(cantidad) or cantidad <= 0:
            raise ValueError(
                f"La cantidad debe ser un número mayor que 0 (recibido: {cantidad!r})."
            )

    def _validar_cuenta(self) -> None:
        """Comprueba que el usuario tiene cuenta corriente."""
        if not self.cuenta_corriente:
            raise SinCuentaCorrienteError(f"{self.nombre} no tiene cuenta corriente.")

    def agregar_dinero(self, cantidad: Numero) -> None:
        """Suma la cantidad al saldo.

        Raises:
            ValueError: Si la cantidad no es mayor que 0.
            SinCuentaCorrienteError: Si el usuario no tiene cuenta corriente.
        """
        self._validar_cantidad(cantidad)
        self._validar_cuenta()
        self.saldo += cantidad

    def retirar_dinero(self, cantidad: Numero) -> None:
        """Resta la cantidad del saldo.

        Raises:
            ValueError: Si la cantidad no es mayor que 0.
            SinCuentaCorrienteError: Si el usuario no tiene cuenta corriente.
            SaldoInsuficienteError: Si el saldo no llega.
        """
        self._validar_cantidad(cantidad)
        self._validar_cuenta()
        if cantidad > self.saldo:
            raise SaldoInsuficienteError(
                f"{self.nombre} no tiene saldo suficiente: "
                f"tiene {self.saldo} y se piden {cantidad}."
            )
        self.saldo -= cantidad

    def transferir_dinero(self, otro_usuario: UsuarioBanco, cantidad: Numero) -> None:
        """Transfiere dinero DESDE otro_usuario HACIA este usuario (self).

        Así lo dice el enunciado: "transferencia desde otro usuario al usuario actual".
        Uso: alicia.transferir_dinero(bob, 80) -> Bob paga 80 y Alicia los recibe.

        Args:
            otro_usuario: Usuario que envía el dinero.
            cantidad: Importe a transferir.

        Raises:
            ValueError: Si la cantidad no es válida o se transfiere a uno mismo.
            TypeError: Si otro_usuario no es un UsuarioBanco.
            SinCuentaCorrienteError: Si alguno no tiene cuenta corriente.
            SaldoInsuficienteError: Si el otro usuario no tiene saldo suficiente.
        """
        if not isinstance(otro_usuario, UsuarioBanco):
            raise TypeError("La transferencia debe hacerse desde otro UsuarioBanco.")
        if otro_usuario is self:
            raise ValueError("No se puede transferir dinero a uno mismo.")
        self._validar_cuenta()  # el que recibe también necesita cuenta
        # Primero se retira del otro: si falla (saldo insuficiente, sin cuenta...)
        # se lanza la excepción ANTES de sumar nada aquí, así nunca se "crea" dinero.
        otro_usuario.retirar_dinero(cantidad)
        self.saldo += cantidad


def caso_uso_banco() -> list[str]:
    """Ejecuta el caso de uso del enunciado y devuelve el registro de lo ocurrido.

    Returns:
        Lista de líneas describiendo cada paso y los saldos.
    """
    registro: list[str] = []

    def saldos() -> str:
        return f"saldos -> Alicia: {alicia.saldo} | Bob: {bob.saldo}"

    # 1. Crear los usuarios
    alicia = UsuarioBanco("Alicia", 100, True)
    bob = UsuarioBanco("Bob", 50, True)
    registro.append(f"1. Usuarios creados; {saldos()}")

    # 2. Bob recibe 20 -> pasa a 70
    bob.agregar_dinero(20)
    registro.append(f"2. Agregar 20 a Bob; {saldos()}")

    # 3. Transferir 80 desde Bob a Alicia.
    #    Bob solo tiene 70, así que la operación DEBE fallar con SaldoInsuficienteError.
    #    Se captura la excepción para que el programa siga y se informa del motivo.
    #    Como el dinero se retira del emisor antes de abonarlo, los saldos no cambian.
    try:
        alicia.transferir_dinero(bob, 80)
        registro.append(f"3. Transferencia de 80 de Bob a Alicia; {saldos()}")
    except SaldoInsuficienteError as error:
        registro.append(
            f"3. Transferencia de 80 de Bob a Alicia FALLIDA -> {error} "
            f"Los saldos no cambian; {saldos()}"
        )

    # 4. Alicia retira 50 -> pasa de 100 a 50
    alicia.retirar_dinero(50)
    registro.append(f"4. Retirar 50 de Alicia; {saldos()}")
    return registro


# =============================================================================
# Ejercicio 37
# Enunciado: Crea una función llamada procesar_texto que procesa un texto según la
# opción especificada: contar_palabras , reemplazar_palabras , eliminar_palabra .
# Estas opciones son otras funciones que tenemos que definir primero y llamar
# dentro de la función procesar_texto .
# Código a seguir:
# 1. Crear una función contar_palabras para contar el número de veces que aparece
#    cada palabra en el texto. Tiene que devolver un diccionario.
# 2. Crear una función reemplazar_palabras para remplazar una palabra_original del
#    texto por una palabra_nueva . Tiene que devolver el texto con el remplazo de
#    palabras.
# 3. Crear una función eliminar_palabra para eliminar una palabra del texto. Tiene
#    que devolver el texto con la palabra eliminada.
# 4. Crear la función procesar_texto que tome un texto, una opción(entre "contar",
#    "reemplazar", "eliminar") y un número de argumentos variable según la opción
#    indicada.
# Caso de uso:
# Comprueba el funcionamiento completo de la función procesar_texto
# =============================================================================


def _patron_palabra(palabra: str) -> re.Pattern[str]:
    """Crea una expresión regular que encuentra la palabra completa, sin distinguir mayúsculas.

    \\b es un "límite de palabra": evita que al buscar "sol" se cambie "solo" o "girasol".
    re.escape protege los caracteres especiales que pudiera tener la palabra.
    """
    if not isinstance(palabra, str) or not palabra.strip():
        raise ValueError("La palabra no puede estar vacía.")
    return re.compile(rf"\b{re.escape(palabra.strip())}\b", re.IGNORECASE)


def contar_palabras(texto: str) -> dict[str, int]:
    """Cuenta cuántas veces aparece cada palabra (en minúsculas y sin puntuación).

    Args:
        texto: Texto a analizar.

    Returns:
        Diccionario {palabra: apariciones}.
    """
    conteo: dict[str, int] = {}
    for palabra in _extraer_palabras(texto):
        palabra = palabra.lower()
        conteo[palabra] = conteo.get(palabra, 0) + 1
    return conteo


def reemplazar_palabras(texto: str, palabra_original: str, palabra_nueva: str) -> str:
    """Reemplaza una palabra completa por otra (sin distinguir mayúsculas).

    Args:
        texto: Texto original.
        palabra_original: Palabra a sustituir.
        palabra_nueva: Palabra que se pone en su lugar.

    Returns:
        El texto con el reemplazo hecho.
    """
    # Se pasa una función como reemplazo para que palabra_nueva se inserte literalmente
    # (si contuviera "\1" u otros símbolos especiales de re no se interpretarían).
    return _patron_palabra(palabra_original).sub(lambda _: palabra_nueva, texto)


def eliminar_palabra(texto: str, palabra: str) -> str:
    """Elimina todas las apariciones de una palabra completa y arregla los espacios.

    Args:
        texto: Texto original.
        palabra: Palabra a eliminar.

    Returns:
        El texto sin la palabra.
    """
    sin_palabra = _patron_palabra(palabra).sub("", texto)
    # Al quitar la palabra quedan espacios dobles ("el  gato"): se compactan.
    sin_palabra = re.sub(r"\s{2,}", " ", sin_palabra)
    # Y también el espacio que pueda quedar delante de un signo ("gato ,").
    return re.sub(r"\s+([,.;:!?])", r"\1", sin_palabra).strip()


# Tabla de opciones: nombre de la opción -> (función, número de argumentos extra que necesita)
_OPCIONES_TEXTO = {
    "contar": (contar_palabras, 0),
    "reemplazar": (reemplazar_palabras, 2),
    "eliminar": (eliminar_palabra, 1),
}


def procesar_texto(texto: str, opcion: str, *args: str) -> dict[str, int] | str:
    """Procesa el texto según la opción elegida.

    *args recoge "lo que sobre" en una tupla, porque cada opción necesita un
    número distinto de argumentos:
        procesar_texto(t, "contar")
        procesar_texto(t, "reemplazar", "original", "nueva")
        procesar_texto(t, "eliminar", "palabra")

    Args:
        texto: Texto a procesar.
        opcion: "contar", "reemplazar" o "eliminar".
        *args: Argumentos adicionales según la opción.

    Returns:
        Un diccionario (contar) o el texto modificado (reemplazar / eliminar).

    Raises:
        ValueError: Si la opción no existe o el número de argumentos no es el correcto.
    """
    if opcion not in _OPCIONES_TEXTO:
        raise ValueError(f"Opción '{opcion}' no válida. Usa: {', '.join(_OPCIONES_TEXTO)}.")
    funcion, num_args = _OPCIONES_TEXTO[opcion]
    if len(args) != num_args:
        raise ValueError(
            f"La opción '{opcion}' necesita {num_args} argumento(s) extra "
            f"y se han dado {len(args)}."
        )
    # El * "desempaqueta" la tupla: funcion(texto, *("a", "b")) == funcion(texto, "a", "b")
    return funcion(texto, *args)


# =============================================================================
# Ejercicio 38
# Enunciado: Genera un programa que nos diga si es de noche, de día o tarde según
# la hora proporcionada por el usuario.
# =============================================================================

# Tramos elegidos (hora en formato 24 h, sin minutos):
#   día   -> de 6 a 13 (incluidas)
#   tarde -> de 14 a 20 (incluidas)
#   noche -> de 21 a 23 y de 0 a 5


def clasificar_hora(hora: int) -> str:
    """Devuelve "día", "tarde" o "noche" según la hora.

    Args:
        hora: Hora entera entre 0 y 23.

    Returns:
        "día", "tarde" o "noche".

    Raises:
        ValueError: Si la hora no es un entero entre 0 y 23.
    """
    if not isinstance(hora, int) or isinstance(hora, bool) or not 0 <= hora <= 23:
        raise ValueError("La hora debe ser un número entero entre 0 y 23.")
    if 6 <= hora <= 13:
        return "día"
    elif 14 <= hora <= 20:
        return "tarde"
    else:  # 21-23 y 0-5
        return "noche"


def ejercicio_38_interactivo() -> None:
    """Pide una hora (por defecto la actual) y dice si es de día, tarde o noche."""
    hora_actual = datetime.now().hour
    texto = input(f"Introduce la hora (0-23) [Intro = hora actual, {hora_actual}]: ").strip()
    try:
        hora = hora_actual if texto == "" else int(texto)
        momento = clasificar_hora(hora)
    except ValueError:
        print("Error: la hora debe ser un número entero entre 0 y 23.")
    else:
        articulo = "de" if momento != "tarde" else "por la"
        print(f"A las {hora} h es {articulo} {momento}.")


# =============================================================================
# Ejercicio 39
# Enunciado: Escribe un programa que determine qué calificación en texto tiene un
# alumno en base a su calificación numérica. Las reglas de calificación son:
# - 0 - 69 insuficiente
# - 70 - 79 bien
# - 80 - 89 muy bien
# - 90 - 100 excelente
# =============================================================================


def calificacion_texto(nota: Numero) -> str:
    """Convierte una nota de 0 a 100 en su calificación en texto.

    Se usan límites "menor que" para que también funcionen las notas con decimales
    (por ejemplo, 69.5 sigue siendo "insuficiente").

    Args:
        nota: Nota entre 0 y 100.

    Returns:
        "insuficiente", "bien", "muy bien" o "excelente".

    Raises:
        ValueError: Si la nota no es un número entre 0 y 100.
    """
    if not _es_numero(nota) or not 0 <= nota <= 100:
        raise ValueError("La nota debe ser un número entre 0 y 100.")
    if nota < 70:
        return "insuficiente"
    elif nota < 80:
        return "bien"
    elif nota < 90:
        return "muy bien"
    else:
        return "excelente"


def ejercicio_39_interactivo() -> None:
    """Pide una nota y muestra la calificación en texto."""
    texto = input("Introduce la nota numérica (0-100): ")
    try:
        nota = float(texto.replace(",", "."))
        print(f"Calificación: {calificacion_texto(nota)}")
    except ValueError as error:
        print(f"Error: {error}")


# =============================================================================
# Ejercicio 40
# Enunciado: Escribe una función que tome dos parámetros: figura (una cadena que
# puede ser "rectangulo" , "circulo" o "triangulo" ) y datos (una tupla con los
# datos necesarios para calcular el área de la figura).
# =============================================================================

# Cuántos datos necesita cada figura: rectángulo (base, altura), círculo (radio,),
# triángulo (base, altura).
_DATOS_POR_FIGURA = {"rectangulo": 2, "circulo": 1, "triangulo": 2}


def calcular_area(figura: str, datos: tuple[Numero, ...]) -> float:
    """Calcula el área de un rectángulo, círculo o triángulo.

    Args:
        figura: "rectangulo", "circulo" o "triangulo" (admite tildes y mayúsculas).
        datos: (base, altura) para rectángulo y triángulo; (radio,) para el círculo.

    Returns:
        El área.

    Raises:
        ValueError: Si la figura no existe o los datos no son correctos.
    """
    figura_norm = _quitar_tildes(figura)
    if figura_norm not in _DATOS_POR_FIGURA:
        raise ValueError(f"Figura '{figura}' no soportada. Usa: rectangulo, circulo o triangulo.")
    if not isinstance(datos, tuple) or len(datos) != _DATOS_POR_FIGURA[figura_norm]:
        raise ValueError(
            f"Para '{figura_norm}' hacen falta "
            f"{_DATOS_POR_FIGURA[figura_norm]} dato(s) en una tupla."
        )
    if not all(_es_numero(d) and d > 0 for d in datos):
        raise ValueError("Todas las medidas deben ser números mayores que 0.")

    if figura_norm == "rectangulo":
        base, altura = datos  # desempaquetado de la tupla
        return float(base * altura)
    elif figura_norm == "circulo":
        (radio,) = datos  # la coma indica tupla de un solo elemento
        return math.pi * radio**2
    else:  # triangulo
        base, altura = datos
        return base * altura / 2


# =============================================================================
# Ejercicio 41
# Enunciado: En este ejercicio, se te pedirá que escribas un programa en Python
# que utilice condicionales para determinar el monto final de una compra en una
# tienda en línea, después de aplicar un descuento. El programa debe hacer lo
# siguiente:
# 1. Solicita al usuario que ingrese el precio original de un artículo.
# 2. Pregunta al usuario si tiene un cupón de descuento (respuesta sí o no).
# 3. Si el usuario responde que sí, solicita que ingrese el valor del cupón de
#    descuento.
# 4. Aplica el descuento al precio original del artículo, siempre y cuando el valor
#    del cupón sea válido (es decir, mayor a cero). Por ejemplo, descuento de 15€.
# 5. Muestra el precio final de la compra, teniendo en cuenta el descuento aplicado
#    o sin él.
# 6. Recuerda utilizar estructuras de control de flujo como if, elif y else para
#    llevar a cabo estas acciones en tu programa de Python.
# =============================================================================


def calcular_precio_final(precio: Numero, cupon: Numero | None = None) -> float:
    """Aplica un cupón de descuento (en euros) al precio.

    Args:
        precio: Precio original (mayor o igual que 0).
        cupon: Valor del cupón en euros, o None si no hay cupón.

    Returns:
        Precio final. Nunca es negativo: si el cupón supera el precio, sale gratis (0).

    Raises:
        ValueError: Si el precio no es un número mayor o igual que 0.
    """
    if not _es_numero(precio) or precio < 0:
        raise ValueError("El precio debe ser un número mayor o igual que 0.")
    if cupon is None or not _es_numero(cupon) or cupon <= 0:
        return float(precio)  # sin cupón o cupón no válido: no hay descuento
    elif cupon >= precio:
        return 0.0  # el descuento no puede dejar el precio en negativo
    else:
        return float(precio - cupon)


def _leer_si_no(pregunta: str) -> bool:
    """Pregunta hasta obtener sí o no. Acepta "sí", "si", "s", "no" y "n"."""
    while True:
        respuesta = _quitar_tildes(input(pregunta))
        if respuesta in ("si", "s"):
            return True
        elif respuesta in ("no", "n"):
            return False
        else:
            print("Responde 'sí' o 'no'.")


def ejercicio_41_interactivo() -> None:
    """Programa de la compra online con cupón opcional."""
    try:
        precio = float(input("Precio original del artículo (€): ").replace(",", "."))
        if precio < 0:
            raise ValueError("el precio no puede ser negativo")
    except ValueError:
        print("Error: el precio debe ser un número mayor o igual que 0.")
        return

    cupon = None
    if _leer_si_no("¿Tienes un cupón de descuento? (sí/no): "):
        try:
            cupon = float(input("Valor del cupón (€): ").replace(",", "."))
        except ValueError:
            print("Cupón no numérico: no se aplica descuento.")

    final = calcular_precio_final(precio, cupon)
    if cupon is not None and cupon > 0:
        print(f"Descuento aplicado. Precio final: {final:.2f} €")
    elif cupon is not None:
        print(f"Cupón no válido (debe ser mayor que 0). Precio final: {final:.2f} €")
    else:
        print(f"Sin cupón. Precio final: {final:.2f} €")


# =============================================================================
# Programa principal: demo no interactiva y menú interactivo
# =============================================================================


def _titulo(numero: int) -> None:
    """Imprime el separador de cada ejercicio en la demo."""
    print(f"\n--- Ejercicio {numero} ---")


def demo() -> None:
    """Ejecuta todos los ejercicios con datos de ejemplo, sin pedir nada al usuario."""
    _titulo(1)
    texto = "Hola Mundo"
    print(f"Entrada: {texto!r} -> {frecuencia_letras(texto)}")

    _titulo(2)
    numeros = [1, 2, 3, 4.5]
    print(f"Entrada: {numeros} -> {doblar_valores(numeros)}")

    _titulo(3)
    palabras = ["casa", "casamiento", "perro", "Caseta", "escaso"]
    print(f"Entrada: {palabras}, objetivo 'cas' -> {palabras_que_contienen(palabras, 'cas')}")

    _titulo(4)
    print(f"Entrada: [10, 20, 30] y [1, 2, 3] -> {diferencia_listas([10, 20, 30], [1, 2, 3])}")
    try:
        diferencia_listas([1, 2], [1])
    except ValueError as error:
        print(f"Entrada: [1, 2] y [1] -> Error capturado: {error}")

    _titulo(5)
    notas = [4, 6, 7.5]
    media, estado = evaluar_notas(notas)
    print(f"Entrada: {notas} -> media {media:.2f}, {estado}")
    media, estado = evaluar_notas(notas, nota_aprobado=7)
    print(f"Entrada: {notas}, nota_aprobado=7 -> media {media:.2f}, {estado}")

    _titulo(6)
    for n in (0, 5, 10):
        print(f"Entrada: {n} -> {n}! = {factorial(n)}")

    _titulo(7)
    tuplas = [(1, "a"), ("Python", 3.10), (True, None)]
    print(f"Entrada: {tuplas} -> {tuplas_a_strings(tuplas)}")

    _titulo(8)
    for a, b in (("10", "4"), ("10", "0"), ("diez", "2")):
        _, mensaje = intentar_division(a, b)
        print(f"Entrada: {a!r} / {b!r} -> {mensaje}")

    _titulo(9)
    mascotas = ["Perro", "Tigre", "Gato", "Serpiente Pitón", "Loro", "oso"]
    print(f"Entrada: {mascotas} -> {filtrar_mascotas_permitidas(mascotas)}")

    _titulo(10)
    print(f"Entrada: [2, 4, 9] -> {promedio_con_excepcion([2, 4, 9])}")
    try:
        promedio_con_excepcion([])
    except ListaVaciaError as error:
        print(f"Entrada: [] -> ListaVaciaError capturada: {error}")
    print(f"Entrada: [] con promedio_seguro -> {promedio_seguro([])}")

    _titulo(11)
    for valor in ("35", "abc", "150", "-3"):
        try:
            print(f"Entrada: {valor!r} -> edad válida: {validar_edad(valor)}")
        except (ValueError, EdadFueraDeRangoError) as error:
            print(f"Entrada: {valor!r} -> {type(error).__name__}: {error}")

    _titulo(12)
    frase = "Me encanta programar en Python."
    print(f"Entrada: {frase!r} -> {longitudes_palabras(frase)}")

    _titulo(13)
    caracteres = "Banana!"
    print(f"Entrada: {caracteres!r} -> {letras_mayus_minus(caracteres)}")

    _titulo(14)
    palabras = ["manzana", "Melón", "pera", "mango", "uva"]
    print(f"Entrada: {palabras}, letra 'm' -> {palabras_que_empiezan_por(palabras, 'm')}")

    _titulo(15)
    print(f"Entrada: [1, 2, 3] -> {sumar_tres([1, 2, 3])}")

    _titulo(16)
    texto = "El análisis de datos con Python es fascinante"
    print(f"Entrada: {texto!r}, n=5 -> {palabras_mas_largas_que(texto, 5)}")

    _titulo(17)
    print(f"Entrada: [5, 7, 2] -> {digitos_a_numero([5, 7, 2])}")

    _titulo(18)
    estudiantes = crear_estudiantes()
    print(f"Entrada: {[e['nombre'] + ' (' + str(e['calificacion']) + ')' for e in estudiantes]}")
    print(f"Calificación >= 90 -> {estudiantes_destacados(estudiantes)}")

    _titulo(19)
    print(f"Entrada: [1, 2, 3, 4, 5, -7] -> {filtrar_impares([1, 2, 3, 4, 5, -7])}")

    _titulo(20)
    mezcla = [1, "dos", 3, "4", 5, "seis"]
    print(f"Entrada: {mezcla} -> {solo_enteros(mezcla)}")

    _titulo(21)
    print(f"Entrada: 3 -> {calcular_cubo(3)}; entrada: -2 -> {calcular_cubo(-2)}")

    _titulo(22)
    print(f"Entrada: [2, 3, 4] -> {producto_total([2, 3, 4])}")

    _titulo(23)
    palabras = ["Python", "es", "genial"]
    print(f"Entrada: {palabras} -> {concatenar_palabras(palabras)!r}")

    _titulo(24)
    print(f"Entrada: [100, 20, 5] -> {diferencia_total([100, 20, 5])}")

    _titulo(25)
    texto = "Hola mundo"
    print(
        f"Entrada: {texto!r} -> {contar_caracteres(texto)} caracteres "
        f"({contar_caracteres(texto, contar_espacios=False)} sin espacios)"
    )

    _titulo(26)
    print(f"Entrada: 17 y 5 -> {resto_division(17, 5)}")
    try:
        resto_division(5, 0)
    except ZeroDivisionError:
        print("Entrada: 5 y 0 -> ZeroDivisionError capturada: no se puede dividir entre cero")

    _titulo(27)
    print(f"Entrada: [3, 5, 10] -> {calcular_promedio([3, 5, 10])}")

    _titulo(28)
    print(f"Entrada: [3, 1, 2, 1, 3] -> {primer_duplicado([3, 1, 2, 1, 3])}")
    print(f"Entrada: [1, 2, 3] -> {primer_duplicado([1, 2, 3])}")

    _titulo(29)
    print(f"Entrada: 1234567890 -> {enmascarar(1234567890)}")
    print(f"Entrada: 'ES12 3456' -> {enmascarar('ES12 3456')}")

    _titulo(30)
    for a, b in (("Roma", "amor"), ("Listen", "Silent"), ("hola", "adiós")):
        print(f"Entrada: {a!r} y {b!r} -> {son_anagramas(a, b)}")

    _titulo(31)
    nombres = ["Ana", "Luis", "Marta"]
    for buscado in ("luis", "Pedro"):
        try:
            print(f"Entrada: {nombres}, buscar {buscado!r} -> {buscar_nombre(nombres, buscado)}")
        except NombreNoEncontradoError as error:
            print(
                f"Entrada: {nombres}, buscar {buscado!r} -> "
                f"NombreNoEncontradoError capturada: {error}"
            )

    _titulo(32)
    empleados = [
        {"nombre": "Ana García", "puesto": "Analista de datos"},
        {"nombre": "Luis Pérez", "puesto": "Desarrollador"},
    ]
    for nombre in ("Luis Pérez", "Marta Ruiz"):
        print(f"Entrada: {nombre!r} -> {buscar_puesto(nombre, empleados)}")

    _titulo(33)
    print(f"Entrada: [1, 2, 3] y [10, 20, 30] -> {sumar_listas([1, 2, 3], [10, 20, 30])}")

    _titulo(34)
    print(f"Caso de uso del árbol -> {caso_uso_arbol()}")
    try:
        Arbol().quitar_rama(0)
    except IndexError as error:
        print(f"Quitar rama de un árbol sin ramas -> IndexError capturada: {error}")

    _titulo(35)
    print("El ejercicio 35 no existe en el PDF oficial (pasa del 34 al 36).")

    _titulo(36)
    for linea in caso_uso_banco():
        print(linea)
    try:
        UsuarioBanco("Carlos", 10, False).agregar_dinero(5)
    except SinCuentaCorrienteError as error:
        print(f"Extra -> SinCuentaCorrienteError capturada: {error}")

    _titulo(37)
    texto = "El gato come y el gato duerme, pero el perro ladra."
    print(f"Texto: {texto!r}")
    print(f"contar -> {procesar_texto(texto, 'contar')}")
    print(
        f"reemplazar 'gato' por 'tigre' -> {procesar_texto(texto, 'reemplazar', 'gato', 'tigre')!r}"
    )
    print(f"eliminar 'gato' -> {procesar_texto(texto, 'eliminar', 'gato')!r}")
    for opcion, args in (("traducir", ()), ("eliminar", ())):
        try:
            procesar_texto(texto, opcion, *args)
        except ValueError as error:
            print(f"{opcion} con {len(args)} argumentos -> ValueError capturada: {error}")

    _titulo(38)
    for hora in (9, 17, 23, 3):
        print(f"Entrada: {hora} h -> {clasificar_hora(hora)}")
    print(f"Hora actual ({datetime.now().hour} h) -> {clasificar_hora(datetime.now().hour)}")

    _titulo(39)
    for nota in (50, 75, 85, 95, 100):
        print(f"Entrada: {nota} -> {calificacion_texto(nota)}")
    try:
        calificacion_texto(120)
    except ValueError as error:
        print(f"Entrada: 120 -> ValueError capturada: {error}")

    _titulo(40)
    print(f"Rectángulo (4, 5) -> {calcular_area('rectangulo', (4, 5))}")
    print(f"Círculo (3,) -> {calcular_area('circulo', (3,)):.4f}")
    print(f"Triángulo (6, 2) -> {calcular_area('triangulo', (6, 2))}")
    try:
        calcular_area("hexagono", (1,))
    except ValueError as error:
        print(f"Hexágono -> ValueError capturada: {error}")

    _titulo(41)
    for precio, cupon in ((100, 15), (100, None), (100, -5), (10, 15)):
        print(
            f"Precio {precio} €, cupón {cupon} -> "
            f"precio final {calcular_precio_final(precio, cupon):.2f} €"
        )


# Ejercicios con input() disponibles en el menú: número -> (descripción, función)
EJERCICIOS_INTERACTIVOS = {
    "8": ("Dividir dos números", ejercicio_08_interactivo),
    "11": ("Validar la edad", ejercicio_11_interactivo),
    "31": ("Buscar un nombre en una lista", ejercicio_31_interactivo),
    "38": ("¿Es de día, tarde o noche?", ejercicio_38_interactivo),
    "39": ("Calificación en texto", ejercicio_39_interactivo),
    "41": ("Precio final con cupón", ejercicio_41_interactivo),
}


def menu_interactivo() -> None:
    """Menú para probar los ejercicios que piden datos por teclado."""
    while True:
        print("\n=== Menú de ejercicios interactivos ===")
        for numero, (descripcion, _) in EJERCICIOS_INTERACTIVOS.items():
            print(f"  {numero:>2}. {descripcion}")
        print("   0. Salir")
        opcion = input("Elige un ejercicio: ").strip()
        if opcion == "0":
            print("¡Hasta luego!")
            break
        elif opcion in EJERCICIOS_INTERACTIVOS:
            EJERCICIOS_INTERACTIVOS[opcion][1]()
        else:
            print("Opción no válida.")


def main(argv: list[str] | None = None) -> None:
    """Punto de entrada: sin argumentos ejecuta la demo; con --interactivo, el menú.

    Args:
        argv: Argumentos de línea de comandos (None = los reales, sys.argv).
    """
    parser = argparse.ArgumentParser(description="Katas de Python - thePower Data & Analytics")
    parser.add_argument(
        "--interactivo",
        action="store_true",
        help="abre un menú para probar los ejercicios que usan input()",
    )
    argumentos = parser.parse_args(argv)

    # En la consola de Windows la salida puede no ser UTF-8; así se ven bien tildes y €.
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8")

    if argumentos.interactivo:
        try:
            menu_interactivo()
        except (KeyboardInterrupt, EOFError):
            print("\nSaliendo del menú.")
    else:
        demo()


if __name__ == "__main__":
    main()
