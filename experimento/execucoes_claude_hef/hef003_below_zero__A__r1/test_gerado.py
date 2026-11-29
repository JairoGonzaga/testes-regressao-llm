import pytest
from alvo import below_zero


# R1 — Saldo inicial zero; retorna True se, em algum ponto, o saldo ficar abaixo de zero,
# caso contrário False.


def test_r1_exemplo_docstring_sem_saldo_negativo():
    # Exemplo da docstring: [1, 2, 3] nunca leva o saldo abaixo de zero
    assert below_zero([1, 2, 3]) is False


def test_r1_exemplo_docstring_com_saldo_negativo():
    # Exemplo da docstring: saldo 1, 3, -1 (abaixo de zero) -> True
    assert below_zero([1, 2, -4, 5]) is True


def test_r1_lista_vazia_retorna_false():
    # Saldo inicial é zero e nenhuma operação é feita: não fica abaixo de zero
    assert below_zero([]) is False


def test_r1_saldo_exatamente_zero_nao_e_abaixo_de_zero():
    # Fronteira: saldo chega exatamente a zero, o que não é "abaixo de zero"
    assert below_zero([5, -5]) is False


def test_r1_primeira_operacao_negativa_leva_a_saldo_abaixo_de_zero():
    # Fronteira: saldo inicial é zero, qualquer retirada imediata deixa o saldo negativo
    assert below_zero([-1]) is True


def test_r1_saldo_fica_abaixo_de_zero_no_meio_da_sequencia_e_recupera():
    # O saldo cai abaixo de zero em algum ponto; o resultado deve ser True
    # mesmo que depois a conta volte a ficar positiva
    assert below_zero([1, -2, 10]) is True


def test_r1_saldo_nunca_abaixo_de_zero_com_depositos_e_retiradas_parciais():
    # Saldo: 10, 4, 9, 0 -> nunca fica abaixo de zero
    assert below_zero([10, -6, 5, -9]) is False


def test_r1_retorno_e_booleano_real_true():
    resultado = below_zero([0, -1])
    assert isinstance(resultado, bool)
    assert resultado is True


def test_r1_retorno_e_booleano_real_false():
    resultado = below_zero([0, 1])
    assert isinstance(resultado, bool)
    assert resultado is False


def test_r1_depositos_zero_nao_alteram_saldo():
    # Operação de valor zero não altera o saldo, que permanece em zero (não abaixo)
    assert below_zero([0, 0, 0]) is False
