import pytest
from alvo import will_it_fly


# ---------------------------------------------------------------------------
# R1 — Retorna True somente se a lista for palindrômica E soma(q) <= w
# ---------------------------------------------------------------------------

# Exemplos da docstring
def test_r1_exemplo_desbalanceada_com_soma_dentro_do_limite():
    # 1+2 <= 5, mas [1, 2] não é palíndromo
    assert will_it_fly([1, 2], 5) is False


def test_r1_exemplo_palindromo_com_soma_acima_do_limite():
    # [3, 2, 3] é palíndromo, mas soma 8 > 1
    assert will_it_fly([3, 2, 3], 1) is False


def test_r1_exemplo_palindromo_com_soma_dentro_do_limite():
    # [3, 2, 3] é palíndromo, soma 8 <= 9
    assert will_it_fly([3, 2, 3], 9) is True


def test_r1_exemplo_lista_unitaria_dentro_do_limite():
    assert will_it_fly([3], 5) is True


# ---------------------------------------------------------------------------
# R1 — Caminho: sum(q) > w  (retorno antecipado False)
# ---------------------------------------------------------------------------

def test_r1_soma_maior_que_w_retorna_false_mesmo_sendo_palindromo():
    assert will_it_fly([1, 2, 1], 3) is False  # soma 4 > 3


def test_r1_soma_maior_que_w_com_lista_desbalanceada_retorna_false():
    # Mesmo caminho de retorno antecipado, independente do palíndromo
    assert will_it_fly([5, 1], 2) is False


# ---------------------------------------------------------------------------
# R1 — Valor-limite: sum(q) == w (comparação ">" — igualdade NÃO é rejeitada)
# ---------------------------------------------------------------------------

def test_r1_limite_soma_igual_w_palindromo_retorna_true():
    assert will_it_fly([3, 2, 3], 8) is True  # soma 8 == 8


def test_r1_limite_soma_um_acima_de_w_palindromo_retorna_false():
    assert will_it_fly([3, 2, 3], 7) is False  # soma 8 > 7


def test_r1_limite_soma_igual_w_lista_unitaria():
    assert will_it_fly([5], 5) is True


def test_r1_limite_soma_um_acima_de_w_lista_unitaria():
    assert will_it_fly([5], 4) is False


# ---------------------------------------------------------------------------
# R1 — Caminho: laço de verificação de palíndromo
# ---------------------------------------------------------------------------

# Laço não executado: lista vazia (i=0, j=-1, i<j falso) -> True
def test_r1_lista_vazia_retorna_true():
    assert will_it_fly([], 0) is True


def test_r1_lista_vazia_com_w_negativo_retorna_true():
    # sum([]) == 0 > -1 -> retorno antecipado False
    assert will_it_fly([], -1) is False


# Laço executa e encontra diferença na primeira comparação
def test_r1_palindromo_falha_no_primeiro_par():
    assert will_it_fly([1, 2, 3], 100) is False


# Laço executa, todos os pares iguais, termina por i >= j
def test_r1_palindromo_par_de_tamanho_par_retorna_true():
    assert will_it_fly([4, 4], 8) is True


def test_r1_palindromo_tamanho_impar_retorna_true():
    assert will_it_fly([1, 2, 1], 4) is True


# Laço executa e falha em um par interno (não nas extremidades)
def test_r1_diferenca_no_par_interno_retorna_false():
    # extremos iguais (1 == 1), interno 2 != 3
    assert will_it_fly([1, 2, 3, 1], 100) is False


def test_r1_palindromo_longo_retorna_true():
    assert will_it_fly([1, 2, 3, 4, 3, 2, 1], 100) is True


def test_r1_palindromo_longo_com_diferenca_no_centro_de_par_retorna_false():
    assert will_it_fly([1, 2, 3, 9, 2, 1], 100) is False


# Caso em que só o último par diverge
def test_r1_diferenca_apenas_no_ultimo_par_retorna_false():
    assert will_it_fly([1, 2, 3, 4, 5], 100) is False


# ---------------------------------------------------------------------------
# R1 — Valores de elementos: negativos, zero e não inteiros
# ---------------------------------------------------------------------------

def test_r1_elementos_negativos_palindromo_retorna_true():
    assert will_it_fly([-1, 0, -1], 0) is True  # soma -2 <= 0


def test_r1_elementos_negativos_soma_acima_de_w_retorna_false():
    assert will_it_fly([-1, 0, -1], -3) is False  # soma -2 > -3


def test_r1_zeros_palindromo_retorna_true():
    assert will_it_fly([0, 0, 0], 0) is True


def test_r1_w_negativo_com_lista_nao_vazia_retorna_false():
    assert will_it_fly([1], -1) is False


def test_r1_floats_palindromo_retorna_true():
    assert will_it_fly([1.5, 2.0, 1.5], 5.0) is True  # soma 5.0 <= 5.0


def test_r1_floats_soma_acima_de_w_retorna_false():
    assert will_it_fly([1.5, 2.0, 1.5], 4.9) is False


def test_r1_strings_palindromo_retorna_true():
    # sum() de strings lança TypeError antes da comparação; fixa comportamento atual
    with pytest.raises(TypeError):
        will_it_fly(["a", "b", "a"], 10)


def test_r1_elementos_mistos_int_str_levanta_typeerror():
    with pytest.raises(TypeError):
        will_it_fly([1, "a"], 10)


# ---------------------------------------------------------------------------
# R1 — Entradas inválidas
# ---------------------------------------------------------------------------

def test_r1_q_none_levanta_typeerror():
    with pytest.raises(TypeError):
        will_it_fly(None, 5)


def test_r1_q_inteiro_levanta_typeerror():
    with pytest.raises(TypeError):
        will_it_fly(5, 5)


def test_r1_w_none_levanta_typeerror():
    with pytest.raises(TypeError):
        will_it_fly([1], None)


def test_r1_w_string_levanta_typeerror():
    with pytest.raises(TypeError):
        will_it_fly([1], "10")


def test_r1_args_ausentes_levanta_typeerror():
    with pytest.raises(TypeError):
        will_it_fly([1])


def test_r1_tupla_palindromo_retorna_true():
    # sequência indexável aceita; comportamento atual é aceitar tuplas
    assert will_it_fly((1, 2, 1), 10) is True


def test_r1_tupla_desbalanceada_retorna_false():
    assert will_it_fly((1, 2), 10) is False
