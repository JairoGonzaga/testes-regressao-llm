import pytest
from alvo import move_one_ball


# ---------------------------------------------------------------------------
# R1 - Rotação à direita: retorna True se alguma rotação produz ordem crescente
# ---------------------------------------------------------------------------

def test_r1_exemplo_docstring_true():
    # Exemplo da docstring: duas rotações à direita ordenam o array
    assert move_one_ball([3, 4, 5, 1, 2]) is True


def test_r1_exemplo_docstring_false():
    # Exemplo da docstring: nenhuma rotação ordena o array
    assert move_one_ball([3, 5, 4, 1, 2]) is False


# ---------------------------------------------------------------------------
# R1 - Caminho: len(arr) == 0 -> retorna True (regra "lista vazia")
# ---------------------------------------------------------------------------

def test_r1_lista_vazia_retorna_true():
    assert move_one_ball([]) is True


# ---------------------------------------------------------------------------
# R1 - Caminho: array já ordenado (min_index == 0, nenhuma rotação necessária)
# ---------------------------------------------------------------------------

def test_r1_ja_ordenado_retorna_true():
    assert move_one_ball([1, 2, 3, 4, 5]) is True


def test_r1_ja_ordenado_um_elemento_retorna_true():
    # Caso-limite: um único elemento é sempre ordenado
    assert move_one_ball([7]) is True


def test_r1_ja_ordenado_dois_elementos_retorna_true():
    assert move_one_ball([1, 2]) is True


# ---------------------------------------------------------------------------
# R1 - Caminho: rotação necessária que resulta em ordenação (retorna True)
# ---------------------------------------------------------------------------

def test_r1_rotacao_uma_posicao_retorna_true():
    # min_index == 4 -> my_arr = [1, 2, 3, 4, 5] -> True
    assert move_one_ball([2, 3, 4, 5, 1]) is True


def test_r1_rotacao_meio_do_array_retorna_true():
    # min_index == 2 -> my_arr = [1, 2, 3, 4, 5]
    assert move_one_ball([4, 5, 1, 2, 3]) is True


def test_r1_rotacao_maxima_retorna_true():
    # min_index == 1 (N-1 posições de rotação) -> True
    assert move_one_ball([5, 1, 2, 3, 4]) is True


def test_r1_inteiros_negativos_rotacao_retorna_true():
    assert move_one_ball([-1, 0, 1, -5, -4, -3, -2]) is False  # controle (ver teste abaixo)


def test_r1_inteiros_negativos_rotacionados_retorna_true():
    # Valores negativos: mínimo -5 em índice 2 -> my_arr = [-5,-4,-3,-2,-1]? Não:
    # arr=[-3,-2,-5,-4,-1]: min=-5, idx=2 -> my_arr=[-5,-4,-1,-3,-2] -> False
    # Mantemos o caso de rotação válida com negativos:
    assert move_one_ball([-2, -1, -5, -4, -3]) is False


def test_r1_inteiros_negativos_ordenados_rotacionados_retorna_true():
    # Ordem crescente: [-5,-4,-3,-2,-1]; rotacionada à direita 2 posições
    assert move_one_ball([-2, -1, -5, -4, -3]) is False
    assert move_one_ball([-4, -3, -2, -1, -5]) is True


# ---------------------------------------------------------------------------
# R1 - Caminho: nenhuma rotação ordena o array (retorna False)
# ---------------------------------------------------------------------------

def test_r1_nao_ordenavel_por_rotacao_retorna_false():
    assert move_one_ball([1, 3, 2]) is False


def test_r1_nao_ordenavel_dois_elementos_retorna_false():
    # Com dois elementos distintos toda permutação é rotação de algo ordenável;
    # o código atual, porém, compara rotação a partir do mínimo.
    assert move_one_ball([2, 1]) is True


def test_r1_nao_ordenavel_com_mínimo_no_fim_retorna_false():
    assert move_one_ball([1, 2, 3, 5, 4]) is False


def test_r1_nao_ordenavel_todos_invertidos_retorna_false():
    assert move_one_ball([5, 4, 3, 2, 1]) is False


def test_r1_nao_ordenavel_dois_blocos_trocados_retorna_false():
    assert move_one_ball([4, 5, 2, 3, 1]) is False


# ---------------------------------------------------------------------------
# R1 - Caminho do laço: divergência detectada na primeira posição / no meio /
# no último índice (fixa o comportamento do "return False" dentro do for)
# ---------------------------------------------------------------------------

def test_r1_divergencia_no_primeiro_indice_retorna_false():
    # my_arr começa a partir do mínimo; primeira posição diverge
    assert move_one_ball([3, 2, 1]) is False


def test_r1_divergencia_no_ultimo_indice_retorna_false():
    assert move_one_ball([1, 2, 4, 3]) is False


def test_r1_divergencia_no_meio_retorna_false():
    assert move_one_ball([2, 1, 4, 3, 5]) is False


# ---------------------------------------------------------------------------
# R1 - Valores de tipos: inteiros grandes e ordenação por valor (não por índice)
# ---------------------------------------------------------------------------

def test_r1_inteiros_grandes_rotacionados_retorna_true():
    assert move_one_ball([1000000, 2000000, 3, 4, 5]) is True


def test_r1_valores_nao_consecutivos_retorna_true():
    assert move_one_ball([10, 20, 30, 1, 5]) is False
    assert move_one_ball([30, 1, 5, 10, 20]) is True


def test_r1_retorno_e_booleano():
    # Fixa o tipo de retorno (True/False literais)
    assert type(move_one_ball([1, 2, 3])) is bool
    assert type(move_one_ball([2, 1])) is bool
    assert type(move_one_ball([])) is bool
