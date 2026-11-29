import pytest
from alvo import skjkasdkd


# ---------------------------------------------------------------------------
# R1 - Exemplos da docstring (valores de referência)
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
# R1 - Caminho da função isPrime: n < 4 (range vazio -> sempre primo)
# ---------------------------------------------------------------------------

def test_r1_primo_2_menor_caso_primo():
    # isPrime(2): range(2, 2) vazio -> True. Soma dos dígitos de 2 = 2
    assert skjkasdkd([2]) == 2


def test_r1_primo_3_range_vazio():
    # isPrime(3): range(2, 2) vazio -> True. Soma dos dígitos de 3 = 3
    assert skjkasdkd([3]) == 3


def test_r1_nao_primo_4_divisivel_por_2():
    # isPrime(4): range(2, 3) -> 4%2==0 -> False. Sem primos -> maxx=0 -> 0
    assert skjkasdkd([4]) == 0


# ---------------------------------------------------------------------------
# R1 - Comparação lst[i] > maxx (limites)
# ---------------------------------------------------------------------------

def test_r1_maior_primo_sobrescreve_menor():
    # maxx passa de 3 para 5 (5 > 3)
    assert skjkasdkd([3, 5]) == 5


def test_r1_ordem_invertida_mantem_maior_primo():
    # 5 é mantido mesmo quando 3 aparece depois (3 > 5 é falso)
    assert skjkasdkd([5, 3]) == 5


def test_r1_primo_igual_ao_maximo_nao_altera():
    # Valores iguais: lst[i] > maxx é falso; resultado igual
    assert skjkasdkd([7, 7, 7]) == 7


def test_r1_comparacao_estrita_com_zero_inicial():
    # maxx inicia em 0; primo 2 > 0 deve ser aceito
    assert skjkasdkd([2]) == 2


# ---------------------------------------------------------------------------
# R1 - Valores de isPrime em torno de quadrados perfeitos (limite int(n**0.5))
# ---------------------------------------------------------------------------

def test_r1_quadrado_perfeito_9_nao_primo():
    # isPrime(9): range(2,4) -> 9%3==0 -> False. Lista só com 9 -> 0
    assert skjkasdkd([9]) == 0


def test_r1_quadrado_perfeito_25_nao_primo():
    # isPrime(25): range(2,6) -> 25%5==0 -> False
    assert skjkasdkd([25]) == 0


def test_r1_quadrado_perfeito_49_nao_primo():
    # isPrime(49): range(2,8) -> 49%7==0 -> False
    assert skjkasdkd([49]) == 0


def test_r1_primo_logo_acima_de_quadrado_5():
    # isPrime(5): range(2,3) -> 5%2!=0 -> True. Soma dos dígitos = 5
    assert skjkasdkd([5]) == 5


def test_r1_primo_11_limite_raiz():
    # isPrime(11): range(2,4) -> sem divisor -> True. Soma = 1+1 = 2
    assert skjkasdkd([11]) == 2


def test_r1_primo_13_limite_raiz():
    # isPrime(13): range(2,4) -> sem divisor -> True. Soma = 4
    assert skjkasdkd([13]) == 4


def test_r1_composto_15_divisivel_por_3():
    # isPrime(15): range(2,4) -> 15%3==0 -> False. Sem primos -> 0
    assert skjkasdkd([15]) == 0


def test_r1_composto_21_divisivel_por_3():
    # isPrime(21): range(2,5) -> 21%3==0 -> False. Lista [21, 7] -> 7
    assert skjkasdkd([21, 7]) == 7


def test_r1_composto_121_quadrado_de_11():
    # isPrime(121): range(2,12) -> 121%11==0 -> False. Lista [121, 11] -> 2
    assert skjkasdkd([121, 11]) == 2


# ---------------------------------------------------------------------------
# R1 - Soma dos dígitos do maior primo
# ---------------------------------------------------------------------------

def test_r1_soma_digitos_um_digito():
    assert skjkasdkd([7]) == 7


def test_r1_soma_digitos_dois_digitos():
    # 97 é primo; 9 + 7 = 16
    assert skjkasdkd([97]) == 16


def test_r1_soma_digitos_tres_digitos():
    # 181 é primo; 1 + 8 + 1 = 10
    assert skjkasdkd([181]) == 10


def test_r1_soma_digitos_com_zero_interno():
    # 101 é primo; 1 + 0 + 1 = 2
    assert skjkasdkd([101]) == 2


def test_r1_soma_digitos_primo_grande():
    # 4597 é primo; 4+5+9+7 = 25
    assert skjkasdkd([4597]) == 25


# ---------------------------------------------------------------------------
# R1 - Caminhos de retorno sem primos
# ---------------------------------------------------------------------------

def test_r1_lista_vazia_retorna_zero():
    # Sem iterações: maxx = 0 -> str(0) = '0' -> soma 0
    assert skjkasdkd([]) == 0


def test_r1_somente_nao_primos_retorna_zero():
    assert skjkasdkd([4, 6, 8, 9, 10, 12]) == 0


def test_r1_somente_zero_e_um_retorna_zero():
    # 0 e 1 não são primos pela implementação? isPrime(0): range(2,1) vazio -> True!
    # Mas 0 > 0 é falso, e 1 > 0 é True com isPrime(1)=True -> maxx=1 -> soma 1
    # Comportamento atual real: [0,1] -> 1
    assert skjkasdkd([0, 1]) == 1


def test_r1_zero_isolado_retorna_zero():
    # isPrime(0) é True, mas 0 > 0 é falso -> maxx permanece 0
    assert skjkasdkd([0]) == 0


# ---------------------------------------------------------------------------
# R1 - Negativos (comportamento atual de isPrime com n<2)
# ---------------------------------------------------------------------------

def test_r1_negativo_nao_substitui_maximo():
    # Negativos: -5 > 0 é falso -> ignorado
    assert skjkasdkd([-5, -7]) == 0


def test_r1_negativo_misturado_com_primo():
    # -3 é ignorado; 3 é primo válido -> 3
    assert skjkasdkd([-3, 3]) == 3


def test_r1_um_é_considerado_primo_pela_implementacao():
    # isPrime(1): range(2,2) vazio -> True. 1 > 0 -> maxx=1 -> soma 1
    assert skjkasdkd([1]) == 1


# ---------------------------------------------------------------------------
# R1 - Entradas inválidas / tipos
# ---------------------------------------------------------------------------

def test_r1_float_em_lista_levanta_erro_no_isprime():
    # n**0.5 e range(...) com float: range recebe float -> TypeError
    with pytest.raises(TypeError):
        skjkasdkd([3.0])


def test_r1_string_em_lista_levanta_erro():
    # '3' > 0 comparação str com int -> TypeError
    with pytest.raises(TypeError):
        skjkasdkd(["3"])


def test_r1_none_em_lista_levanta_erro():
    with pytest.raises(TypeError):
        skjkasdkd([None])


def test_r1_none_como_lista_levanta_erro():
    with pytest.raises(TypeError):
        skjkasdkd(None)


# ---------------------------------------------------------------------------
# R1 - Grandes valores
# ---------------------------------------------------------------------------

def test_r1_primo_grande_5107():
    # 5107 é primo; 5+1+0+7 = 13
    assert skjkasdkd([5107]) == 13


def test_r1_maior_primo_em_lista_longa_ignora_compostos_maiores():
    # 83278 é composto (par); 163 é o maior primo válido -> 1+6+3 = 10
    assert skjkasdkd([83278, 163]) == 10
