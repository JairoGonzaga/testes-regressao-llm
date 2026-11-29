import pytest

from alvo import pairs_sum_to_zero


# R1 — Retorna True se existirem dois elementos distintos (posições diferentes)
# na lista cuja soma é zero; caso contrário, retorna False.


# --- Exemplos da docstring (R1) ---

def test_r1_exemplo_sem_par_com_zero():
    # Exemplo: [1, 3, 5, 0] — 0 sozinho não forma par com elemento distinto
    assert pairs_sum_to_zero([1, 3, 5, 0]) is False


def test_r1_exemplo_sem_par_com_duplicata_positiva():
    # Exemplo: [1, 3, -2, 1] — não há par distinto que some zero
    assert pairs_sum_to_zero([1, 3, -2, 1]) is False


def test_r1_exemplo_sem_par_todos_positivos():
    # Exemplo: [1, 2, 3, 7]
    assert pairs_sum_to_zero([1, 2, 3, 7]) is False


def test_r1_exemplo_com_par_que_soma_zero():
    # Exemplo: [2, 4, -5, 3, 5, 7] — 5 e -5 formam par distinto
    assert pairs_sum_to_zero([2, 4, -5, 3, 5, 7]) is True


def test_r1_exemplo_lista_unitaria():
    # Exemplo: [1] — um único elemento não forma par distinto
    assert pairs_sum_to_zero([1]) is False


# --- Casos derivados da regra R1 ---

def test_r1_par_simples_positivo_negativo():
    assert pairs_sum_to_zero([3, -3]) is True


def test_r1_par_no_inicio_e_no_fim():
    assert pairs_sum_to_zero([-7, 1, 2, 3, 7]) is True


def test_r1_lista_vazia_sem_par():
    # Lista vazia não possui dois elementos distintos
    assert pairs_sum_to_zero([]) is False


def test_r1_zero_repetido_nao_e_par_distinto():
    # Dois zeros são elementos distintos (posições diferentes) e somam zero
    assert pairs_sum_to_zero([0, 0]) is True


def test_r1_zero_unico_nao_forma_par():
    assert pairs_sum_to_zero([0]) is False


def test_r1_mesmo_valor_nao_negativo_nao_soma_zero():
    # Dois 5 somam 10, não zero, mesmo sendo valores iguais em posições distintas
    assert pairs_sum_to_zero([5, 5]) is False


def test_r1_elemento_nao_pareia_consigo_mesmo():
    # 4 + 4 = 8 != 0; e um único 0 não pode formar par consigo mesmo
    assert pairs_sum_to_zero([4, 0, 9]) is False


def test_r1_par_negativo_negativo_nao_soma_zero():
    assert pairs_sum_to_zero([-2, -2, -1]) is False


def test_r1_par_encontrado_entre_muitos_elementos():
    assert pairs_sum_to_zero([10, 20, 30, 40, -30, 50]) is True


def test_r1_retorno_e_booleano():
    assert isinstance(pairs_sum_to_zero([1, -1]), bool)
    assert isinstance(pairs_sum_to_zero([1, 2]), bool)
