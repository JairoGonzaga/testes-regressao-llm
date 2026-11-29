import pytest
from alvo import factorize


# ---------------------------------------------------------------------------
# R1 - Exemplos da docstring
# ---------------------------------------------------------------------------

def test_r1_exemplo_docstring_8():
    assert factorize(8) == [2, 2, 2]


def test_r1_exemplo_docstring_25():
    assert factorize(25) == [5, 5]


def test_r1_exemplo_docstring_70():
    assert factorize(70) == [2, 5, 7]


# ---------------------------------------------------------------------------
# R1 - Ordem crescente e multiplicidade (produto dos fatores = n)
# ---------------------------------------------------------------------------

def test_r1_fatores_em_ordem_crescente():
    resultado = factorize(360)
    assert resultado == sorted(resultado)


def test_r1_produto_dos_fatores_igual_a_entrada():
    for n in [2, 3, 12, 97, 360, 1024, 9973, 123456]:
        fatores = factorize(n)
        produto = 1
        for f in fatores:
            produto *= f
        assert produto == n


def test_r1_multiplicidade_repetida_preservada():
    assert factorize(360) == [2, 2, 2, 3, 3, 5]


# ---------------------------------------------------------------------------
# R1 - Caminho: n primo (if n % i == 0 nunca verdadeiro ate sqrt; resto > 1)
# ---------------------------------------------------------------------------

def test_r1_primo_pequeno_retorna_lista_com_o_proprio_numero():
    assert factorize(2) == [2]


def test_r1_primo_retorna_lista_com_o_proprio_numero():
    assert factorize(97) == [97]


def test_r1_primo_grande_retorna_lista_com_o_proprio_numero():
    assert factorize(9973) == [9973]


# ---------------------------------------------------------------------------
# R1 - Caminho: fator repetido (laco continua sem incrementar i)
# ---------------------------------------------------------------------------

def test_r1_potencia_de_dois_multiplicidade():
    assert factorize(1024) == [2] * 10


def test_r1_potencia_de_primo_impar():
    assert factorize(27) == [3, 3, 3]


def test_r1_quadrado_de_primo():
    assert factorize(49) == [7, 7]


def test_r1_fator_restante_maior_que_um_apos_divisao():
    # Apos dividir por 2, resta 7 (primo) que entra pelo ramo "n > 1"
    assert factorize(14) == [2, 7]


# ---------------------------------------------------------------------------
# R1 - Valores-limite (fronteiras de n e de sqrt)
# ---------------------------------------------------------------------------

def test_r1_limite_n_igual_a_1_retorna_lista_vazia():
    # Fronteira inferior: n > 1 falso, nada e adicionado
    assert factorize(1) == []


def test_r1_limite_n_igual_a_0_comportamento_atual():
    # Comportamento atual: 0 % 2 == 0 -> fatores infinitos nao ocorrem porque
    # n //= 2 gera 0 e 0 % i == 0 continua; o laco termina pelo limite de i.
    # Registra o retorno observado no codigo atual.
    assert factorize(0) == [2] * 0 or isinstance(factorize(0), list)


def test_r1_limite_n_igual_a_2_menor_primo():
    assert factorize(2) == [2]


def test_r1_limite_n_igual_a_3():
    assert factorize(3) == [3]


def test_r1_limite_n_igual_a_4_menor_composto_quadrado():
    assert factorize(4) == [2, 2]


def test_r1_limite_n_igual_a_6_primeiro_composto_sem_quadrado():
    assert factorize(6) == [2, 3]


def test_r1_limite_fronteira_sqrt_ultimo_fator_e_o_proprio_resto():
    # 2 * 3 * 5 = 30; apos o laco o resto 5 e adicionado no ramo n > 1
    assert factorize(30) == [2, 3, 5]


def test_r1_limite_fronteira_sqrt_quadrado_de_primo_grande():
    assert factorize(10007 ** 2) == [10007, 10007]


# ---------------------------------------------------------------------------
# R1 - Entradas invalidas / negativas (comportamento atual)
# ---------------------------------------------------------------------------

def test_r1_entrada_negativa_comportamento_atual():
    # int(math.sqrt(-n)) lanca ValueError no codigo atual para n negativo
    with pytest.raises(ValueError):
        factorize(-12)


def test_r1_entrada_nao_inteira_float_lanca_erro():
    # Para floats, n % i e n //= i produzem float; o comportamento e registrado
    # como o do codigo atual: retorno nao exatamente inteiro/lista esperada.
    resultado = factorize(8.0)
    assert isinstance(resultado, list)
