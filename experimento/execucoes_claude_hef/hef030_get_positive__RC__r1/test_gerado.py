import pytest
from alvo import get_positive


# R1: retorna apenas os números positivos (> 0), preservando a ordem original.

def test_r1_exemplo_docstring_1():
    assert get_positive([-1, 2, -4, 5, 6]) == [2, 5, 6]


def test_r1_exemplo_docstring_2():
    assert get_positive([5, 3, -5, 2, -3, 3, 9, 0, 123, 1, -10]) == [5, 3, 2, 3, 9, 123, 1]


def test_r1_lista_vazia_retorna_lista_vazia():
    assert get_positive([]) == []


def test_r1_todos_positivos_sao_mantidos():
    assert get_positive([1, 2, 3]) == [1, 2, 3]


def test_r1_todos_nao_positivos_resultam_em_lista_vazia():
    assert get_positive([-1, -2, -3]) == []


def test_r1_zero_nao_e_positivo_limite_inferior():
    assert get_positive([0]) == []


def test_r1_zeros_sao_removidos_em_meio_a_positivos():
    assert get_positive([0, 1, 0, 2, 0]) == [1, 2]


def test_r1_menor_positivo_inteiro_e_mantido_limite():
    assert get_positive([1]) == [1]


def test_r1_menos_um_nao_e_positivo_limite():
    assert get_positive([-1]) == []


def test_r1_limite_logo_abaixo_de_zero_nao_e_positivo():
    assert get_positive([-1, 0, 1]) == [1]


def test_r1_floats_positivos_sao_mantidos():
    assert get_positive([0.5, 2.25, 1e-9]) == [0.5, 2.25, 1e-9]


def test_r1_floats_nao_positivos_sao_removidos():
    assert get_positive([-0.5, 0.0, -1e-9]) == []


def test_r1_float_zero_negativo_nao_e_positivo():
    assert get_positive([-0.0]) == []


def test_r1_preserva_ordem_original():
    assert get_positive([3, -1, 2, -5, 1]) == [3, 2, 1]


def test_r1_preserva_duplicatas():
    assert get_positive([2, 2, -2, 2]) == [2, 2, 2]


def test_r1_retorna_nova_lista_sem_alterar_entrada():
    entrada = [-1, 2, -3, 4]
    copia = list(entrada)
    resultado = get_positive(entrada)
    assert resultado == [2, 4]
    assert entrada == copia
    assert resultado is not entrada


def test_r1_retorno_e_do_tipo_list():
    assert isinstance(get_positive([1, -1]), list)


def test_r1_tupla_como_entrada_e_iteravel():
    assert get_positive((-1, 2, 3)) == [2, 3]


def test_r1_string_como_entrada_falha_na_comparacao():
    # Caracteres comparados com 0 levantam TypeError no código atual.
    with pytest.raises(TypeError):
        get_positive(["a", "b"])


def test_r1_elemento_nao_numerico_levanta_type_error():
    with pytest.raises(TypeError):
        get_positive([1, "x", 2])


def test_r1_none_como_entrada_levanta_type_error():
    with pytest.raises(TypeError):
        get_positive(None)


def test_r1_none_como_elemento_levanta_type_error():
    with pytest.raises(TypeError):
        get_positive([1, None, 2])


def test_r1_inteiro_como_entrada_levanta_type_error():
    with pytest.raises(TypeError):
        get_positive(5)


def test_r1_grande_inteiro_positivo_e_mantido():
    grande = 10**20
    assert get_positive([grande, -grande]) == [grande]


def test_r1_booleanos_sao_tratados_como_inteiros():
    # True == 1 > 0 e False == 0, portanto só True é mantido.
    assert get_positive([True, False]) == [True]
