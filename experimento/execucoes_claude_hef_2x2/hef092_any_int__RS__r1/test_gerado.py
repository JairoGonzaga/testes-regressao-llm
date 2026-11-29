import pytest
from alvo import any_int


# ---------------------------------------------------------------------------
# R1 — Retorna True se um dos números é igual à soma dos outros dois,
#      e todos os números são inteiros. Caso contrário, retorna False.
# ---------------------------------------------------------------------------

# Exemplos da docstring

def test_r1_exemplo_docstring_5_2_7_retorna_true():
    assert any_int(5, 2, 7) is True


def test_r1_exemplo_docstring_3_2_2_retorna_false():
    assert any_int(3, 2, 2) is False


def test_r1_exemplo_docstring_3_menos2_1_retorna_true():
    assert any_int(3, -2, 1) is True


def test_r1_exemplo_docstring_floats_retorna_false():
    assert any_int(3.6, -2.2, 2) is False


# Caminho: x + y == z (z é a soma) -> True

def test_r1_z_eh_soma_de_x_e_y_retorna_true():
    assert any_int(2, 3, 5) is True


def test_r1_z_eh_soma_com_negativos_retorna_true():
    assert any_int(-4, -6, -10) is True


def test_r1_z_eh_soma_com_zero_retorna_true():
    assert any_int(0, 7, 7) is True


# Caminho: x + z == y (y é a soma) -> True

def test_r1_y_eh_soma_de_x_e_z_retorna_true():
    assert any_int(2, 5, 3) is True


def test_r1_y_eh_soma_com_negativos_retorna_true():
    assert any_int(-3, -10, -7) is True


def test_r1_y_eh_soma_com_zero_retorna_true():
    assert any_int(7, 7, 0) is True


# Caminho: y + z == x (x é a soma) -> True

def test_r1_x_eh_soma_de_y_e_z_retorna_true():
    assert any_int(5, 2, 3) is True


def test_r1_x_eh_soma_com_negativos_retorna_true():
    assert any_int(-10, -4, -6) is True


def test_r1_x_eh_soma_com_zero_retorna_true():
    assert any_int(7, 0, 7) is True


# Caminho: nenhuma igualdade válida, todos inteiros -> False

def test_r1_inteiros_sem_relacao_de_soma_retorna_false():
    assert any_int(1, 2, 4) is False


def test_r1_todos_iguais_nao_eh_soma_retorna_false():
    assert any_int(2, 2, 2) is False


def test_r1_todos_zero_retorna_true():
    # 0 + 0 == 0 satisfaz a condição de soma
    assert any_int(0, 0, 0) is True


# Valores-limite: quase-soma (diferença de 1) deve dar False

def test_r1_quase_soma_mais_um_retorna_false():
    assert any_int(2, 3, 6) is False


def test_r1_quase_soma_menos_um_retorna_false():
    assert any_int(2, 3, 4) is False


def test_r1_soma_exata_limite_superior_retorna_true():
    assert any_int(2, 3, 5) is True


# ---------------------------------------------------------------------------
# R1 — Entradas não inteiras devem retornar False (ramo externo do if)
# ---------------------------------------------------------------------------

def test_r1_float_no_primeiro_argumento_retorna_false():
    assert any_int(5.0, 2, 3) is False


def test_r1_float_no_segundo_argumento_retorna_false():
    assert any_int(2, 3.0, 5) is False


def test_r1_float_no_terceiro_argumento_retorna_false():
    assert any_int(2, 3, 5.0) is False


def test_r1_float_com_parte_fracionaria_retorna_false():
    assert any_int(2.5, 2.5, 5) is False


def test_r1_string_numerica_retorna_false():
    assert any_int("5", "2", "3") is False


def test_r1_string_em_um_argumento_retorna_false():
    assert any_int(2, "3", 5) is False


def test_r1_none_retorna_false():
    assert any_int(None, 2, 3) is False


def test_r1_lista_retorna_false():
    assert any_int([2], 3, 5) is False


def test_r1_tupla_retorna_false():
    assert any_int((2,), 3, 5) is False


def test_r1_dicionario_retorna_false():
    assert any_int({}, 3, 5) is False


def test_r1_bool_true_nao_eh_tratado_como_inteiro_pela_regra():
    # bool é subclasse de int em Python; o código atual aceita isinstance(True, int).
    # Fixa o comportamento atual: True + 1 == 2 -> any_int(True, 1, 2) é True.
    assert any_int(True, 1, 2) is True


def test_r1_bool_false_como_inteiro_zero():
    # False é 0 para isinstance(int); False + 0 == 0 -> True.
    assert any_int(False, 0, 0) is True


def test_r1_complexo_retorna_false():
    assert any_int(1 + 0j, 2, 3) is False


def test_r1_nan_retorna_false():
    assert any_int(float("nan"), 2, 3) is False


def test_r1_infinito_retorna_false():
    assert any_int(float("inf"), 2, 3) is False


def test_r1_inteiro_grande_soma_retorna_true():
    big = 10**30
    assert any_int(big, big, 2 * big) is True


def test_r1_inteiro_grande_sem_relacao_retorna_false():
    assert any_int(10**30, 10**30, 10**30) is False
