"""Testes de regressão para count_nums (HumanEval/108).

Os valores esperados foram derivados do comportamento atual do código em produção.
Se algum teste falhar após uma mudança, significa que o comportamento mudou.
"""
import pytest

from alvo import count_nums


# ---------------------------------------------------------------------------
# R1 — Exemplos da docstring
# ---------------------------------------------------------------------------

def test_r1_lista_vazia_retorna_zero():
    assert count_nums([]) == 0


def test_r1_exemplo_com_negativo_e_positivos_retorna_um():
    assert count_nums([-1, 11, -11]) == 1


def test_r1_exemplo_todos_positivos_retorna_tamanho():
    assert count_nums([1, 1, 2]) == 3


# ---------------------------------------------------------------------------
# R1 — Caminho: digits_sum com n >= 0 (ramo `if n < 0` NÃO executado)
# ---------------------------------------------------------------------------

def test_r1_zero_tem_soma_zero_nao_conta():
    # soma = 0, não > 0
    assert count_nums([0]) == 0


def test_r1_zero_isolado_com_positivo():
    assert count_nums([0, 5]) == 1


def test_r1_um_digito_positivo_conta():
    assert count_nums([1]) == 1


def test_r1_multiplos_digitos_positivos_contam():
    assert count_nums([10, 20, 100]) == 3


def test_r1_soma_exatamente_um_conta():
    # fronteira inferior de "> 0": soma = 1
    assert count_nums([1, 10, 100]) == 3


def test_r1_soma_zero_com_digitos_nao_conta():
    # digitos 0 e 0 -> soma 0
    assert count_nums([100, 1000]) == 2  # 100 -> 1, 1000 -> 1


# ---------------------------------------------------------------------------
# R1 — Caminho: digits_sum com n < 0 (ramo `if n < 0` executado)
# ---------------------------------------------------------------------------

def test_r1_negativo_um_digito_nao_conta():
    # -1 -> primeiro dígito -1 -> soma -1, não > 0
    assert count_nums([-1]) == 0


def test_r1_negativo_zero_nao_e_negativo():
    # 0 não passa por "n < 0"
    assert count_nums([-0]) == 0


def test_r1_negativo_primeiro_digito_domina_soma():
    # -123 -> [-1, 2, 3] -> soma 4 > 0
    assert count_nums([-123]) == 1


def test_r1_negativo_soma_negativa_nao_conta():
    # -91 -> [-9, 1] -> soma -8, não > 0
    assert count_nums([-91]) == 0


def test_r1_negativo_soma_exatamente_zero_nao_conta():
    # -55 -> [-5, 5] -> soma 0
    assert count_nums([-55]) == 0


def test_r1_negativo_soma_um_conta():
    # -1 + 2 = 1 -> conta (fronteira > 0)
    assert count_nums([-12]) == 1


def test_r1_negativo_soma_menos_um_nao_conta():
    # -2 + 1 = -1 -> não conta (fronteira)
    assert count_nums([-21]) == 0


def test_r1_negativo_com_muitos_digitos_positivos():
    # -1234567 -> [-1,2,3,4,5,6,7] -> soma 26
    assert count_nums([-1234567]) == 1


def test_r1_negativo_grande_primeiro_digito_negativo_cancelado():
    # -9999 -> [-9,9,9,9] -> soma 18 > 0
    assert count_nums([-9999]) == 1


def test_r1_negativo_com_zeros_internos():
    # -1001 -> [-1,0,0,1] -> soma 0 -> não conta
    assert count_nums([-1001]) == 0


def test_r1_negativo_com_zeros_internos_soma_positiva():
    # -1002 -> [-1,0,0,2] -> soma 1 -> conta
    assert count_nums([-1002]) == 1


# ---------------------------------------------------------------------------
# R1 — Caminho: laço/list comprehension e filtro
# ---------------------------------------------------------------------------

def test_r1_lista_so_com_nao_contaveis_retorna_zero():
    assert count_nums([0, -1, -91, -55]) == 0


def test_r1_lista_mista_conta_apenas_somas_positivas():
    # 0 ->0 (não), -1 -> -1 (não), 12 -> 3 (sim), -12 -> 1 (sim), -21 -> -1 (não)
    assert count_nums([0, -1, 12, -12, -21]) == 2


def test_r1_mantem_contagem_com_repeticoes():
    assert count_nums([7, 7, 7]) == 3


def test_r1_elementos_repetidos_negativos():
    assert count_nums([-12, -12, -12]) == 3


def test_r1_ordem_nao_afeta_resultado():
    assert count_nums([-12, 1, 0]) == count_nums([0, 1, -12]) == 2


# ---------------------------------------------------------------------------
# R1 — Entradas de tipos/valores extremos tratadas pelo código atual
# ---------------------------------------------------------------------------

def test_r1_inteiro_grande_positivo():
    # 10**20 -> soma 1 -> conta
    assert count_nums([10**20]) == 1


def test_r1_inteiro_grande_negativo():
    # -(10**20) -> [-1, 0, ..., 0] -> soma -1 -> não conta
    assert count_nums([-(10**20)]) == 0


def test_r1_inteiro_grande_negativo_soma_positiva():
    # -(2 * 10**20) -> [-2, 0, ..., 0] -> soma -2 -> não conta
    # -(12 * 10**19) -> [-1, 2, 0...] -> soma 1 -> conta
    assert count_nums([-(12 * 10**19)]) == 1


def test_r1_tupla_como_entrada_iteravel():
    # o código itera sobre `arr`; tuplas funcionam
    assert count_nums((1, -12, 0)) == 2


def test_r1_iteravel_gerador():
    assert count_nums(x for x in [1, 2, -12]) == 3
