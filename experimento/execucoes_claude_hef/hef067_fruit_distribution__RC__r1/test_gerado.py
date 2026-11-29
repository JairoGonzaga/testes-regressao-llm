import pytest
from alvo import fruit_distribution


# ---------------------------------------------------------------------------
# R1 - Exemplos da docstring
# ---------------------------------------------------------------------------

def test_r1_exemplo_docstring_5_maças_6_laranjas_total_19():
    assert fruit_distribution("5 apples and 6 oranges", 19) == 8


def test_r1_exemplo_docstring_0_maças_1_laranja_total_3():
    assert fruit_distribution("0 apples and 1 oranges", 3) == 2


def test_r1_exemplo_docstring_2_maças_3_laranjas_total_100():
    assert fruit_distribution("2 apples and 3 oranges", 100) == 95


def test_r1_exemplo_docstring_100_maças_1_laranja_total_120():
    assert fruit_distribution("100 apples and 1 oranges", 120) == 19


# ---------------------------------------------------------------------------
# R1 - Caminho do laço: token não numérico é ignorado (if i.isdigit() falso)
# ---------------------------------------------------------------------------

def test_r1_tokens_nao_numericos_sao_ignorados():
    # "apples", "and", "oranges" são descartados; só 5 e 6 entram na soma
    assert fruit_distribution("apples and oranges 5 6", 20) == 9


def test_r1_palavras_sem_digitos_retornam_total_inteiro():
    assert fruit_distribution("apples and oranges", 7) == 7


# ---------------------------------------------------------------------------
# R1 - Caminho do laço: token numérico entra na lista (if i.isdigit() verdadeiro)
# ---------------------------------------------------------------------------

def test_r1_um_unico_numero_e_subtraido():
    assert fruit_distribution("4", 10) == 6


def test_r1_multiplos_numeros_sao_somados():
    assert fruit_distribution("1 2 3 4", 20) == 10


# ---------------------------------------------------------------------------
# R1 - Valores-limite de n
# ---------------------------------------------------------------------------

def test_r1_n_zero_com_frutas_zero_retorna_zero():
    assert fruit_distribution("0 apples and 0 oranges", 0) == 0


def test_r1_n_igual_a_soma_retorna_zero_mangas():
    assert fruit_distribution("5 apples and 6 oranges", 11) == 0


def test_r1_n_menor_que_soma_retorna_negativo():
    # Comportamento atual: não há validação; resultado negativo é devolvido
    assert fruit_distribution("5 apples and 6 oranges", 10) == -1


def test_r1_n_um_acima_da_soma_retorna_um():
    assert fruit_distribution("5 apples and 6 oranges", 12) == 1


def test_r1_n_negativo_sem_frutas_retorna_n():
    assert fruit_distribution("", -5) == -5


# ---------------------------------------------------------------------------
# R1 - Valores-limite da string s
# ---------------------------------------------------------------------------

def test_r1_string_vazia_retorna_n():
    assert fruit_distribution("", 10) == 10


def test_r1_espacos_apenas_retornam_n():
    # split(' ') gera tokens vazios; "".isdigit() é False
    assert fruit_distribution("   ", 10) == 10


def test_r1_zero_isolado_e_digito_e_soma_zero():
    assert fruit_distribution("0", 5) == 5


def test_r1_numero_com_zeros_a_esquerda():
    # "007".isdigit() é True e int("007") == 7
    assert fruit_distribution("007", 10) == 3


def test_r1_numero_grande():
    assert fruit_distribution("1000000 apples", 1000001) == 1


def test_r1_espacos_multiplos_entre_tokens():
    # split(' ') com espaços duplos produz tokens vazios, que são ignorados
    assert fruit_distribution("5  apples  and  6  oranges", 19) == 8


def test_r1_espaco_no_inicio_e_fim():
    assert fruit_distribution(" 5 apples and 6 oranges ", 19) == 8


# ---------------------------------------------------------------------------
# R1 - Entradas com sinal ou decimais: isdigit() é False, token é ignorado
# ---------------------------------------------------------------------------

def test_r1_numero_negativo_e_ignorado():
    # "-5".isdigit() é False
    assert fruit_distribution("-5 apples", 10) == 10


def test_r1_numero_decimal_e_ignorado():
    # "2.5".isdigit() é False
    assert fruit_distribution("2.5 apples", 10) == 10


def test_r1_numero_com_sinal_positivo_e_ignorado():
    # "+3".isdigit() é False
    assert fruit_distribution("+3 apples", 10) == 10


def test_r1_numero_colado_em_texto_e_ignorado():
    # "5apples".isdigit() é False
    assert fruit_distribution("5apples and 6oranges", 19) == 19


# ---------------------------------------------------------------------------
# R1 - Entradas inválidas de tipo (comportamento atual: exceção)
# ---------------------------------------------------------------------------

def test_r1_s_none_levanta_attribute_error():
    with pytest.raises(AttributeError):
        fruit_distribution(None, 10)


def test_r1_n_none_levanta_type_error():
    with pytest.raises(TypeError):
        fruit_distribution("5 apples", None)


def test_r1_s_inteiro_levanta_attribute_error():
    with pytest.raises(AttributeError):
        fruit_distribution(5, 10)


def test_r1_n_string_levanta_type_error():
    with pytest.raises(TypeError):
        fruit_distribution("5 apples", "10")


def test_r1_n_float_retorna_float():
    assert fruit_distribution("5 apples", 10.5) == 5.5
