"""Tests de las funciones no interactivas de katas.py (ejecutar con: pytest)."""

import math

import pytest

import katas as k

# --- Ejercicios 1-10 ---------------------------------------------------------


def test_01_frecuencia_letras_ignora_espacios_y_mayusculas():
    assert k.frecuencia_letras("Hola hola") == {"h": 2, "o": 2, "l": 2, "a": 2}
    assert k.frecuencia_letras("   ") == {}


def test_02_doblar_valores():
    assert k.doblar_valores([1, 2.5, -3]) == [2, 5.0, -6]
    assert k.doblar_valores([]) == []
    with pytest.raises(TypeError):
        k.doblar_valores([1, "dos"])


def test_03_palabras_que_contienen():
    assert k.palabras_que_contienen(["Casa", "perro", "escaso"], "cas") == ["Casa", "escaso"]
    with pytest.raises(ValueError):
        k.palabras_que_contienen(["casa"], "")


def test_04_diferencia_listas():
    assert k.diferencia_listas([10, 5], [3, 8]) == [7, -3]
    with pytest.raises(ValueError):
        k.diferencia_listas([1, 2], [1])


def test_05_evaluar_notas():
    assert k.evaluar_notas([5, 5]) == (5.0, "aprobado")
    assert k.evaluar_notas([4, 5]) == (4.5, "suspenso")
    assert k.evaluar_notas([6, 6], nota_aprobado=7) == (6.0, "suspenso")
    with pytest.raises(k.ListaVaciaError):
        k.evaluar_notas([])


def test_06_factorial():
    assert k.factorial(0) == 1
    assert k.factorial(1) == 1
    assert k.factorial(6) == 720
    for invalido in (-1, 2.5, True):
        with pytest.raises(ValueError):
            k.factorial(invalido)


def test_07_tuplas_a_strings():
    assert k.tuplas_a_strings([(1, "a"), ("b",)]) == ["1 a", "b"]
    assert k.tuplas_a_strings([(1, 2)], separador="-") == ["1-2"]
    with pytest.raises(TypeError):
        k.tuplas_a_strings([[1, 2]])


def test_08_intentar_division():
    assert k.intentar_division("10", "4") == (True, "División realizada con éxito: 10 / 4 = 2.5")
    exito, mensaje = k.intentar_division("1", "0")
    assert not exito and "cero" in mensaje
    exito, mensaje = k.intentar_division("uno", "2")
    assert not exito and "no es numérico" in mensaje


def test_09_filtrar_mascotas_permitidas():
    entrada = ["Perro", "Tigre", "oso", "Serpiente Pitón", "Gato"]
    assert k.filtrar_mascotas_permitidas(entrada) == ["Perro", "Gato"]
    assert k.filtrar_mascotas_permitidas([]) == []


def test_10_promedio_con_excepcion_y_manejo():
    assert k.promedio_con_excepcion([1, 2, 3]) == 2
    with pytest.raises(k.ListaVaciaError):
        k.promedio_con_excepcion([])
    assert k.promedio_seguro([]) is None
    assert k.promedio_seguro([4]) == 4


# --- Ejercicios 11-20 --------------------------------------------------------


def test_11_validar_edad():
    assert k.validar_edad(" 0 ") == 0
    assert k.validar_edad("120") == 120
    with pytest.raises(ValueError):
        k.validar_edad("veinte")
    with pytest.raises(k.EdadFueraDeRangoError):
        k.validar_edad("121")
    with pytest.raises(k.EdadFueraDeRangoError):
        k.validar_edad("-1")


def test_12_longitudes_palabras():
    assert k.longitudes_palabras("Hola, mundo feliz.") == [4, 5, 5]
    assert k.longitudes_palabras("") == []


def test_13_letras_mayus_minus_sin_repetir_y_ordenado():
    assert k.letras_mayus_minus("baAB c1!") == [("A", "a"), ("B", "b"), ("C", "c")]
    assert k.letras_mayus_minus({"z", "Z"}) == [("Z", "z")]
    assert k.letras_mayus_minus("") == []


def test_14_palabras_que_empiezan_por():
    assert k.palabras_que_empiezan_por(["Mango", "pera", "melón"], "m") == ["Mango", "melón"]
    with pytest.raises(ValueError):
        k.palabras_que_empiezan_por(["a"], "ab")


def test_15_sumar_tres():
    assert k.sumar_tres([0, -3, 1.5]) == [3, 0, 4.5]
    assert k.sumar_tres([]) == []


def test_16_palabras_mas_largas_que():
    assert k.palabras_mas_largas_que("uno dos tres cuatro", 3) == ["tres", "cuatro"]
    with pytest.raises(ValueError):
        k.palabras_mas_largas_que("hola", -1)


def test_17_digitos_a_numero():
    assert k.digitos_a_numero([5, 7, 2]) == 572
    assert k.digitos_a_numero([0, 4]) == 4
    with pytest.raises(k.ListaVaciaError):
        k.digitos_a_numero([])
    with pytest.raises(ValueError):
        k.digitos_a_numero([1, 12])


