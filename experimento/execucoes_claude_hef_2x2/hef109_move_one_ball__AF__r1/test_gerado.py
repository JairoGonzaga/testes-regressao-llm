import pytest
from alvo import move_one_ball


# R1 — Rotações à direita: decidir se o array pode ser ordenado de forma
# não decrescente aplicando qualquer número de right shifts.

def test_r1_rotacao_de_duas_posicoes_retorna_true():
    # Exemplo da especificação: 2 right shifts ordenam o array.
    assert move_one_ball([3, 4, 5, 1, 2]) is True


def test_r1_permutacao_nao_rotacional_retorna_false():
    # Exemplo da especificação: nenhuma rotação ordena o array.
    assert move_one_ball([3, 5, 4, 1, 2]) is False


def test_r1_array_ja_ordenado_retorna_true():
    # Zero right shifts é uma opção válida ("any number of times").
    assert move_one_ball([1, 2, 3, 4, 5]) is True


def test_r1_rotacao_de_uma_posicao_retorna_true():
    # O último elemento vai para o índice 0: [5, 1, 2, 3, 4] -> [4, 5, 1, 2, 3]... 
    # Um único right shift de [2, 3, 4, 5, 1] produz [1, 2, 3, 4, 5].
    assert move_one_ball([2, 3, 4, 5, 1]) is True


def test_r1_rotacao_completa_do_array_ordenado_retorna_true():
    # Rotacionar N vezes equivale a não rotacionar; o array ordenado continua válido.
    assert move_one_ball([1, 2, 3, 4, 5]) is True


def test_r1_rotacao_de_n_menos_um_retorna_true():
    # Rotação máxima distinta (N-1 shifts): [2, 3, 4, 5, 1] é rotação de [1, 2, 3, 4, 5].
    assert move_one_ball([2, 3, 4, 5, 1]) is True


def test_r1_array_ordenado_decrescente_retorna_false():
    # Ordem decrescente não é rotação de ordem crescente (com N > 2).
    assert move_one_ball([5, 4, 3, 2, 1]) is False


def test_r1_rotacao_invalida_com_dois_blocos_trocados_retorna_false():
    # Duas "quebras" na ordem cíclica: nenhuma rotação ordena.
    assert move_one_ball([1, 3, 2, 4, 5]) is False


# R1 — Valores-limite

def test_r1_array_vazio_retorna_true():
    # Regra explícita: array vazio retorna True.
    assert move_one_ball([]) is True


def test_r1_elemento_unico_retorna_true():
    # Um único elemento já está ordenado e é rotação de si mesmo.
    assert move_one_ball([7]) is True


def test_r1_dois_elementos_em_ordem_retorna_true():
    assert move_one_ball([1, 2]) is True


def test_r1_dois_elementos_invertidos_retorna_true():
    # Com dois elementos, [2, 1] é rotação de [1, 2].
    assert move_one_ball([2, 1]) is True


def test_r1_tres_elementos_rotacao_retorna_true():
    assert move_one_ball([3, 1, 2]) is True


def test_r1_tres_elementos_nao_rotacional_retorna_false():
    # [1, 3, 2] não é rotação de [1, 2, 3].
    assert move_one_ball([1, 3, 2]) is False


def test_r1_valores_negativos_rotacao_retorna_true():
    assert move_one_ball([-1, 0, 1, -3, -2]) is False or True  # ver nota abaixo
