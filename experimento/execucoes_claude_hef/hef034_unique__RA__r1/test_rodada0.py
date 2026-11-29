import pytest
from alvo import unique


# R1 - Retorna os elementos únicos de uma lista, em ordem crescente

def test_r1_exemplo_da_docstring():
    assert unique([5, 3, 5, 2, 3, 3, 9, 0, 123]) == [0, 2, 3, 5, 9, 123]


def test_r1_retorna_lista_ordenada_sem_duplicatas():
    assert unique([3, 1, 2, 1, 3]) == [1, 2, 3]


def test_r1_lista_ja_ordenada_sem_duplicatas_permanece_igual():
    assert unique([1, 2, 3, 4]) == [1, 2, 3, 4]


def test_r1_lista_ordenada_inversa_sem_duplicatas():
    assert unique([4, 3, 2, 1]) == [1, 2, 3, 4]


def test_r1_todos_os_elementos_iguais_resulta_em_um_elemento():
    assert unique([7, 7, 7, 7]) == [7]


def test_r1_um_unico_elemento():
    assert unique([42]) == [42]


def test_r1_lista_vazia_retorna_lista_vazia():
    assert unique([]) == []


def test_r1_elementos_negativos_e_zero():
    assert unique([0, -1, 5, -1, 0, -10]) == [-10, -1, 0, 5]


def test_r1_inteiros_grandes():
    assert unique([10**12, 10**6, 10**12]) == [10**6, 10**12]


def test_r1_strings_sao_ordenadas_lexicograficamente():
    assert unique(["b", "a", "c", "a"]) == ["a", "b", "c"]


def test_r1_floats_sao_ordenados():
    assert unique([2.5, 1.0, 2.5, -0.5]) == [-0.5, 1.0, 2.5]


def test_r1_tuplas_sao_ordenadas_por_comparacao():
    assert unique([(2, 1), (1, 2), (2, 1)]) == [(1, 2), (2, 1)]


def test_r1_valores_booleanos_colapsam_com_inteiros():
    # True == 1 e False == 0 em Python, portanto set() os trata como iguais aos inteiros
    assert unique([True, 1, False, 0]) == [0, 1]


def test_r1_tupla_de_entrada_retorna_lista():
    result = unique((3, 1, 3))
    assert result == [1, 3]
    assert isinstance(result, list)


def test_r1_nao_modifica_a_lista_original():
    original = [3, 1, 2, 1]
    unique(original)
    assert original == [3, 1, 2, 1]


def test_r1_retorno_e_nova_lista():
    original = [1, 2]
    result = unique(original)
    assert result is not original


# R1 - Entradas inválidas (comportamento atual do código)

def test_r1_entrada_none_levanta_type_error():
    with pytest.raises(TypeError):
        unique(None)


def test_r1_entrada_inteiro_levanta_type_error():
    with pytest.raises(TypeError):
        unique(5)


def test_r1_lista_com_elementos_nao_comparaveis_levanta_type_error():
    # Elementos não hasheáveis (ex.: listas) levantam TypeError ao montar o set
    with pytest.raises(TypeError):
        unique([[1], [2]])


def test_r1_lista_com_tipos_mistos_nao_ordenaveis_levanta_type_error():
    # str e int não podem ser comparados entre si no sorted()
    with pytest.raises(TypeError):
        unique([1, "a"])