def test_18_estudiantes_destacados():
    destacados = k.estudiantes_destacados(k.crear_estudiantes())
    assert [e["nombre"] for e in destacados] == ["Ana", "Marta"]
    assert k.estudiantes_destacados([]) == []


def test_19_filtrar_impares():
    assert k.filtrar_impares([1, 2, 3, -5, 0]) == [1, 3, -5]


def test_20_solo_enteros():
    assert k.solo_enteros([1, "2", 3, "tres", True]) == [1, 3]


# --- Ejercicios 21-30 --------------------------------------------------------


def test_21_calcular_cubo():
    assert k.calcular_cubo(3) == 27
    assert k.calcular_cubo(-2) == -8
    with pytest.raises(TypeError):
        k.calcular_cubo("3")


def test_22_producto_total():
    assert k.producto_total([2, 3, 4]) == 24
    assert k.producto_total([]) == 1
    assert k.producto_total([5, 0]) == 0


def test_23_concatenar_palabras():
    assert k.concatenar_palabras(["Hola", "mundo"]) == "Hola mundo"
    assert k.concatenar_palabras(["a", "b"], separador="") == "ab"
    assert k.concatenar_palabras([]) == ""


def test_24_diferencia_total():
    assert k.diferencia_total([100, 20, 5]) == 75
    assert k.diferencia_total([7]) == 7
    with pytest.raises(k.ListaVaciaError):
        k.diferencia_total([])


def test_25_contar_caracteres():
    assert k.contar_caracteres("Hola mundo") == 10
    assert k.contar_caracteres("Hola mundo", contar_espacios=False) == 9
    assert k.contar_caracteres("") == 0


def test_26_resto_division():
    assert k.resto_division(17, 5) == 2
    with pytest.raises(ZeroDivisionError):
        k.resto_division(1, 0)


def test_27_calcular_promedio():
    assert k.calcular_promedio([3, 5, 10]) == 6
    with pytest.raises(k.ListaVaciaError):
        k.calcular_promedio([])


def test_28_primer_duplicado():
    assert k.primer_duplicado([3, 1, 2, 1, 3]) == 1
    assert k.primer_duplicado(["a", "b"]) is None
    assert k.primer_duplicado([]) is None


def test_29_enmascarar():
    assert k.enmascarar(1234567890) == "######7890"
    assert k.enmascarar("abc") == "abc"
    assert k.enmascarar("abcd") == "abcd"
    assert k.enmascarar("") == ""


def test_30_son_anagramas():
    assert k.son_anagramas("Roma", "amor")
    assert k.son_anagramas("La crisis", "Las ricis")
    assert not k.son_anagramas("hola", "adiós")
    assert not k.son_anagramas("roma", "Roma")  # mismo orden: no es anagrama
    assert not k.son_anagramas("", "")


# --- Ejercicios 31-41 --------------------------------------------------------


def test_31_buscar_nombre():
    assert "Luis" in k.buscar_nombre(["Ana", "Luis"], " luis ")
    with pytest.raises(k.NombreNoEncontradoError):
        k.buscar_nombre(["Ana"], "Pedro")
    with pytest.raises(k.NombreNoEncontradoError):
        k.buscar_nombre([], "Ana")


def test_32_buscar_puesto():
    empleados = [{"nombre": "Ana García", "puesto": "Analista"}]
    assert k.buscar_puesto("ana  garcía", empleados) == "Analista"
    assert k.buscar_puesto("Pedro Ruiz", empleados) == "Pedro Ruiz no trabaja aquí."


def test_33_sumar_listas():
    assert k.sumar_listas([1, 2, 3], [10, 20, 30]) == [11, 22, 33]
    assert k.sumar_listas([], []) == []


def test_34_arbol_caso_de_uso():
    assert k.caso_uso_arbol() == {
        "longitud_tronco": 2,
        "numero_ramas": 2,
        "longitudes_ramas": [2, 1],
    }


def test_34_arbol_metodos_y_errores():
    arbol = k.Arbol()
    assert arbol.tronco == 1 and arbol.ramas == []
    with pytest.raises(IndexError):
        arbol.quitar_rama(0)
    arbol.nueva_rama()
    with pytest.raises(IndexError):
        arbol.quitar_rama(1)
    with pytest.raises(IndexError):
        arbol.quitar_rama(-1)
    arbol.quitar_rama(0)
    assert arbol.info_arbol()["numero_ramas"] == 0


def test_36_banco_caso_de_uso():
    registro = k.caso_uso_banco()
    assert "FALLIDA" in registro[2]
    assert registro[-1].endswith("Alicia: 50 | Bob: 70")


def test_36_banco_transferencia_correcta():
    alicia = k.UsuarioBanco("Alicia", 100, True)
    bob = k.UsuarioBanco("Bob", 50, True)
    alicia.transferir_dinero(bob, 30)  # de Bob hacia Alicia
    assert (alicia.saldo, bob.saldo) == (130, 20)


