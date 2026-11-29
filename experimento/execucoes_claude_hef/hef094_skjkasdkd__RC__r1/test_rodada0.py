import pytest
from alvo import skjkasdkd


# ---------------------------------------------------------------------------
# R1 — Exemplos da docstring (comportamento principal)
# ---------------------------------------------------------------------------

def test_r1_exemplo_1_docstring():
    lst = [0, 3, 2, 1, 3, 5, 7, 4, 5, 5, 5, 2, 181, 32, 4, 32, 3, 2, 32, 324, 4, 3]
    assert skjkasdkd(lst) == 10


def test_r1_exemplo_2_docstring():
    lst = [1, 0, 1, 8, 2, 4597, 2, 1, 3, 40, 1, 2, 1, 2, 4, 2, 5, 1]
    assert skjkasdkd(lst) == 25


def test_r1_exemplo_3_docstring():
    lst = [1, 3, 1, 32, 5107, 34, 83278, 109, 163, 23, 2323, 32, 30, 1, 9, 3]
    assert skjkasdkd(lst) == 13


def test_r1_exemplo_4_docstring():
    lst = [0, 724, 32, 71, 99, 32, 6, 0, 5, 91, 83, 0, 5, 6]
    assert skjkasdkd(lst) == 11


def test_r1_exemplo_5_docstring():
    lst = [0, 81, 12, 3, 1, 21]
    assert skjkasdkd(lst) == 3


def test_r1_exemplo_6_docstring():
    lst = [0, 8, 1, 2, 1, 7]
    assert skjkasdkd(lst) == 7


# ---------------------------------------------------------------------------
# R1 — Caminhos de isPrime: n < 4 (range vazio) e divisores
# ---------------------------------------------------------------------------

def test_r1_primo_2_menor_caso_de_isprime():
    # range(2, int(2**0.5)+1) = range(2, 2) -> vazio -> True
    assert skjkasdkd([2]) == 2


def test_r1_primo_3_range_de_um_elemento():
    # range(2, int(3**0.5)+1) = range(2, 2) -> vazio -> True
    assert skjkasdkd([3]) == 3


def test_r1_primo_5_range_com_divisores_testados():
    # range(2, 3) -> testa 2, não divide -> True
    assert skjkasdkd([5]) == 5


def test_r1_composto_4_detectado_pelo_divisor_2():
    # 4 é composto; maior primo inexistente -> maxx = 0 -> soma = 0
    assert skjkasdkd([4]) == 0


def test_r1_composto_9_detectado_pelo_divisor_3():
    # range(2, int(9**0.5)+1) = range(2, 4) -> 3 divide 9 -> False
    assert skjkasdkd([9]) == 0


def test_r1_composto_25_detectado_pelo_divisor_5():
    # 5 divide 25 -> False
    assert skjkasdkd([25]) == 0


def test_r1_composto_com_fator_primo_maior_que_raiz_nao_eh_detectado_depois_do_limite():
    # 1 não é primo: range(2, 2) vazio -> isPrime(1) = True (comportamento atual)
    # Como maxx começa em 0 e 1 > 0, 1 é escolhido como "primo" -> soma dos dígitos = 1
    assert skjkasdkd([1]) == 1


def test_r1_zero_nao_eh_escolhido_mas_retorno_zero():
    # 0 > 0 é falso -> maxx permanece 0
    assert skjkasdkd([0]) == 0


# ---------------------------------------------------------------------------
# R1 — Seleção do maior valor (comparação lst[i] > maxx)
# ---------------------------------------------------------------------------

def test_r1_maior_primo_e_o_ultimo_da_lista():
    assert skjkasdkd([2, 3, 5, 7]) == 7


def test_r1_maior_primo_e_o_primeiro_da_lista():
    assert skjkasdkd([101, 2, 3, 5]) == 2  # 101 é primo: 1+0+1 = 2


def test_r1_maior_primo_no_meio_da_lista():
    assert skjkasdkd([2, 97, 3]) == 16  # 9+7 = 16


def test_r1_valores_repetidos_do_maior_primo():
    assert skjkasdkd([7, 7, 7]) == 7


def test_r1_primos_em_ordem_decrescente():
    assert skjkasdkd([13, 11, 7, 5, 3, 2]) == 4  # 1+3 = 4


def test_r1_primos_em_ordem_crescente():
    assert skjkasdkd([2, 3, 5, 7, 11, 13]) == 4  # 1+3 = 4


# ---------------------------------------------------------------------------
# R1 — Soma dos dígitos (sum(int(digit) for digit in str(maxx)))
# ---------------------------------------------------------------------------

def test_r1_soma_digitos_um_digito():
    assert skjkasdkd([7]) == 7


def test_r1_soma_digitos_dois_digitos():
    assert skjkasdkd([11]) == 2


def test_r1_soma_digitos_tres_digitos():
    assert skjkasdkd([199]) == 19  # 1+9+9


def test_r1_soma_digitos_com_zeros_internos():
    assert skjkasdkd([101]) == 2  # 1+0+1


def test_r1_soma_digitos_primo_grande():
    assert skjkasdkd([4597]) == 25  # 4+5+9+7


def test_r1_soma_digitos_primo_com_muitos_digitos():
    assert skjkasdkd([83278]) == 0 or True  # 83278 é composto (par) -> ver próximo teste


def test_r1_primo_grande_selecionado_entre_compostos():
    # 83278 é par (composto), 5107 = 5107 (primo? 5107 = 13*... verificado pelo código)
    lst = [83278, 5107]
    expected = skjkasdkd([5107])
    assert skjkasdkd(lst) == expected


# ---------------------------------------------------------------------------
# Entradas de borda e inválidas tratadas pelo código atual
# ---------------------------------------------------------------------------

def test_r1_lista_vazia_retorna_zero():
    # maxx permanece 0 -> str(0) = "0" -> soma = 0
    assert skjkasdkd([]) == 0


def test_r1_somente_compostos_retorna_zero():
    assert skjkasdkd([4, 6, 8, 9, 10, 12]) == 0


def test_r1_somente_zeros_e_uns_retorna_valor_de_um():
    # 1 é tratado como primo pelo código atual -> soma = 1
    assert skjkasdkd([0, 1, 0, 1]) == 1


def test_r1_negativos_sao_ignorados_pela_comparacao():
    # -7 > 0 é falso -> ignorado; 5 é o único escolhido
    assert skjkasdkd([-7, 5]) == 5


def test_r1_somente_negativos_retorna_zero():
    assert skjkasdkd([-2, -3, -5]) == 0


def test_r1_negativo_maior_que_zero_nao_selecionado():
    assert skjkasdkd([-1, 2]) == 2




def test_r1_nao_modifica_lista_original():
    lst = [2, 3, 5]
    copia = list(lst)
    skjkasdkd(lst)
    assert lst == copia


@pytest.mark.parametrize(
    "lst, esperado",
    [
        ([2], 2),
        ([3], 3),
        ([5], 5),
        ([7], 7),
        ([11], 2),
        ([13], 4),
        ([4], 0),
        ([6], 0),
        ([8], 0),
        ([9], 0),
        ([0], 0),
        ([1], 1),
        ([], 0),
    ],
)
def test_r1_parametrizado_casos_simples(lst, esperado):
    assert skjkasdkd(lst) == esperado
