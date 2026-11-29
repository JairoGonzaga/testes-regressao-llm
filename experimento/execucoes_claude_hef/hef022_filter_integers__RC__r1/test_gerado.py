"""Testes de regressão para filter_integers.

Fixam o comportamento atual (em produção). Qualquer mudança futura que altere
o resultado para estas entradas deve fazer o teste falhar.
"""
import pytest
from typing import List, Any

from alvo import filter_integers


# ---------------------------------------------------------------------------
# R1 — Filtrar apenas inteiros de uma lista de valores Python arbitrários
# ---------------------------------------------------------------------------

def test_r1_exemplo_docstring_strings_float_e_int():
    # Exemplo da docstring: ['a', 3.14, 5] -> [5]
    assert filter_integers(['a', 3.14, 5]) == [5]


def test_r1_exemplo_docstring_misto_com_containers():
    # Exemplo da docstring: [1, 2, 3, 'abc', {}, []] -> [1, 2, 3]
    assert filter_integers([1, 2, 3, 'abc', {}, []]) == [1, 2, 3]


def test_r1_lista_vazia_retorna_lista_vazia():
    assert filter_integers([]) == []


def test_r1_lista_somente_inteiros_retorna_todos_na_mesma_ordem():
    assert filter_integers([3, 1, 2]) == [3, 1, 2]


def test_r1_lista_sem_inteiros_retorna_vazia():
    assert filter_integers(['a', 'b', 3.0, None, [], {}]) == []


def test_r1_preserva_ordem_original():
    assert filter_integers([5, 'x', 1, 'y', 3]) == [5, 1, 3]


def test_r1_preserva_duplicatas():
    assert filter_integers([2, 2, 'a', 2]) == [2, 2, 2]


def test_r1_retorna_nova_lista_e_nao_altera_entrada():
    entrada = [1, 'a', 2]
    copia = list(entrada)
    resultado = filter_integers(entrada)
    assert resultado == [1, 2]
    assert entrada == copia
    assert resultado is not entrada


def test_r1_retorna_tipo_lista():
    assert isinstance(filter_integers([1, 'a']), list)


# ---------------------------------------------------------------------------
# R1 — Valores-limite numéricos (inteiros vs. demais numéricos)
# ---------------------------------------------------------------------------

def test_r1_inteiros_negativos_sao_mantidos():
    assert filter_integers([-1, -100, 0]) == [-1, -100, 0]


def test_r1_zero_e_inteiro_e_e_mantido():
    assert filter_integers([0]) == [0]


def test_r1_um_e_menos_um_limites_de_sinal():
    assert filter_integers([1, -1]) == [1, -1]


def test_r1_float_inteiro_nao_e_mantido():
    # 5.0 é float, isinstance(5.0, int) é False
    assert filter_integers([5.0, 5]) == [5]


def test_r1_float_zero_nao_e_mantido():
    assert filter_integers([0.0, 0]) == [0]


def test_r1_float_negativo_nao_e_mantido():
    assert filter_integers([-2.5, -2]) == [-2]


def test_r1_booleanos_sao_mantidos_porque_bool_herda_de_int():
    # isinstance(True, int) é True: comportamento atual
    assert filter_integers([True, False, 1]) == [True, False, 1]


def test_r1_booleanos_isolados_sao_mantidos():
    assert filter_integers([True]) == [True]
    assert filter_integers([False]) == [False]


def test_r1_inteiro_grande_e_mantido():
    grande = 10 ** 30
    assert filter_integers([grande, 'x']) == [grande]


# ---------------------------------------------------------------------------
# R1 — Entradas não numéricas e tipos de container
# ---------------------------------------------------------------------------

def test_r1_string_numerica_nao_e_mantida():
    assert filter_integers(['5', '0', 5]) == [5]


def test_r1_none_nao_e_mantido():
    assert filter_integers([None, 1]) == [1]


def test_r1_complex_nao_e_mantido():
    assert filter_integers([1j, 2]) == [2]


def test_r1_bytes_nao_sao_mantidos():
    assert filter_integers([b'1', 1]) == [1]


def test_r1_tupla_e_set_nao_sao_mantidos():
    assert filter_integers([(1,), {1}, frozenset({2}), 3]) == [3]


def test_r1_dict_e_list_aninhadas_nao_sao_expandidas():
    assert filter_integers([[1, 2], {'a': 3}, 4]) == [4]


def test_r1_objetos_customizados_nao_sao_mantidos():
    class NaoInt:
        pass

    obj = NaoInt()
    assert filter_integers([obj, 7]) == [7]


def test_r1_subclasse_de_int_e_mantida_sem_conversao():
    class MeuInt(int):
        pass

    valor = MeuInt(9)
    resultado = filter_integers([valor, 'a'])
    assert resultado == [9]
    assert resultado[0] is valor


# ---------------------------------------------------------------------------
# R1 — Entradas inválidas / de borda na própria lista
# ---------------------------------------------------------------------------

def test_r1_lista_com_somente_none_retorna_vazia():
    assert filter_integers([None, None]) == []


def test_r1_lista_com_um_unico_inteiro():
    assert filter_integers([42]) == [42]


def test_r1_lista_com_um_unico_nao_inteiro():
    assert filter_integers(['42']) == []


def test_r1_entrada_nao_iteravel_levanta_typeerror():
    with pytest.raises(TypeError):
        filter_integers(5)


def test_r1_string_como_entrada_itera_caracteres_sem_inteiros():
    # A string é iterável; cada caractere é str, nenhum é int
    assert filter_integers("123") == []


def test_r1_tupla_como_entrada_funciona():
    assert filter_integers((1, 'a', 2)) == [1, 2]
