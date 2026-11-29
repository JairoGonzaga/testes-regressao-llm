"""Testes de regressão para any_int.

Fixam o comportamento atual do código em produção. Qualquer mudança que
altere o resultado de algum destes casos deve fazer o teste falhar.
"""
import pytest

from alvo import any_int


# ---------------------------------------------------------------------------
# R1 — Retorna True se um dos números for igual à soma dos outros dois,
#      e todos forem inteiros. Retorna False nos demais casos.
# ---------------------------------------------------------------------------

# Exemplos oficiais da docstring
def test_r1_exemplo_docstring_true_5_2_7():
    assert any_int(5, 2, 7) is True


def test_r1_exemplo_docstring_false_3_2_2():
    assert any_int(3, 2, 2) is False


def test_r1_exemplo_docstring_true_3_neg2_1():
    assert any_int(3, -2, 1) is True


def test_r1_exemplo_docstring_false_floats():
    assert any_int(3.6, -2.2, 2) is False


# ---------------------------------------------------------------------------
# Caminho: ramo "x + y == z" (z é a soma)
# ---------------------------------------------------------------------------

def test_r1_caminho_z_soma_de_x_e_y_true():
    assert any_int(2, 3, 5) is True


def test_r1_caminho_z_soma_de_x_e_y_limite_valor_menos_um_false():
    # z um a menos que a soma
    assert any_int(2, 3, 4) is False


def test_r1_caminho_z_soma_de_x_e_y_limite_valor_mais_um_false():
    # z um a mais que a soma
    assert any_int(2, 3, 6) is False


# ---------------------------------------------------------------------------
# Caminho: ramo "x + z == y" (y é a soma)
# ---------------------------------------------------------------------------

def test_r1_caminho_y_soma_de_x_e_z_true():
    assert any_int(2, 5, 3) is True


def test_r1_caminho_y_soma_de_x_e_z_limite_menos_um_false():
    assert any_int(2, 4, 3) is False


def test_r1_caminho_y_soma_de_x_e_z_limite_mais_um_false():
    assert any_int(2, 6, 3) is False


# ---------------------------------------------------------------------------
# Caminho: ramo "y + z == x" (x é a soma)
# ---------------------------------------------------------------------------

def test_r1_caminho_x_soma_de_y_e_z_true():
    assert any_int(5, 2, 3) is True


def test_r1_caminho_x_soma_de_y_e_z_limite_menos_um_false():
    assert any_int(4, 2, 3) is False


def test_r1_caminho_x_soma_de_y_e_z_limite_mais_um_false():
    assert any_int(6, 2, 3) is False


# ---------------------------------------------------------------------------
# Caminho: nenhuma igualdade verdadeira (retorno False interno)
# ---------------------------------------------------------------------------

def test_r1_caminho_nenhuma_igualdade_false():
    assert any_int(1, 2, 10) is False


def test_r1_caminho_todos_iguais_false():
    # 2 + 2 != 2
    assert any_int(2, 2, 2) is False


def test_r1_caminho_zeros_true():
    # 0 + 0 == 0, portanto True
    assert any_int(0, 0, 0) is True


# ---------------------------------------------------------------------------
# Números negativos e combinações de sinais
# ---------------------------------------------------------------------------

def test_r1_negativos_soma_resulta_no_terceiro_true():
    # 3 + (-2) == 1
    assert any_int(3, -2, 1) is True




def test_r1_negativos_x_negativo_soma_true():
    # -5 == 2 + (-7)
    assert any_int(-5, 2, -7) is True


# ---------------------------------------------------------------------------
# R1 — Todos os números devem ser inteiros (isinstance(..., int))
# ---------------------------------------------------------------------------

def test_r1_entrada_float_inteiro_equivalente_false():
    # 2.0 é float; o código exige isinstance int
    assert any_int(2.0, 3.0, 5.0) is False


def test_r1_entrada_um_float_entre_inteiros_false():
    assert any_int(2, 3.0, 5) is False


def test_r1_entrada_float_no_terceiro_false():
    assert any_int(2, 3, 5.0) is False


def test_r1_entrada_float_nao_inteiro_false():
    assert any_int(3.6, -2.2, 2) is False


def test_r1_entrada_string_false():
    assert any_int("2", "3", "5") is False


def test_r1_entrada_string_em_um_argumento_false():
    assert any_int(2, "3", 5) is False


def test_r1_entrada_none_false():
    assert any_int(None, 2, 3) is False


def test_r1_entrada_lista_false():
    assert any_int([2], 3, 5) is False




def test_r1_entrada_bool_todos_false():
    assert any_int(True, True, True) is False


def test_r1_entrada_complex_false():
    assert any_int(1 + 0j, 2, 3) is False


def test_r1_entrada_nan_false():
    assert any_int(float("nan"), 2, 3) is False


def test_r1_entrada_infinito_false():
    assert any_int(float("inf"), 2, 3) is False


# ---------------------------------------------------------------------------
# Valores-limite grandes (inteiros arbitrários do Python)
# ---------------------------------------------------------------------------

def test_r1_inteiros_grandes_true():
    big = 10**30
    assert any_int(big, big, 2 * big) is True


def test_r1_inteiros_grandes_limite_false():
    big = 10**30
    assert any_int(big, big, 2 * big + 1) is False
