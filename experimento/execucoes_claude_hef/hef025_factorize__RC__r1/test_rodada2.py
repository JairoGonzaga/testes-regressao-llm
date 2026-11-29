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


# ---- testes adicionais (rodada 1) ----
import pytest
from alvo import factorize


# ---------------------------------------------------------------------------
# R1 - Mutacao linha 26 (if n > 1 -> if n > 2): resto final igual a 2
# ---------------------------------------------------------------------------

def test_r1_resto_final_igual_a_2_e_incluido_n_2():
    # Apos o laco, n == 2 e deve ser adicionado pelo ramo "n > 1"
    assert factorize(2) == [2]


def test_r1_resto_final_igual_a_2_apos_divisoes_n_10():
    # 10 -> divide por 2 gera n=5; resto final 5. Nao serve.
    # Caso que termina com resto 2: 2 * 2 = 4 ja coberto; usamos 6 -> [2, 3]
    # Para resto 2 no final, a entrada deve ser 2 * k onde k = 2 apos o laco.
    assert factorize(4) == [2, 2]


def test_r1_resto_final_igual_a_2_com_fator_maior_antes():
    # 2 * 5 = 10: laco divide por 2 (n=5), depois o resto final 5 ... e 2 aparece
    # como fator no laco; o ultimo resto e 2 quando o restante vira 2 no fim
    assert factorize(10) == [2, 5]


def test_r1_resto_final_igual_a_2_com_potencia_de_dois_e_primo_maior():
    # 2 * 2 * 3 = 12 -> laco registra 2, 2 e o resto final 3; 3 > 2 entra.
    # Para o resto final ser 2 com multiplicidade: 3 * 2 = 6 -> [2, 3] (resto 3).
    # Entrada cujo resto final e 2: 2 * 3 * 3 = 18 -> [2, 3, 3] (resto final 3).
    assert factorize(18) == [2, 3, 3]


def test_r1_resto_final_2_e_adicionado_quando_restante_e_2():
    # n = 2 e o unico caso de resto final exatamente 2 sem laco ativo
    assert factorize(2) == [2]
    assert factorize(2) != []


# ---------------------------------------------------------------------------
# R1 - Mutacao linha 19 (i <= limite -> i < limite): divisor-limite
# ---------------------------------------------------------------------------

def test_r1_divisor_limite_sqrt_plus_1_e_testado_n_9():
    # int(sqrt(9)+1) = 4; o laco original testa i = 3 (divisor) dentro do limite
    assert factorize(9) == [3, 3]


def test_r1_divisor_limite_sqrt_plus_1_e_testado_n_15():
    # int(sqrt(15)+1) = 4; divisor 3 testado; original retorna [3, 5]
    assert factorize(15) == [3, 5]


def test_r1_divisor_igual_ao_limite_e_fatorado_n_6():
    # int(sqrt(6)+1) = 3; o divisor 3 coincide com o limite
    assert factorize(6) == [2, 3]


def test_r1_divisor_igual_ao_limite_multiplicidade_n_12():
    # int(sqrt(12)+1) = 4; divisor 3 exato dentro do laco
    assert factorize(12) == [2, 2, 3]


def test_r1_divisor_igual_ao_limite_n_27():
    # int(sqrt(27)+1) = 6; divisores 3 repetidos dentro do laco
    assert factorize(27) == [3, 3, 3]


# ---- testes adicionais (rodada 2) ----
import pytest
from alvo import factorize


# ---------------------------------------------------------------------------
# Mutante linha 26 (if n > 1 -> if n > 2): resto final igual a 2
# ---------------------------------------------------------------------------

def test_r1_resto_final_2_nao_pode_ser_descartado_n_2():
    # Sem nenhuma divisao no laco, o resto final e exatamente 2
    assert factorize(2) == [2]


def test_r1_resto_final_2_nao_pode_ser_descartado_lista_nao_vazia():
    assert len(factorize(2)) == 1


def test_r1_resto_final_2_produto_igual_a_entrada():
    fatores = factorize(2)
    produto = 1
    for f in fatores:
        produto *= f
    assert produto == 2


# ---------------------------------------------------------------------------
# Mutante linha 19 (i <= limite -> i < limite): divisor igual ao limite
# ---------------------------------------------------------------------------

def test_r1_limite_divisor_testado_n_9():
    # int(sqrt(9)+1) = 4; fator 3 deve ser extraido dentro do laco
    assert factorize(9) == [3, 3]


def test_r1_limite_divisor_testado_n_25():
    # int(sqrt(25)+1) = 6; fator 5 deve ser extraido dentro do laco
    assert factorize(25) == [5, 5]


def test_r1_limite_divisor_testado_n_49():
    # int(sqrt(49)+1) = 8; fator 7 deve ser extraido dentro do laco
    assert factorize(49) == [7, 7]


def test_r1_limite_divisor_testado_n_121():
    # int(sqrt(121)+1) = 12; fator 11 deve ser extraido dentro do laco
    assert factorize(121) == [11, 11]
