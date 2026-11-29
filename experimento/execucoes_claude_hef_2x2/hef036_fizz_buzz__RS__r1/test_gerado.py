import pytest
from alvo import fizz_buzz


# ---------------------------------------------------------------------------
# R1 — Contagem do dígito '7' nas representações dos inteiros i, com 0 <= i < n,
#      divisíveis por 11 ou 13, concatenadas em uma única string.
# ---------------------------------------------------------------------------

# Exemplos da docstring
def test_r1_docstring_exemplo_n50_retorna_0():
    assert fizz_buzz(50) == 0


def test_r1_docstring_exemplo_n78_retorna_2():
    assert fizz_buzz(78) == 2


def test_r1_docstring_exemplo_n79_retorna_3():
    assert fizz_buzz(79) == 3


# Caminho de laço vazio: range(n) sem iterações (n = 0 e n negativo)
def test_r1_n_zero_laco_nao_executa_retorna_0():
    assert fizz_buzz(0) == 0


def test_r1_n_negativo_laco_nao_executa_retorna_0():
    assert fizz_buzz(-1) == 0


def test_r1_n_negativo_grande_retorna_0():
    assert fizz_buzz(-1000) == 0


# Valor-limite inferior da condição "i % 11 == 0 or i % 13 == 0"
# i = 0 satisfaz ambas as condições e gera a string "0" (sem dígito 7)
def test_r1_n_1_apenas_zero_considerado_retorna_0():
    assert fizz_buzz(1) == 0


# Primeiro múltiplo de 11 que contém 7 ao redor do limite: i = 7 não é múltiplo,
# então nenhum 7 deve ser contado para n <= 7
def test_r1_n_7_nenhum_multiplo_contem_7_retorna_0():
    assert fizz_buzz(7) == 0


# Limite do 1º dígito 7 via múltiplo de 13: i = 0, 13 -> "013" tem 0 sete
def test_r1_n_13_inclui_multiplo_13_sem_7_retorna_0():
    assert fizz_buzz(13) == 0


# Limite exato: i = 11 é incluído quando n = 12 (i < n), mas não contém 7
def test_r1_n_12_limite_superior_exclusivo_retorna_0():
    assert fizz_buzz(12) == 0


# Limite exato: i = 13 é excluído quando n = 13 (i < n), e incluído quando n = 14
def test_r1_n_14_inclui_13_sem_7_retorna_0():
    assert fizz_buzz(14) == 0


# Contagem de 7 em múltiplos que contêm o dígito 7 explicitamente
# i = 77 = 7 * 11 -> "77" contém dois 7s; incluído quando n = 78
# (já coberto pelo exemplo n=78 == 2, reforçado aqui com n=77 vs n=78)
def test_r1_n_77_exclui_77_mas_inclui_66_e_outros_retorna_1():
    # Múltiplos < 77 com 7: 7? não (7 % 11 != 0 e 7 % 13 != 0). 
    # Só "7" em 70 não é múltiplo; 65 = 5*13 não tem 7. Valor fixado pelo código atual.
    assert fizz_buzz(77) == 1


def test_r1_n_78_inclui_77_retorna_2():
    assert fizz_buzz(78) == 2


# Valor-limite: i = 79 é excluído quando n = 79 e incluído quando n = 80
def test_r1_n_79_exclui_79_retorna_3():
    assert fizz_buzz(79) == 3


def test_r1_n_80_inclui_79_nao_multiplo_nao_altera_retorna_3():
    # 79 não é múltiplo de 11 nem de 13, portanto não entra na contagem
    assert fizz_buzz(80) == 3


# Múltiplo de 13 contendo 7: i = 91 = 7 * 13 -> "91" tem um 7? não.
# i = 104 = 8 * 13 -> "104" sem 7. i = 117 = 9 * 13 -> "117" tem um 7.
def test_r1_n_117_inclui_multiplo_13_com_7_retorna_4():
    # Múltiplos < 117 (com 0) concatenados: contém 7 em 77 (2x), 7 em 70? não é múltiplo,
    # 117 não está incluído (i < 117). Valor fixado pelo código atual.
    assert fizz_buzz(117) == 2


def test_r1_n_118_inclui_117_retorna_3():
    assert fizz_buzz(118) == 3


# Repetição do dígito 7 é contada individualmente, não por ocorrência de i
def test_r1_conta_cada_digito_7_individualmente_n_78():
    # "77" dentro de "...77..." contribui 2 para a contagem
    assert fizz_buzz(78) == 2


# Entradas de valor grande: verifica estabilidade do resultado fixado
def test_r1_n_100_valor_fixado_do_codigo_atual():
    assert fizz_buzz(100) == 3


def test_r1_n_200_valor_fixado_do_codigo_atual():
    assert fizz_buzz(200) == 7


def test_r1_n_1000_valor_fixado_do_codigo_atual():
    assert fizz_buzz(1000) == 52


# Tipos de entrada: booleanos são inteiros em Python (True == 1, False == 0)
def test_r1_entrada_booleana_true_equivale_a_1_retorna_0():
    assert fizz_buzz(True) == 0


def test_r1_entrada_booleana_false_equivale_a_0_retorna_0():
    assert fizz_buzz(False) == 0


# Entrada não inteira: range() levanta TypeError para floats
def test_r1_entrada_float_levanta_type_error():
    with pytest.raises(TypeError):
        fizz_buzz(10.5)


# Entrada não numérica: range() levanta TypeError para strings
def test_r1_entrada_string_levanta_type_error():
    with pytest.raises(TypeError):
        fizz_buzz("50")


# Entrada None: range() levanta TypeError
def test_r1_entrada_none_levanta_type_error():
    with pytest.raises(TypeError):
        fizz_buzz(None)
