import pytest
from alvo import below_zero


# R1 — Saldo inicial é zero; retorna True se, em qualquer ponto, o saldo ficar abaixo de zero.

def test_r1_exemplo_docstring_sem_saldo_negativo():
    # Exemplo da docstring: depósitos apenas, saldo nunca fica abaixo de zero
    assert below_zero([1, 2, 3]) is False


def test_r1_exemplo_docstring_com_saldo_negativo():
    # Exemplo da docstring: 1 + 2 - 4 = -1 < 0 em algum ponto
    assert below_zero([1, 2, -4, 5]) is True


def test_r1_lista_vazia_retorna_false():
    # Sem operações, o saldo permanece zero (não está abaixo de zero)
    assert below_zero([]) is False


def test_r1_saldo_zero_nao_e_abaixo_de_zero():
    # Saldo chega exatamente a zero: não "fica abaixo de zero"
    assert below_zero([5, -5]) is False


def test_r1_primeira_operacao_saque_leva_a_negativo():
    # Saldo inicial zero; um saque de 1 já deixa o saldo em -1
    assert below_zero([-1]) is True


def test_r1_saldo_fica_negativo_no_meio_e_se_recupera():
    # Mesmo que o saldo volte a ficar positivo depois, a condição já ocorreu em algum ponto
    assert below_zero([3, -5, 10]) is True


def test_r1_saldo_negativo_apenas_no_final():
    # O último passo leva o saldo abaixo de zero
    assert below_zero([2, 3, -6]) is True


def test_r1_limite_um_abaixo_de_zero():
    # Fronteira: saldo exatamente -1 já deve retornar True
    assert below_zero([4, -5]) is True


def test_r1_limite_exatamente_zero_em_todos_os_pontos():
    # Fronteira: saldo oscila em zero sem nunca ficar negativo
    assert below_zero([1, -1, 2, -2, 3, -3]) is False


def test_r1_somente_depositos_grandes():
    # Apenas depósitos positivos: nunca abaixo de zero
    assert below_zero([100, 200, 300]) is False


def test_r1_saques_acumulados_levam_a_negativo():
    # Cada saque isolado seria coberto pelo saldo, mas a soma acumulada não
    assert below_zero([10, -3, -3, -3, -3]) is True