def test_36_banco_errores():
    alicia = k.UsuarioBanco("Alicia", 100, True)
    bob = k.UsuarioBanco("Bob", 50, True)
    sin_cuenta = k.UsuarioBanco("Carlos", 10, False)
    with pytest.raises(k.SaldoInsuficienteError):
        alicia.retirar_dinero(101)
    with pytest.raises(k.SaldoInsuficienteError):
        alicia.transferir_dinero(bob, 51)
    assert (alicia.saldo, bob.saldo) == (100, 50)  # la transferencia fallida no mueve dinero
    with pytest.raises(ValueError):
        alicia.agregar_dinero(0)
    with pytest.raises(ValueError):
        alicia.retirar_dinero(-5)
    with pytest.raises(k.SinCuentaCorrienteError):
        sin_cuenta.agregar_dinero(5)
    with pytest.raises(k.SinCuentaCorrienteError):
        alicia.transferir_dinero(sin_cuenta, 5)
    with pytest.raises(ValueError):
        alicia.transferir_dinero(alicia, 5)
    with pytest.raises(ValueError):
        k.UsuarioBanco("Dani", -1, True)


def test_37_funciones_de_texto():
    texto = "El sol y el solar. Sol!"
    assert k.contar_palabras(texto) == {"el": 2, "sol": 2, "y": 1, "solar": 1}
    assert k.reemplazar_palabras(texto, "sol", "mar") == "El mar y el solar. mar!"
    assert k.eliminar_palabra("El gato , el perro", "gato") == "El, el perro"


def test_37_procesar_texto():
    texto = "uno dos uno"
    assert k.procesar_texto(texto, "contar") == {"uno": 2, "dos": 1}
    assert k.procesar_texto(texto, "reemplazar", "uno", "tres") == "tres dos tres"
    assert k.procesar_texto(texto, "eliminar", "dos") == "uno uno"
    with pytest.raises(ValueError):
        k.procesar_texto(texto, "traducir")
    with pytest.raises(ValueError):
        k.procesar_texto(texto, "reemplazar", "uno")
    with pytest.raises(ValueError):
        k.procesar_texto(texto, "contar", "sobra")


@pytest.mark.parametrize(
    ("hora", "esperado"),
    [
        (0, "noche"),
        (5, "noche"),
        (6, "día"),
        (13, "día"),
        (14, "tarde"),
        (20, "tarde"),
        (21, "noche"),
    ],
)
def test_38_clasificar_hora(hora, esperado):
    assert k.clasificar_hora(hora) == esperado


def test_38_clasificar_hora_invalida():
    for invalida in (-1, 24, "10", 9.5):
        with pytest.raises(ValueError):
            k.clasificar_hora(invalida)


@pytest.mark.parametrize(
    ("nota", "esperado"),
    [
        (0, "insuficiente"),
        (69, "insuficiente"),
        (69.5, "insuficiente"),
        (70, "bien"),
        (79, "bien"),
        (80, "muy bien"),
        (89, "muy bien"),
        (90, "excelente"),
        (100, "excelente"),
    ],
)
def test_39_calificacion_texto(nota, esperado):
    assert k.calificacion_texto(nota) == esperado


def test_39_calificacion_fuera_de_rango():
    for invalida in (-1, 101, "90"):
        with pytest.raises(ValueError):
            k.calificacion_texto(invalida)


def test_40_calcular_area():
    assert k.calcular_area("rectangulo", (4, 5)) == 20
    assert k.calcular_area("Círculo", (1,)) == pytest.approx(math.pi)
    assert k.calcular_area("triangulo", (6, 2)) == 6
    with pytest.raises(ValueError):
        k.calcular_area("hexagono", (1,))
    with pytest.raises(ValueError):
        k.calcular_area("circulo", (1, 2))
    with pytest.raises(ValueError):
        k.calcular_area("rectangulo", (4, -5))
    with pytest.raises(ValueError):
        k.calcular_area("rectangulo", [4, 5])


def test_41_calcular_precio_final():
    assert k.calcular_precio_final(100, 15) == 85
    assert k.calcular_precio_final(100) == 100
    assert k.calcular_precio_final(100, 0) == 100
    assert k.calcular_precio_final(100, -5) == 100
    assert k.calcular_precio_final(10, 15) == 0
    with pytest.raises(ValueError):
        k.calcular_precio_final(-1, 5)


def test_main_demo_no_pide_input(monkeypatch, capsys):
    """La demo debe ejecutarse entera sin llamar nunca a input()."""

    def input_prohibido(*_):
        raise AssertionError("La demo no debe pedir datos al usuario")

    monkeypatch.setattr("builtins.input", input_prohibido)
    k.main([])
    salida = capsys.readouterr().out
    assert all(f"--- Ejercicio {n} ---" in salida for n in range(1, 42))
