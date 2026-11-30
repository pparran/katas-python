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
