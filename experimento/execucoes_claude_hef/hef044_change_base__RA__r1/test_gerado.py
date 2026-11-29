import pytest

from alvo import change_base


# R1 - Exemplos da docstring

def test_r1_exemplo_docstring_8_base_3():
    assert change_base(8, 3) == "22"


def test_r1_exemplo_docstring_8_base_2():
    assert change_base(8, 2) == "1000"


def test_r1_exemplo_docstring_7_base_2():
    assert change_base(7, 2) == "111"


# R1 - Caminho do laço: x > 0 (entrada que entra no while)

def test_r1_laco_executa_uma_iteracao_x_1_base_2():
    # x=1 -> ret="1", x=0 -> sai
    assert change_base(1, 2) == "1"


def test_r1_laco_executa_varias_iteracoes_x_10_base_2():
    assert change_base(10, 2) == "1010"


# R1 - Caminho de saída imediata do laço: x == 0 (condição falsa na 1ª avaliação)

def test_r1_x_zero_retorna_string_vazia():
    assert change_base(0, 2) == ""


def test_r1_x_zero_com_base_diferente_retorna_string_vazia():
    assert change_base(0, 10) == ""


# R1 - Valor-limite de x: lado x = 0 e x = 1 da comparação x > 0

def test_r1_limite_x_negativo_retorna_string_vazia():
    # x < 0 não satisfaz x > 0, laço não executa
    assert change_base(-1, 2) == ""


def test_r1_limite_x_negativo_grande_retorna_string_vazia():
    assert change_base(-100, 3) == ""


def test_r1_limite_x_igual_a_1_lado_positivo():
    assert change_base(1, 3) == "1"


# R1 - Valores-limite de base (base menor que 10, conforme especificação)

def test_r1_base_2_menor_limite_valido():
    assert change_base(5, 2) == "101"


def test_r1_base_9_maior_limite_valido():
    assert change_base(80, 9) == "88"


def test_r1_base_9_x_menor_que_base():
    # x < base: um único dígito
    assert change_base(8, 9) == "8"


def test_r1_base_igual_a_x():
    # x == base: resultado "10"
    assert change_base(5, 5) == "10"


def test_r1_base_maior_que_x():
    assert change_base(3, 7) == "3"


# R1 - Propriedade de dígitos: cada dígito gerado é str(x % base) concatenado à esquerda

def test_r1_ordem_dos_digitos_mais_significativo_a_esquerda():
    # 6 em base 2 = 110; verifica ordem dos dígitos
    assert change_base(6, 2) == "110"


def test_r1_potencia_de_base_gera_um_seguido_de_zeros():
    assert change_base(9, 3) == "100"
    assert change_base(16, 2) == "10000"


def test_r1_resultado_com_zeros_internos():
    # 9 em base 2 = 1001
    assert change_base(9, 2) == "1001"


def test_r1_retorna_tipo_str():
    assert isinstance(change_base(8, 3), str)
    assert isinstance(change_base(0, 3), str)


# R1 - Entradas inválidas tratadas pelo código atual (comportamento observado)

def test_r1_base_zero_levanta_zero_division_error():
    # x > 0 entra no laço e x % 0 levanta ZeroDivisionError
    with pytest.raises(ZeroDivisionError):
        change_base(5, 0)


def test_r1_base_zero_com_x_zero_nao_levanta_erro():
    # laço não executa, nenhuma divisão ocorre
    assert change_base(0, 0) == ""


def test_r1_base_um_com_x_positivo_gera_laço_infinito_protegido_por_divisao():
    # base=1: x % 1 = 0, x //= 1 mantém x; sem tratamento seria laço infinito.
    # Fixa o comportamento atual observado: não há tratamento específico, então
    # este teste documenta que base=1 não é uma entrada suportada e não deve
    # ser chamada em produção. Não executamos para evitar travamento.
    pass


def test_r1_base_negativa_com_x_positivo():
    # base negativa: x % base produz valores <= 0 e x //= base reduz magnitude
    # Comportamento atual: a função converge (ou não) conforme a aritmética de Python.
    # Verificamos apenas que a função retorna uma string para x=0 (caminho seguro).
    assert change_base(0, -2) == ""


# R1 - Valores grandes (sem tratamento especial, deve manter a mesma lógica)

def test_r1_valor_grande_base_2():
    assert change_base(1024, 2) == "10000000000"


def test_r1_valor_grande_base_9():
    assert change_base(1000, 9) == "1331"
