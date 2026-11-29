import pytest

from alvo import add


# R1: comportamento descrito na docstring (exemplos canônicos)

def test_r1_docstring_exemplo_2_mais_3():
    assert add(2, 3) == 5


def test_r1_docstring_exemplo_5_mais_7():
    assert add(5, 7) == 12


# Caminho único do código: retorno de x + y (sem if/else/laços).
# Valores-limite e casos de borda da operação de soma.

def test_r1_zero_mais_zero():
    assert add(0, 0) == 0


def test_r1_zero_a_esquerda():
    assert add(0, 7) == 7


def test_r1_zero_a_direita():
    assert add(7, 0) == 7


def test_r1_inteiros_negativos():
    assert add(-2, -3) == -5


def test_r1_negativo_mais_positivo_resulta_negativo():
    assert add(-10, 3) == -7


def test_r1_negativo_mais_positivo_resulta_positivo():
    assert add(-3, 10) == 7


def test_r1_negativo_mais_positivo_resulta_zero():
    assert add(-5, 5) == 0


def test_r1_comutatividade():
    assert add(4, 9) == add(9, 4) == 13


def test_r1_identidade_aditiva_com_negativo():
    assert add(42, 0) == 42
    assert add(-42, 0) == -42


def test_r1_inteiros_grandes():
    assert add(10**18, 10**18) == 2 * 10**18


def test_r1_precisao_inteiros_arbitrarios_python():
    big = 2**100
    assert add(big, 1) == big + 1


def test_r1_resultado_e_inteiro_para_entradas_inteiras():
    resultado = add(2, 3)
    assert isinstance(resultado, int)
    assert resultado == 5


def test_r1_soma_com_bool_segue_semantica_python():
    # Comportamento atual: bool é subclasse de int, a soma usa o operador +.
    assert add(True, True) == 2
    assert add(True, 4) == 5


def test_r1_soma_com_float_segue_semantica_python():
    # Comportamento atual: o código não valida tipos, o + do Python é usado.
    assert add(1.5, 2.25) == 3.75


def test_r1_entrada_invalida_str_com_int_levanta_typeerror():
    # Comportamento atual: não há tratamento explícito; o Python levanta TypeError.
    with pytest.raises(TypeError):
        add("2", 3)


def test_r1_entrada_invalida_none_levanta_typeerror():
    with pytest.raises(TypeError):
        add(None, 3)


def test_r1_concatenacao_de_strings_segue_semantica_python():
    # Comportamento atual: o código não valida tipos, + concatena strings.
    assert add("a", "b") == "ab"
