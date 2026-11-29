import pytest

from alvo import incr_list


# R1 — Cada elemento da lista é incrementado em 1; a lista é devolvida em nova lista.


def test_r1_exemplo_da_docstring_lista_pequena():
    assert incr_list([1, 2, 3]) == [2, 3, 4]


def test_r1_exemplo_da_docstring_lista_maior():
    assert incr_list([5, 3, 5, 2, 3, 3, 9, 0, 123]) == [6, 4, 6, 3, 4, 4, 10, 1, 124]


def test_r1_lista_vazia_retorna_lista_vazia():
    assert incr_list([]) == []


def test_r1_lista_com_um_elemento():
    assert incr_list([7]) == [8]


def test_r1_zero_vira_um():
    assert incr_list([0]) == [1]


def test_r1_negativos_sao_incrementados():
    assert incr_list([-1, -2, -3]) == [0, -1, -2]


def test_r1_negativo_para_zero_limite():
    assert incr_list([-1]) == [0]


def test_r1_mistura_negativos_zero_e_positivos():
    assert incr_list([-5, 0, 5]) == [-4, 1, 6]


def test_r1_elementos_repetidos_sao_todos_incrementados():
    assert incr_list([3, 3, 3]) == [4, 4, 4]


def test_r1_ordem_dos_elementos_e_preservada():
    assert incr_list([9, 1, 5]) == [10, 2, 6]


def test_r1_grandes_valores_inteiros():
    assert incr_list([123, 10**12]) == [124, 10**12 + 1]


def test_r1_valor_limite_inteiro_maximo_python_sem_overflow():
    grande = 2**63 - 1
    assert incr_list([grande]) == [2**63]


def test_r1_floats_sao_incrementados_por_um():
    assert incr_list([1.5, 2.0]) == [2.5, 3.0]


def test_r1_nao_modifica_lista_original():
    original = [1, 2, 3]
    resultado = incr_list(original)
    assert original == [1, 2, 3]
    assert resultado == [2, 3, 4]


def test_r1_retorna_nova_lista_e_nao_a_mesma_referencia():
    original = [1, 2]
    resultado = incr_list(original)
    assert resultado is not original


def test_r1_retorna_do_tipo_list():
    assert isinstance(incr_list([1, 2]), list)


def test_r1_tamanho_do_resultado_igual_ao_da_entrada():
    entrada = list(range(50))
    assert len(incr_list(entrada)) == len(entrada)


def test_r1_booleanos_sao_tratados_como_inteiros():
    # True + 1 == 2 e False + 1 == 1 em Python
    assert incr_list([True, False]) == [2, 1]


def test_r1_tupla_como_entrada_retorna_lista():
    assert incr_list((1, 2, 3)) == [2, 3, 4]


def test_r1_string_como_entrada_levanta_type_error():
    # Comportamento atual: "a" + 1 não é suportado
    with pytest.raises(TypeError):
        incr_list(["a"])


def test_r1_none_como_elemento_levanta_type_error():
    with pytest.raises(TypeError):
        incr_list([None])


def test_r1_entrada_none_levanta_type_error():
    # Iterar sobre None não é possível
    with pytest.raises(TypeError):
        incr_list(None)


def test_r1_entrada_inteiro_levanta_type_error():
    with pytest.raises(TypeError):
        incr_list(5)
