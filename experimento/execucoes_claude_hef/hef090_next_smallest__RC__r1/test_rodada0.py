import pytest
from alvo import next_smallest


# ---------------------------------------------------------------------------
# R1 — Exemplos da docstring
# ---------------------------------------------------------------------------

def test_r1_exemplo_lista_crescente():
    assert next_smallest([1, 2, 3, 4, 5]) == 2


def test_r1_exemplo_lista_desordenada():
    assert next_smallest([5, 1, 4, 3, 2]) == 2


def test_r1_exemplo_lista_vazia_retorna_none():
    assert next_smallest([]) is None


def test_r1_exemplo_elementos_iguais_retorna_none():
    assert next_smallest([1, 1]) is None


# ---------------------------------------------------------------------------
# R2 — Caminho `len(lst) < 2` após deduplicação (retorno None)
# Cobre: lista vazia, um elemento, todos repetidos, limite exato de 2 distintos
# ---------------------------------------------------------------------------

def test_r2_lista_vazia_retorna_none():
    assert next_smallest([]) is None


def test_r2_um_elemento_retorna_none():
    assert next_smallest([7]) is None


def test_r2_um_elemento_negativo_retorna_none():
    assert next_smallest([-3]) is None


def test_r2_todos_elementos_iguais_retorna_none():
    assert next_smallest([4, 4, 4, 4]) is None


def test_r2_muitas_repeticoes_de_um_valor_retorna_none():
    assert next_smallest([0] * 100) is None


def test_r2_limite_dois_distintos_nao_retorna_none():
    # Limite superior do caminho None: exatamente 2 distintos -> não é None
    assert next_smallest([1, 2]) is not None


# ---------------------------------------------------------------------------
# R3 — Caminho `len(lst) >= 2` após deduplicação (retorna lst[1])
# Cobre: 2 distintos, 3+ distintos, ordenação, duplicatas
# ---------------------------------------------------------------------------

def test_r3_dois_distintos_retorna_o_maior():
    assert next_smallest([1, 2]) == 2


def test_r3_dois_distintos_invertidos_retorna_o_maior():
    assert next_smallest([2, 1]) == 2


def test_r3_dois_distintos_com_duplicatas():
    assert next_smallest([3, 3, 1, 1]) == 3


def test_r3_tres_distintos_retorna_segundo_menor():
    assert next_smallest([10, 20, 30]) == 20


def test_r3_ordenacao_desordenada_retorna_segundo_menor():
    assert next_smallest([9, 2, 7, 4, 1]) == 2


def test_r3_segundo_menor_com_duplicatas_do_menor():
    # Após deduplicação, o 2º menor distinto é 2, não 1
    assert next_smallest([1, 1, 1, 2, 3]) == 2


def test_r3_segundo_menor_com_duplicatas_do_segundo():
    assert next_smallest([5, 2, 2, 2, 8]) == 5


def test_r3_valores_negativos():
    assert next_smallest([-1, -5, -3]) == -3


def test_r3_mistura_negativos_e_positivos():
    assert next_smallest([0, -2, 5, -10]) == -2


def test_r3_zero_como_segundo_menor():
    assert next_smallest([-4, 0, 3]) == 0


def test_r3_zero_como_menor():
    assert next_smallest([0, 6, 2]) == 2


def test_r3_lista_longa_com_muitas_duplicatas():
    lst = [7, 3, 3, 9, 1, 1, 1, 8, 3, 9, 2]
    assert next_smallest(lst) == 2


def test_r3_valores_grandes():
    assert next_smallest([10**9, 10**6, 10**12]) == 10**9


def test_r3_ordem_original_nao_afeta_resultado():
    assert next_smallest([4, 1, 3, 2]) == next_smallest([1, 2, 3, 4]) == 2


# ---------------------------------------------------------------------------
# R4 — Comportamento de entrada: a função não altera a lista original
# (sorted(set(...)) cria novo objeto)
# ---------------------------------------------------------------------------

def test_r4_nao_modifica_lista_original():
    original = [5, 1, 4, 3, 2]
    copia = list(original)
    next_smallest(original)
    assert original == copia


def test_r4_nao_modifica_lista_com_duplicatas():
    original = [2, 2, 1, 1]
    copia = list(original)
    next_smallest(original)
    assert original == copia


# ---------------------------------------------------------------------------
# R5 — Tipos de entrada: comportamento com valores não inteiros (fixação do
# comportamento atual, já que o código aceita qualquer elemento comparável)
# ---------------------------------------------------------------------------

def test_r5_floats_retornam_segundo_menor():
    assert next_smallest([2.5, 1.5, 3.0]) == 2.5


def test_r5_mistura_int_e_float_equivalentes_sao_deduplicados():
    # 1 == 1.0, portanto o set os considera o mesmo elemento
    assert next_smallest([1, 1.0]) is None


def test_r5_strings_retornam_segundo_menor_lexicografico():
    assert next_smallest(["b", "a", "c"]) == "b"


def test_r5_tupla_como_entrada_funciona():
    assert next_smallest((9, 4, 6)) == 6


def test_r5_conjunto_como_entrada_funciona():
    assert next_smallest({3, 1, 2}) == 2


def test_r5_gerador_como_entrada_funciona():
    assert next_smallest(x for x in [3, 1, 2]) == 2


# ---------------------------------------------------------------------------
# R6 — Entradas inválidas: o código não valida tipos; fixa o comportamento
# atual (exceção propagada)
# ---------------------------------------------------------------------------

def test_r6_none_como_entrada_levanta_typeerror():
    with pytest.raises(TypeError):
        next_smallest(None)


def test_r6_inteiro_como_entrada_levanta_typeerror():
    with pytest.raises(TypeError):
        next_smallest(5)


def test_r6_tipos_misturados_nao_comparaveis_levanta_typeerror():
    with pytest.raises(TypeError):
        next_smallest([1, "a"])
