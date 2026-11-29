import pytest
from alvo import multiply


# R1 — Retorna o produto dos dígitos das unidades dos dois inteiros


def test_r1_exemplo_148_412_retorna_16():
    # 8 * 2 = 16
    assert multiply(148, 412) == 16


def test_r1_exemplo_19_28_retorna_72():
    # 9 * 8 = 72
    assert multiply(19, 28) == 72


def test_r1_exemplo_2020_1851_retorna_0():
    # 0 * 1 = 0
    assert multiply(2020, 1851) == 0


def test_r1_exemplo_14_negativo_15_retorna_20():
    # 4 * 5 = 20 (o sinal negativo do segundo operando não altera o dígito da unidade)
    assert multiply(14, -15) == 20


def test_r1_ambos_operandos_de_um_digito():
    # Casos com inteiros de um único dígito: a unidade é o próprio valor
    assert multiply(3, 7) == 21
    assert multiply(9, 9) == 81


def test_r1_zero_como_unidade_resulta_em_zero():
    # Unidade 0 em qualquer operando produz produto 0
    assert multiply(10, 25) == 0
    assert multiply(7, 30) == 0


def test_r1_zero_em_ambos_operandos():
    assert multiply(0, 0) == 0


def test_r1_unidade_zero_no_segundo_operando():
    assert multiply(45, 100) == 0


def test_r1_unidade_zero_no_primeiro_operando():
    assert multiply(100, 45) == 0


def test_r1_negativo_no_primeiro_operando_usa_unidade_absoluta():
    # Dígito da unidade de -14 é 4 (o sinal não é considerado)
    assert multiply(-14, 15) == 20


def test_r1_ambos_negativos_produto_positivo_dos_digitos():
    # Unidades 4 e 5, produto 20
    assert multiply(-14, -15) == 20


def test_r1_ambos_negativos_com_unidades_diferentes():
    # Unidades 8 e 2, produto 16
    assert multiply(-148, -412) == 16


def test_r1_resultado_considera_apenas_unidades_nao_o_produto_completo():
    # Produto completo seria 148*412, mas o resultado deve ser 8*2 = 16
    assert multiply(148, 412) != 148 * 412
    assert multiply(148, 412) == 16


def test_r1_numeros_grandes_usam_somente_unidade():
    # Unidades 3 e 9, produto 27
    assert multiply(123456783, 987654329) == 27
