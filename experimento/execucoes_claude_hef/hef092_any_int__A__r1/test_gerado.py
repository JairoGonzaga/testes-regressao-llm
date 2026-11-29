import pytest
from alvo import any_int


# R1 — Retorna True se um dos números for igual à soma dos outros dois
# e todos os números forem inteiros. Retorna False nos demais casos.

# --- Exemplos da docstring ---

def test_r1_exemplo_soma_direta_true():
    # any_int(5, 2, 7) ➞ True  (7 = 5 + 2)
    assert any_int(5, 2, 7) is True


def test_r1_exemplo_sem_relacao_false():
    # any_int(3, 2, 2) ➞ False
    assert any_int(3, 2, 2) is False


def test_r1_exemplo_com_negativo_true():
    # any_int(3, -2, 1) ➞ True  (1 = 3 + (-2))
    assert any_int(3, -2, 1) is True


def test_r1_exemplo_com_nao_inteiro_false():
    # any_int(3.6, -2.2, 2) ➞ False  (entradas não inteiras)
    assert any_int(3.6, -2.2, 2) is False


# --- Igualdade com a soma nas três posições ---

def test_r1_soma_no_primeiro_argumento_true():
    # x = y + z
    assert any_int(7, 2, 5) is True


def test_r1_soma_no_segundo_argumento_true():
    # y = x + z
    assert any_int(2, 7, 5) is True


def test_r1_soma_no_terceiro_argumento_true():
    # z = x + y
    assert any_int(2, 5, 7) is True


# --- Casos em que nenhum número é soma dos outros dois ---

def test_r1_nenhuma_relacao_false():
    assert any_int(1, 2, 4) is False


def test_r1_todos_iguais_false():
    # 2 != 2 + 2
    assert any_int(2, 2, 2) is False


# --- Valores-limite ---

def test_r1_zeros_true():
    # 0 = 0 + 0
    assert any_int(0, 0, 0) is True


def test_r1_zero_como_soma_de_inteiros_opostos_true():
    # 0 = 5 + (-5)
    assert any_int(0, 5, -5) is True


def test_r1_negativos_true():
    # -5 = -2 + (-3)
    assert any_int(-5, -2, -3) is True


def test_r1_negativos_sem_relacao_false():
    assert any_int(-1, -2, -3) is False


def test_r1_inteiros_grandes_true():
    assert any_int(10**12, 10**12 - 1, 1) is True


def test_r1_inteiros_grandes_false():
    assert any_int(10**12, 10**12, 1) is False


# --- Condição de "todos inteiros": entradas não inteiras devem resultar em False ---

def test_r1_float_que_satisfaz_soma_mas_nao_e_inteiro_false():
    # 3.0 é numericamente igual a inteiro, porém a regra exige que os números
    # sejam inteiros; aqui o argumento é float, portanto False.
    assert any_int(3.0, 1, 2) is False


def test_r1_float_no_primeiro_argumento_false():
    assert any_int(2.5, 1.5, 4) is False


def test_r1_float_no_segundo_argumento_false():
    assert any_int(1, 2.5, 3.5) is False


def test_r1_float_no_terceiro_argumento_false():
    assert any_int(1, 2, 3.0) is False


def test_r1_uma_entrada_nao_inteira_com_relacao_valida_false():
    # 0.5 + 0.5 = 1, mas 0.5 não é inteiro
    assert any_int(1, 0.5, 0.5) is False


@pytest.mark.parametrize("args", [
    (1.0, 2, 3),
    (1, 2.0, 3),
    (1, 2, 3.0),
    (-2.2, 3.6, 1.4),
])
def test_r1_qualquer_nao_inteiro_resulta_false(args):
    assert any_int(*args) is False


# --- Tipo do retorno ---

def test_r1_retorno_e_booleano_quando_verdadeiro():
    assert isinstance(any_int(5, 2, 7), bool)


def test_r1_retorno_e_booleano_quando_falso():
    assert isinstance(any_int(1, 2, 4), bool)
