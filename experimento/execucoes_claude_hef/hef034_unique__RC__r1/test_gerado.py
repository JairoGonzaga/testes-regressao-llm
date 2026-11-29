import pytest
from alvo import unique


# R1 — Retorna os elementos únicos de uma lista, ordenados ascendentemente.

def test_r1_exemplo_da_docstring():
    assert unique([5, 3, 5, 2, 3, 3, 9, 0, 123]) == [0, 2, 3, 5, 9, 123]


def test_r1_lista_vazia_retorna_lista_vazia():
    assert unique([]) == []


def test_r1_lista_com_um_elemento():
    assert unique([7]) == [7]


def test_r1_sem_duplicatas_mantem_todos_ordenados():
    assert unique([3, 1, 2]) == [1, 2, 3]


def test_r1_todos_iguais_retorna_um_elemento():
    assert unique([4, 4, 4, 4]) == [4]


def test_r1_ja_ordenada_sem_duplicatas():
    assert unique([1, 2, 3]) == [1, 2, 3]


def test_r1_ordem_decrescente_vira_crescente():
    assert unique([9, 7, 5, 3, 1]) == [1, 3, 5, 7, 9]


def test_r1_remove_duplicatas_de_forma_completa():
    resultado = unique([1, 1, 2, 2, 3, 3])
    assert resultado == [1, 2, 3]
    assert len(resultado) == len(set(resultado))


def test_r1_inteiros_negativos_e_zero():
    assert unique([0, -1, -1, 5, -10, 0]) == [-10, -1, 0, 5]


def test_r1_valor_zero_isolado():
    assert unique([0]) == [0]


def test_r1_limite_inferior_e_superior_de_inteiros_grandes():
    grande = 10**18
    assert unique([grande, -grande, grande]) == [-grande, grande]


def test_r1_floats_ordenados_e_deduplicados():
    assert unique([2.5, 1.0, 2.5, 0.0]) == [0.0, 1.0, 2.5]


def test_r1_inteiro_e_float_equivalentes_sao_deduplicados():
    # set() considera 1 == 1.0; o valor mantido é o primeiro encontrado pelo set.
    resultado = unique([1, 1.0, 2])
    assert len(resultado) == 2
    assert resultado[0] == 1
    assert resultado[1] == 2


def test_r1_strings_ordenadas_lexicograficamente():
    assert unique(["b", "a", "c", "a"]) == ["a", "b", "c"]


def test_r1_strings_maiusculas_antes_de_minusculas():
    assert unique(["b", "B", "a"]) == ["B", "a", "b"]


def test_r1_tuplas_como_elementos():
    assert unique([(2, 1), (1, 2), (2, 1)]) == [(1, 2), (2, 1)]


def test_r1_retorno_e_do_tipo_lista():
    assert isinstance(unique([3, 1, 3]), list)


def test_r1_entrada_nao_e_modificada():
    entrada = [5, 3, 5, 2]
    copia = list(entrada)
    unique(entrada)
    assert entrada == copia


def test_r1_tupla_como_entrada_retorna_lista():
    assert unique((3, 1, 3, 2)) == [1, 2, 3]


def test_r1_string_como_entrada_retorna_caracteres_unicos_ordenados():
    assert unique("banana") == ["a", "b", "n"]


def test_r1_conjunto_como_entrada_retorna_lista_ordenada():
    assert unique({4, 2, 4, 1}) == [1, 2, 4]


def test_r1_entrada_invalida_none_levanta_typeerror():
    with pytest.raises(TypeError):
        unique(None)


def test_r1_entrada_invalida_inteiro_levanta_typeerror():
    with pytest.raises(TypeError):
        unique(42)


def test_r1_lista_com_tipos_misturados_levanta_typeerror():
    # sorted() não compara int com str.
    with pytest.raises(TypeError):
        unique([1, "a"])


def test_r1_lista_com_elemento_nao_hashable_levanta_typeerror():
    # set() exige elementos hashable.
    with pytest.raises(TypeError):
        unique([[1, 2], [1, 2]])
