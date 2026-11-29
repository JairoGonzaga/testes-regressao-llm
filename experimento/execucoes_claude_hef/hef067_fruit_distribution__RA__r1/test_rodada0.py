import pytest
from alvo import fruit_distribution


# R1 — Exemplos da docstring

def test_r1_exemplo_5_maças_6_laranjas_total_19():
    assert fruit_distribution("5 apples and 6 oranges", 19) == 8


def test_r1_exemplo_0_maças_1_laranja_total_3():
    assert fruit_distribution("0 apples and 1 oranges", 3) == 2


def test_r1_exemplo_2_maças_3_laranjas_total_100():
    assert fruit_distribution("2 apples and 3 oranges", 100) == 95


def test_r1_exemplo_100_maças_1_laranja_total_120():
    assert fruit_distribution("100 apples and 1 oranges", 120) == 19


# R1 — Caminho em que nenhum token é dígito (laço nunca adiciona à lista)

def test_r1_sem_nenhum_numero_retorna_total():
    assert fruit_distribution("apples and oranges", 10) == 10


def test_r1_string_vazia_retorna_total():
    assert fruit_distribution("", 10) == 10


# R1 — Caminho com números em todos os tokens

def test_r1_apenas_numeros_na_string():
    assert fruit_distribution("3 4", 10) == 3


# R1 — Ramo `isdigit` verdadeiro/falso para tokens não numéricos ao redor de números

def test_r1_tokens_nao_numericos_sao_ignorados():
    assert fruit_distribution("foo 5 bar 6 baz", 20) == 9


# R1 — Valores-limite de total (n)

def test_r1_total_zero_com_frutas_resulta_negativo():
    assert fruit_distribution("1 apples and 1 oranges", 0) == -2


def test_r1_total_igual_a_soma_resulta_zero():
    assert fruit_distribution("5 apples and 6 oranges", 11) == 0


def test_r1_total_menor_que_soma_resulta_negativo():
    assert fruit_distribution("5 apples and 6 oranges", 10) == -1


def test_r1_total_negativo():
    assert fruit_distribution("1 apples and 1 oranges", -5) == -7


# R1 — Valores-limite de quantidades (zero e um)

def test_r1_quantidades_zero_resultam_no_proprio_total():
    assert fruit_distribution("0 apples and 0 oranges", 7) == 7


def test_r1_quantidade_um_subtrai_um():
    assert fruit_distribution("1 apples and 0 oranges", 1) == 0


# R1 — Entradas com números de múltiplos dígitos e zeros à esquerda

def test_r1_numero_com_zeros_a_esquerda():
    assert fruit_distribution("007 apples and 3 oranges", 20) == 10


def test_r1_numeros_grandes():
    assert fruit_distribution("1000000 apples and 2000000 oranges", 4000000) == 1000000


# R1 — Entradas inválidas / atípicas tratadas pelo código atual

def test_r1_numero_negativo_nao_e_reconhecido_como_digito():
    # "-5".isdigit() é False: o token é ignorado
    assert fruit_distribution("-5 apples and 6 oranges", 19) == 13


def test_r1_numero_decimal_nao_e_reconhecido_como_digito():
    # "2.5".isdigit() é False: o token é ignorado
    assert fruit_distribution("2.5 apples and 6 oranges", 19) == 13


def test_r1_espacos_multiplos_geram_tokens_vazios_ignorados():
    # split(' ') produz strings vazias, que não são dígitos
    assert fruit_distribution("5  apples  and 6 oranges", 19) == 8


def test_r1_string_com_apenas_espacos_retorna_total():
    assert fruit_distribution("   ", 10) == 10


def test_r1_numero_com_sinal_de_mais_nao_e_reconhecido():
    assert fruit_distribution("+5 apples and 6 oranges", 19) == 13


def test_r1_total_nao_inteiro_levanta_type_error():
    with pytest.raises(TypeError):
        fruit_distribution("5 apples and 6 oranges", "19")


def test_r1_entrada_none_levanta_attribute_error():
    with pytest.raises(AttributeError):
        fruit_distribution(None, 10)
