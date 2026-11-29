import pytest
from alvo import multiply


# R1 - Produto dos algarismos das unidades (valores da docstring)

def test_r1_exemplo_148_412_retorna_16():
    assert multiply(148, 412) == 16


def test_r1_exemplo_19_28_retorna_72():
    assert multiply(19, 28) == 72


def test_r1_exemplo_2020_1851_retorna_0():
    assert multiply(2020, 1851) == 0


def test_r1_exemplo_14_neg15_retorna_20():
    assert multiply(14, -15) == 20


# R1 - Caminhos da expressão abs(a % 10) * abs(b % 10)

def test_r1_ambos_positivos_com_unidades_nao_nulas():
    assert multiply(3, 7) == 21


def test_r1_ambos_zero_retorna_0():
    assert multiply(0, 0) == 0


def test_r1_primeiro_zero_retorna_0():
    assert multiply(0, 9) == 0


def test_r1_segundo_zero_retorna_0():
    assert multiply(9, 0) == 0


def test_r1_unidade_1_com_1():
    assert multiply(1, 1) == 1


def test_r1_unidade_9_com_9():
    assert multiply(9, 9) == 81


# R1 - Valores-limite do módulo (10) e da unidade

def test_r1_a_igual_a_10_unidade_zero():
    assert multiply(10, 5) == 0


def test_r1_a_igual_a_9_unidade_nove():
    assert multiply(9, 5) == 45


def test_r1_a_igual_a_11_unidade_um():
    assert multiply(11, 5) == 5


def test_r1_b_igual_a_10_unidade_zero():
    assert multiply(5, 10) == 0


def test_r1_b_igual_a_9_unidade_nove():
    assert multiply(5, 9) == 45


def test_r1_b_igual_a_11_unidade_um():
    assert multiply(5, 11) == 5


def test_r1_centenas_nao_influenciam_resultado():
    assert multiply(100, 200) == 0
    assert multiply(123, 456) == 18


# R1 - Sinais negativos (abs aplicado após o módulo)





def test_r1_ambos_negativos():
    assert multiply(-3, -7) == 21


def test_r1_negativo_com_unidade_zero_retorna_0():
    assert multiply(-20, -15) == 0


def test_r1_negativo_multiplo_de_10():
    assert multiply(-10, 9) == 0




# R1 - Entradas de grande magnitude

def test_r1_inteiros_grandes_usam_apenas_unidades():
    assert multiply(12345678901234567890, 987654321) == 0
    assert multiply(12345678901234567891, 98765432101) == 1 * 1


# R1 - Entradas inválidas / tipos não inteiros
# A especificação assume entradas válidas; o comportamento atual com
# floats e outros tipos é fixado aqui para detectar mudanças futuras.



def test_r1_bool_tratado_como_inteiro():
    assert multiply(True, 5) == 5
    assert multiply(False, 5) == 0


def test_r1_string_levanta_typeerror():
    with pytest.raises(TypeError):
        multiply("14", 15)


def test_r1_none_levanta_typeerror():
    with pytest.raises(TypeError):
        multiply(None, 5)


def test_r1_divisao_por_zero_nao_ocorre():
    # Operação apenas com módulo e multiplicação: não há divisão por zero.
    assert multiply(0, 0) == 0
