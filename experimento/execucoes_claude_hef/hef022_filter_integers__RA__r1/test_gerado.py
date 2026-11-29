"""Testes de regressão para filter_integers.

Fixam o comportamento atual (correto e em produção). Qualquer mudança futura
que altere o resultado desta função deve fazer ao menos um teste falhar.
"""
import pytest

from alvo import filter_integers


# ---------------------------------------------------------------------------
# R1 — Filtra uma lista de valores Python arbitrários, mantendo apenas inteiros
# ---------------------------------------------------------------------------

def test_r1_exemplo_docstring_misto_com_float_e_string():
    # Exemplo da docstring: strings e floats são descartados
    assert filter_integers(['a', 3.14, 5]) == [5]


def test_r1_exemplo_docstring_inteiros_e_objetos_nao_inteiros():
    # Exemplo da docstring: str, dict e list são descartados
    assert filter_integers([1, 2, 3, 'abc', {}, []]) == [1, 2, 3]


def test_r1_lista_vazia_retorna_lista_vazia():
    assert filter_integers([]) == []


def test_r1_somente_inteiros_retorna_todos_na_mesma_ordem():
    assert filter_integers([3, 1, 2]) == [3, 1, 2]


def test_r1_nenhum_inteiro_retorna_lista_vazia():
    assert filter_integers(['a', 'b', 1.5, None, [], {}]) == []


def test_r1_preserva_ordem_original():
    assert filter_integers([5, 'x', 2, 9.0, 1]) == [5, 2, 1]


def test_r1_preserva_duplicatas():
    assert filter_integers([1, 1, 'a', 1]) == [1, 1, 1]


def test_r1_nao_modifica_lista_de_entrada():
    entrada = [1, 'a', 2.0, 3]
    copia = list(entrada)
    filter_integers(entrada)
    assert entrada == copia


def test_r1_retorna_nova_lista_e_nao_a_original():
    entrada = [1, 2, 3]
    resultado = filter_integers(entrada)
    assert resultado == entrada
    assert resultado is not entrada


def test_r1_retorna_tipo_list():
    assert isinstance(filter_integers([1, 'a']), list)


# --- Valores-limite e casos de bool (bool é subclasse de int em Python) ---

def test_r1_bool_true_e_aceito_como_inteiro():
    # isinstance(True, int) é True; o código atual mantém booleanos
    assert filter_integers([True, 1]) == [True, 1]


def test_r1_bool_false_e_aceito_como_inteiro():
    assert filter_integers([False, 0]) == [False, 0]


def test_r1_bool_nao_e_distinguido_de_inteiro_em_resultado():
    resultado = filter_integers([True, False])
    assert resultado == [True, False]
    assert all(isinstance(x, int) for x in resultado)


def test_r1_zero_e_mantido():
    assert filter_integers([0]) == [0]


def test_r1_inteiros_negativos_sao_mantidos():
    assert filter_integers([-1, -100, 0, 7]) == [-1, -100, 0, 7]


def test_r1_inteiro_muito_grande_e_mantido():
    grande = 10 ** 30
    assert filter_integers([grande, 'a']) == [grande]


def test_r1_float_com_valor_inteiro_e_descartado():
    # 5.0 é float, não int: deve ser descartado
    assert filter_integers([5.0, 5]) == [5]


def test_r1_float_nan_e_infinito_sao_descartados():
    assert filter_integers([float('nan'), float('inf'), 2]) == [2]


def test_r1_complex_e_descartado():
    assert filter_integers([1j, 4]) == [4]


def test_r1_string_numerica_e_descartada():
    assert filter_integers(['1', '42', 3]) == [3]


# --- Entradas inválidas / tipos de contêiner e não numéricos ---

def test_r1_none_dentro_da_lista_e_descartado():
    assert filter_integers([None, 1]) == [1]


def test_r1_tuplas_e_sets_dentro_da_lista_sao_descartados():
    assert filter_integers([(1, 2), {3}, frozenset([4]), 5]) == [5]


def test_r1_bytes_sao_descartados():
    assert filter_integers([b'1', bytearray(b'2'), 3]) == [3]


def test_r1_objeto_customizado_nao_inteiro_e_descartado():
    class NaoInt:
        pass

    obj = NaoInt()
    assert filter_integers([obj, 7]) == [7]


def test_r1_subclasse_de_int_e_mantida():
    class MeuInt(int):
        pass

    valor = MeuInt(9)
    resultado = filter_integers([valor, 'x'])
    assert resultado == [9]
    assert isinstance(resultado[0], MeuInt)


def test_r1_tupla_como_entrada_levanta_erro_ou_itera_normalmente():
    # Comportamento atual: a função itera sobre qualquer iterável
    assert filter_integers((1, 'a', 2)) == [1, 2]


def test_r1_string_como_entrada_itera_caracteres():
    # Comportamento atual: cada caractere é avaliado; nenhum é int
    assert filter_integers('abc') == []


def test_r1_entrada_nao_iteravel_levanta_typeerror():
    with pytest.raises(TypeError):
        filter_integers(42)


def test_r1_entrada_none_levanta_typeerror():
    with pytest.raises(TypeError):
        filter_integers(None)


def test_r1_lista_aninhada_nao_e_achatada():
    assert filter_integers([[1, 2], 3]) == [3]
