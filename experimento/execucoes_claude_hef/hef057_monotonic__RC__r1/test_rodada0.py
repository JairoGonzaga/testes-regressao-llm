import pytest
from alvo import monotonic


# R1 — Exemplos da docstring

def test_r1_docstring_crescente_retorna_true():
    assert monotonic([1, 2, 4, 20]) is True


def test_r1_docstring_nao_monotonica_retorna_false():
    assert monotonic([1, 20, 4, 10]) is False


def test_r1_docstring_decrescente_retorna_true():
    assert monotonic([4, 1, 0, -10]) is True


# R1 — Caminho: l == sorted(l) (ramo crescente da primeira condição)

def test_r1_crescente_estrito_retorna_true():
    assert monotonic([1, 2, 3, 4, 5]) is True


def test_r1_crescente_com_repetidos_retorna_true():
    assert monotonic([1, 1, 2, 2, 3]) is True


# R1 — Caminho: l == sorted(l, reverse=True) (ramo decrescente da segunda condição)

def test_r1_decrescente_estrito_retorna_true():
    assert monotonic([5, 4, 3, 2, 1]) is True


def test_r1_decrescente_com_repetidos_retorna_true():
    assert monotonic([3, 3, 2, 2, 1]) is True


# R1 — Caminho: nenhuma condição satisfeita -> return False

def test_r1_oscilante_retorna_false():
    assert monotonic([1, 3, 2]) is False


def test_r1_pico_no_meio_retorna_false():
    assert monotonic([1, 5, 2, 6]) is False


def test_r1_vale_no_meio_retorna_false():
    assert monotonic([5, 1, 4]) is False


# R1 — Valores-limite de tamanho

def test_r1_lista_vazia_retorna_true():
    # sorted([]) == [] satisfaz a primeira condição
    assert monotonic([]) is True


def test_r1_um_elemento_retorna_true():
    assert monotonic([42]) is True


def test_r1_dois_elementos_crescentes_retorna_true():
    assert monotonic([1, 2]) is True


def test_r1_dois_elementos_decrescentes_retorna_true():
    assert monotonic([2, 1]) is True


def test_r1_dois_elementos_iguais_retorna_true():
    assert monotonic([7, 7]) is True


def test_r1_todos_iguais_retorna_true():
    assert monotonic([4, 4, 4, 4]) is True


# R1 — Fronteira entre crescente e não monotônica (um elemento fora de ordem)

def test_r1_ultimo_elemento_quebra_crescente_retorna_false():
    assert monotonic([1, 2, 3, 2]) is False


def test_r1_ultimo_elemento_quebra_decrescente_retorna_false():
    assert monotonic([3, 2, 1, 2]) is False


def test_r1_primeiro_elemento_quebra_crescente_retorna_false():
    assert monotonic([5, 1, 2, 3]) is False


# R1 — Valores negativos, zero e float

def test_r1_negativos_crescentes_retorna_true():
    assert monotonic([-10, -5, -1, 0]) is True


def test_r1_negativos_decrescentes_retorna_true():
    assert monotonic([0, -1, -5, -10]) is True


def test_r1_zero_no_meio_nao_monotonica_retorna_false():
    assert monotonic([-1, 0, -2]) is False


def test_r1_floats_crescentes_retorna_true():
    assert monotonic([0.1, 0.5, 1.25]) is True


def test_r1_floats_nao_monotonicos_retorna_false():
    assert monotonic([0.1, 0.5, 0.2]) is False


# R1 — Tipos de elementos mistos e entradas inválidas

def test_r1_inteiros_e_floats_misturados_crescentes_retorna_true():
    assert monotonic([1, 1.5, 2, 3.0]) is True


def test_r1_strings_crescentes_retorna_true():
    assert monotonic(["a", "b", "c"]) is True


def test_r1_strings_nao_monotonicas_retorna_false():
    assert monotonic(["a", "c", "b"]) is False


def test_r1_tipos_incomparaveis_levanta_typeerror():
    # sorted() com elementos de tipos não comparáveis lança TypeError
    with pytest.raises(TypeError):
        monotonic([1, "a", 2])


def test_r1_none_na_lista_levanta_typeerror():
    with pytest.raises(TypeError):
        monotonic([1, None, 2])


def test_r1_entrada_nao_iteravel_levanta_typeerror():
    # sorted(5) lança TypeError (não é iterável)
    with pytest.raises(TypeError):
        monotonic(5)


def test_r1_none_como_entrada_levanta_typeerror():
    with pytest.raises(TypeError):
        monotonic(None)


def test_r1_tupla_crescente_retorna_false():
    # tupla != lista: sorted(l) devolve lista, a comparação com tupla é False
    assert monotonic((1, 2, 3)) is False


def test_r1_tupla_decrescente_retorna_false():
    assert monotonic((3, 2, 1)) is False


def test_r1_tupla_vazia_retorna_false():
    # () != [] -> comparação falsa em ambas as condições
    assert monotonic(()) is False


def test_r1_string_como_entrada_retorna_false():
    # "abc" != ["a", "b", "c"]; a comparação não lança erro
    assert monotonic("abc") is False
