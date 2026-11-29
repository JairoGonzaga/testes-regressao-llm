import pytest
from alvo import get_positive


# R1 — Retorna apenas os números positivos da lista, preservando a ordem.

def test_r1_exemplo_docstring_1():
    assert get_positive([-1, 2, -4, 5, 6]) == [2, 5, 6]


def test_r1_exemplo_docstring_2():
    assert get_positive([5, 3, -5, 2, -3, 3, 9, 0, 123, 1, -10]) == [5, 3, 2, 3, 9, 123, 1]


def test_r1_lista_vazia_retorna_lista_vazia():
    assert get_positive([]) == []


def test_r1_todos_positivos_retorna_todos():
    assert get_positive([1, 2, 3]) == [1, 2, 3]


def test_r1_todos_negativos_retorna_vazio():
    assert get_positive([-1, -2, -3]) == []


def test_r1_zero_nao_e_positivo_limite_inferior():
    assert get_positive([0]) == []


def test_r1_zero_removido_entre_positivos():
    assert get_positive([3, 0, 4]) == [3, 4]


def test_r1_menos_um_nao_e_positivo_limite():
    assert get_positive([-1]) == []


def test_r1_um_e_positivo_limite():
    assert get_positive([1]) == [1]


def test_r1_limite_menos_um_e_um_juntos():
    assert get_positive([-1, 0, 1]) == [1]


def test_r1_floats_positivos_e_negativos():
    assert get_positive([0.5, -0.5, 2.0, -3.1]) == [0.5, 2.0]


def test_r1_float_muito_pequeno_positivo():
    assert get_positive([1e-9, -1e-9]) == [1e-9]


def test_r1_preserva_ordem_original():
    assert get_positive([9, 1, 5, 3]) == [9, 1, 5, 3]


def test_r1_preserva_duplicatas():
    assert get_positive([2, 2, -2, 2]) == [2, 2, 2]


def test_r1_nao_modifica_lista_original():
    entrada = [-1, 2, -4, 5]
    copia = list(entrada)
    get_positive(entrada)
    assert entrada == copia


def test_r1_retorna_nova_lista():
    entrada = [1, 2, 3]
    resultado = get_positive(entrada)
    assert resultado is not entrada


def test_r1_tipo_de_retorno_e_list():
    assert isinstance(get_positive([1, -1]), list)


def test_r1_mistura_de_tipos_numericos():
    assert get_positive([1, 2.5, -3, 0.0, 4]) == [1, 2.5, 4]


def test_r1_valores_grandes():
    assert get_positive([10**12, -10**12]) == [10**12]


def test_r1_entrada_tupla_iterable_funciona():
    # O código itera sobre qualquer iterável; fixa o comportamento atual.
    assert get_positive((3, -3, 0, 7)) == [3, 7]


def test_r1_entrada_nao_iteravel_levanta_typeerror():
    with pytest.raises(TypeError):
        get_positive(5)


def test_r1_none_levanta_typeerror():
    with pytest.raises(TypeError):
        get_positive(None)


def test_r1_elemento_nao_comparavel_levanta_typeerror():
    with pytest.raises(TypeError):
        get_positive([1, "a", 2])
