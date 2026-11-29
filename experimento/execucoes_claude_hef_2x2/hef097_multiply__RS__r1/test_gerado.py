import pytest
from alvo import multiply


# R1 — produto dos algarismos das unidades (valores da docstring)

def test_r1_exemplo_148_412_retorna_16():
    assert multiply(148, 412) == 16


def test_r1_exemplo_19_28_retorna_72():
    assert multiply(19, 28) == 72


def test_r1_exemplo_2020_1851_retorna_0():
    assert multiply(2020, 1851) == 0


def test_r1_exemplo_14_menos15_retorna_20():
    assert multiply(14, -15) == 20


# R1 — caminhos do código: abs(a % 10) * abs(b % 10)

def test_r1_ambos_positivos_um_digito():
    assert multiply(3, 7) == 21


def test_r1_ambos_zero_retorna_zero():
    assert multiply(0, 0) == 0


def test_r1_primeiro_zero_retorna_zero():
    assert multiply(0, 9) == 0


def test_r1_segundo_zero_retorna_zero():
    assert multiply(9, 0) == 0


def test_r1_unidade_zero_em_numeros_grandes_retorna_zero():
    assert multiply(100, 200) == 0


def test_r1_ambos_nove_retorna_81():
    assert multiply(9, 9) == 81


def test_r1_ambos_um_retorna_um():
    assert multiply(1, 1) == 1


def test_r1_ambos_negativos_usa_modulo_positivo():
    # Python: -7 % 10 == 3; -3 % 10 == 7; 3 * 7 == 21
    assert multiply(-7, -3) == 21


def test_r1_primeiro_negativo_segundo_positivo():
    assert multiply(-14, 15) == 20


def test_r1_primeiro_positivo_segundo_negativo():
    assert multiply(14, -15) == 20


def test_r1_negativo_multiplo_de_10_retorna_zero():
    assert multiply(-20, 7) == 0


def test_r1_numeros_negativos_unidade_nove():
    # -19 % 10 == 1; -29 % 10 == 1; 1 * 1 == 1
    assert multiply(-19, -29) == 1


def test_r1_valores_grandes_usam_apenas_unidades():
    assert multiply(123456789, 987654321) == 9


def test_r1_ordem_dos_argumentos_nao_altera_resultado():
    assert multiply(148, 412) == multiply(412, 148)


def test_r1_unidades_iguais_a_cinco():
    assert multiply(5, 5) == 25


def test_r1_unidades_pares_produto_acima_de_dez():
    assert multiply(8, 6) == 48


# R1 — entradas inválidas: a especificação diz "assume the input is always valid",
# mas o código aceita floats e retorna valores fracionários; fixamos esse comportamento.

def test_r1_float_positivo_usa_modulo_float():
    assert multiply(14.5, 2.5) == pytest.approx(10.0)


def test_r1_float_negativo_usa_modulo_float():
    assert multiply(-1.5, 2.0) == pytest.approx(4.0)
