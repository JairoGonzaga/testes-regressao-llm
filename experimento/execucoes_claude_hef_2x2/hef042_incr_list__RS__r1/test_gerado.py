import pytest

from alvo import incr_list


# R1 — Cada elemento da lista é incrementado em 1.


def test_r1_exemplo_da_docstring_lista_simples():
    assert incr_list([1, 2, 3]) == [2, 3, 4]


def test_r1_exemplo_da_docstring_lista_maior():
    assert incr_list([5, 3, 5, 2, 3, 3, 9, 0, 123]) == [6, 4, 6, 3, 4, 4, 10, 1, 124]


def test_r1_lista_vazia_retorna_lista_vazia():
    assert incr_list([]) == []


def test_r1_lista_com_um_elemento():
    assert incr_list([7]) == [8]


def test_r1_retorna_nova_lista_sem_alterar_a_original():
    original = [1, 2, 3]
    resultado = incr_list(original)
    assert resultado == [2, 3, 4]
    assert original == [1, 2, 3]
    assert resultado is not original


def test_r1_tamanho_do_resultado_igual_ao_da_entrada():
    entrada = [10, 20, 30, 40]
    assert len(incr_list(entrada)) == len(entrada)


def test_r1_ordem_dos_elementos_preservada():
    assert incr_list([3, 1, 2]) == [4, 2, 3]


def test_r1_elemento_zero_vira_um():
    assert incr_list([0]) == [1]


def test_r1_negativos_sao_incrementados():
    assert incr_list([-1, -2, 0, 1]) == [0, -1, 1, 2]


def test_r1_limite_menos_um_vira_zero():
    assert incr_list([-1]) == [0]


def test_r1_elementos_repetidos():
    assert incr_list([4, 4, 4]) == [5, 5, 5]


def test_r1_valor_grande():
    assert incr_list([123]) == [124]


def test_r1_floats_sao_incrementados_por_um():
    assert incr_list([1.5, 2.0, -0.5]) == [2.5, 3.0, 0.5]


def test_r1_tupla_de_entrada_retorna_lista():
    assert incr_list((1, 2, 3)) == [2, 3, 4]


def test_r1_valores_booleanos_tratados_como_inteiros():
    assert incr_list([True, False]) == [2, 1]


def test_r1_elemento_nao_numerico_gera_type_error():
    with pytest.raises(TypeError):
        incr_list([1, "a", 3])


def test_r1_none_como_elemento_gera_type_error():
    with pytest.raises(TypeError):
        incr_list([1, None])


def test_r1_entrada_none_gera_type_error():
    with pytest.raises(TypeError):
        incr_list(None)


def test_r1_entrada_inteiro_gera_type_error():
    with pytest.raises(TypeError):
        incr_list(5)


def test_r1_string_gera_type_error_por_somar_int_a_str():
    with pytest.raises(TypeError):
        incr_list(["a", "b"])
