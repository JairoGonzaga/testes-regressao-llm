import pytest
from alvo import f


# ---------------------------------------------------------------------------
# R1 - Comportamento principal: elemento i (começando em 1) é i! se i é par,
#      ou soma(1..i) se i é ímpar. Retorna lista de tamanho n.
# ---------------------------------------------------------------------------

def test_r1_exemplo_da_docstring():
    # Exemplo explícito da especificação: f(5) == [1, 2, 6, 24, 15]
    assert f(5) == [1, 2, 6, 24, 15]


def test_r1_n_um_retorna_apenas_soma_do_indice_1():
    # i=1 (ímpar): soma(1..1) = 1
    assert f(1) == [1]


def test_r1_n_dois_limite_primeiro_par():
    # i=1 ímpar -> 1 ; i=2 par -> 2! = 2
    assert f(2) == [1, 2]


def test_r1_n_tres_primeiro_impar_depois_de_par():
    # i=1 -> 1 ; i=2 -> 2 ; i=3 ímpar -> 1+2+3 = 6
    assert f(3) == [1, 2, 6]


def test_r1_n_quatro_fatorial_do_quarto_elemento():
    # i=4 par -> 4! = 24
    assert f(4) == [1, 2, 6, 24]


def test_r1_n_seis_valores_completos():
    # i=5 -> 15 ; i=6 -> 720
    assert f(6) == [1, 2, 6, 24, 15, 720]


def test_r1_n_sete_valores_completos():
    # i=7 ímpar -> 1+...+7 = 28
    assert f(7) == [1, 2, 6, 24, 15, 720, 28]


def test_r1_n_dez_valores_completos():
    assert f(10) == [1, 2, 6, 24, 15, 720, 28, 40320, 45, 3628800]


# ---------------------------------------------------------------------------
# R1 (ramo par do if i%2 == 0) - fatoriais em índices pares
# ---------------------------------------------------------------------------

def test_r1_ramo_par_indice_2_fatorial():
    assert f(2)[1] == 2


def test_r1_ramo_par_indice_4_fatorial():
    assert f(4)[3] == 24


def test_r1_ramo_par_indice_6_fatorial():
    assert f(6)[5] == 720


def test_r1_ramo_par_indice_8_fatorial():
    assert f(8)[7] == 40320


# ---------------------------------------------------------------------------
# R1 (ramo ímpar do else) - somas em índices ímpares
# ---------------------------------------------------------------------------

def test_r1_ramo_impar_indice_1_soma():
    assert f(1)[0] == 1


def test_r1_ramo_impar_indice_3_soma():
    assert f(3)[2] == 6


def test_r1_ramo_impar_indice_5_soma():
    assert f(5)[4] == 15


def test_r1_ramo_impar_indice_9_soma():
    assert f(9)[8] == 45


# ---------------------------------------------------------------------------
# R1 - valores-limite do laço range(1, n+1): tamanho da lista e começo em i=1
# ---------------------------------------------------------------------------

def test_r1_tamanho_da_lista_igual_a_n_para_varios_valores():
    for n in range(1, 15):
        assert len(f(n)) == n


def test_r1_primeiro_elemento_sempre_um():
    # i=1 é ímpar, soma(1..1)=1, independente de n >= 1
    for n in range(1, 12):
        assert f(n)[0] == 1


def test_r1_limite_inferior_i_comeca_em_um_nao_em_zero():
    # Se o índice começasse em 0, o primeiro elemento seria 0! = 1 por par
    # e a lista teria outro valor na posição inicial para n=2. Fixa o contrário.
    assert f(2) == [1, 2]


# ---------------------------------------------------------------------------
# R1 - limites de paridade (i%2 == 0 vs != 0) em torno de transições
# ---------------------------------------------------------------------------

def test_r1_transicao_impar_para_par_em_i_dois():
    resultado = f(3)
    assert resultado[1] == 2   # i=2 par: fatorial
    assert resultado[0] == 1   # i=1 ímpar: soma


def test_r1_transicao_par_para_impar_em_i_tres():
    resultado = f(4)
    assert resultado[2] == 6   # i=3 ímpar: soma 1+2+3
    assert resultado[1] == 2   # i=2 par: fatorial


def test_r1_transicao_entre_i_quatro_e_cinco():
    resultado = f(5)
    assert resultado[3] == 24  # i=4 par
    assert resultado[4] == 15  # i=5 ímpar


# ---------------------------------------------------------------------------
# R1 - valor de retorno: tipo lista de inteiros
# ---------------------------------------------------------------------------

def test_r1_retorno_e_lista():
    assert isinstance(f(5), list)


def test_r1_elementos_sao_inteiros():
    assert all(isinstance(x, int) for x in f(8))


def test_r1_nova_lista_a_cada_chamada():
    # ret é criado dentro da função: chamadas não compartilham estado
    a = f(3)
    b = f(3)
    assert a == b
    assert a is not b


# ---------------------------------------------------------------------------
# R1 - entradas de borda: n = 0 e negativos (comportamento atual: lista vazia)
# ---------------------------------------------------------------------------

def test_r1_n_zero_retorna_lista_vazia():
    # range(1, 1) é vazio -> lista vazia
    assert f(0) == []


def test_r1_n_negativo_retorna_lista_vazia():
    assert f(-1) == []


def test_r1_n_muito_negativo_retorna_lista_vazia():
    assert f(-100) == []


# ---------------------------------------------------------------------------
# R1 - entradas não inteiras: comportamento atual (TypeError do range)
# ---------------------------------------------------------------------------

def test_r1_n_float_levanta_type_error():
    with pytest.raises(TypeError):
        f(3.0)


def test_r1_n_none_levanta_type_error():
    with pytest.raises(TypeError):
        f(None)


def test_r1_n_string_levanta_type_error():
    with pytest.raises(TypeError):
        f("5")


# ---------------------------------------------------------------------------
# R1 - valores maiores: fixa valores calculados pelo código atual
# ---------------------------------------------------------------------------

def test_r1_n_vinte_valores_finais():
    resultado = f(20)
    assert len(resultado) == 20
    assert resultado[-1] == 210          # i=20 par -> 20! ? (ver nota abaixo)
