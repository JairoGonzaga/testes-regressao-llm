import pytest
from alvo import next_smallest


# R1: retorna o 2º menor elemento distinto da lista; None se não existir


def test_r1_exemplo_docstring_ordenado():
    assert next_smallest([1, 2, 3, 4, 5]) == 2


def test_r1_exemplo_docstring_desordenado():
    assert next_smallest([5, 1, 4, 3, 2]) == 2


def test_r1_lista_vazia_retorna_none():
    assert next_smallest([]) is None


def test_r1_elementos_iguais_retorna_none():
    assert next_smallest([1, 1]) is None


# Caminho: len(lst) < 2 (verdadeiro) -> None


def test_r1_um_elemento_retorna_none():
    assert next_smallest([7]) is None


def test_r1_todos_iguais_muitos_elementos_retorna_none():
    assert next_smallest([3, 3, 3, 3]) is None


# Caminho: len(lst) < 2 (falso) -> lst[1]; limite exato de 2 elementos distintos


def test_r1_dois_elementos_distintos_limite_inferior():
    assert next_smallest([1, 2]) == 2


def test_r1_dois_elementos_distintos_ordem_invertida():
    assert next_smallest([2, 1]) == 1


def test_r1_limite_dois_distintos_com_duplicatas():
    # set reduz para [1, 2] -> len == 2 -> retorna 2
    assert next_smallest([1, 1, 2, 2]) == 2


# Deduplicação: o 2º menor é o 2º menor DISTINTO, não o 2º na posição ordenada


def test_r1_duplicata_do_menor_nao_conta_como_segundo():
    assert next_smallest([1, 1, 2]) == 2


def test_r1_duplicatas_multiplas_do_menor():
    assert next_smallest([2, 2, 2, 1, 1, 3]) == 2


def test_r1_menor_repetido_seguido_de_distinto():
    assert next_smallest([5, 5, 5, 4]) == 5


# Valores negativos, zero e ordenação numérica (não lexicográfica)


def test_r1_valores_negativos():
    assert next_smallest([-1, -5, -3]) == -3


def test_r1_zero_como_menor():
    assert next_smallest([0, 3, 1]) == 1


def test_r1_negativo_e_zero():
    assert next_smallest([0, -1]) == 0


def test_r1_ordenacao_numerica_nao_lexicografica():
    # lexicograficamente "10" < "9"; numericamente 9 < 10
    assert next_smallest([10, 9]) == 10
    assert next_smallest([100, 9, 10]) == 10


def test_r1_valores_grandes():
    assert next_smallest([10**12, 10**9, 10**15]) == 10**12


# Ordem de entrada não afeta o resultado


@pytest.mark.parametrize(
    "entrada",
    [
        [4, 2, 9, 1, 7],
        [1, 7, 9, 4, 2],
        [9, 7, 4, 2, 1],
        [2, 1, 7, 9, 4],
    ],
)
def test_r1_resultado_independe_da_ordem(entrada):
    assert next_smallest(entrada) == 2


# Tipos de entrada: a função usa sorted/set, aceita qualquer iterável de elementos comparáveis


def test_r1_tupla_como_entrada():
    assert next_smallest((5, 1, 4, 3, 2)) == 2


def test_r1_conjunto_como_entrada():
    assert next_smallest({5, 1, 4}) == 4


def test_r1_floats_como_entrada():
    assert next_smallest([1.5, 0.5, 2.0]) == 1.5


def test_r1_mistura_int_float_igualdade():
    # 1 e 1.0 são iguais para set -> deduplicados
    assert next_smallest([1, 1.0, 2]) == 2


# Entradas inválidas: comportamento atual é propagar a exceção nativa


def test_r1_none_como_entrada_levanta_typeerror():
    with pytest.raises(TypeError):
        next_smallest(None)


def test_r1_elementos_nao_comparaveis_levantam_typeerror():
    with pytest.raises(TypeError):
        next_smallest([1, "a", 2])


def test_r1_entrada_inteiro_levanta_typeerror():
    with pytest.raises(TypeError):
        next_smallest(5)


def test_r1_lista_de_listas_levanta_typeerror():
    with pytest.raises(TypeError):
        next_smallest([[1], [2]])
