import pytest
from alvo import f


# ---------------------------------------------------------------------------
# R1 - Regra principal: lista de tamanho n; índice i (começando em 1) recebe
# fatorial de i se i for par, ou soma de 1..i se i for ímpar.
# ---------------------------------------------------------------------------

def test_r1_exemplo_da_docstring_f5():
    # Exemplo oficial da especificação: f(5) == [1, 2, 6, 24, 15]
    assert f(5) == [1, 2, 6, 24, 15]


def test_r1_tamanho_da_lista_igual_a_n():
    assert len(f(5)) == 5
    assert len(f(10)) == 10


# ---------------------------------------------------------------------------
# Caminho do IF (i % 2 == 0 -> fatorial) e do ELSE (i % 2 != 0 -> soma)
# Valores-limite: i = 1 (primeiro ímpar), i = 2 (primeiro par), i = 3, i = 4
# ---------------------------------------------------------------------------

def test_r1_if_i_par_fatorial_i2():
    # i = 2 é o primeiro valor par: 2! = 2
    assert f(2) == [1, 2]


def test_r1_else_i_impar_soma_i1():
    # i = 1 é o primeiro valor ímpar: soma de 1..1 = 1
    assert f(1) == [1]


def test_r1_else_i_impar_soma_i3():
    # i = 3 (ímpar): 1+2+3 = 6
    assert f(3) == [1, 2, 6]


def test_r1_if_i_par_fatorial_i4():
    # i = 4 (par): 4! = 24
    assert f(4) == [1, 2, 6, 24]


def test_r1_fronteira_par_impar_alterna_corretamente():
    # Garante a alternância entre os dois ramos do if/else em sequência
    assert f(6) == [1, 2, 6, 24, 15, 720]


# ---------------------------------------------------------------------------
# Laço externo: range(1, n+1). Valores-limite de n: 0 (vazio), 1, 2
# ---------------------------------------------------------------------------

def test_r1_laco_externo_n0_retorna_lista_vazia():
    # range(1, 1) é vazio -> retorno vazio
    assert f(0) == []


def test_r1_laco_externo_n1_um_elemento():
    assert f(1) == [1]


def test_r1_laco_externo_n2_dois_elementos():
    assert f(2) == [1, 2]


def test_r1_laco_externo_n_negativo_retorna_lista_vazia():
    # range(1, n+1) com n negativo é vazio -> lista vazia
    assert f(-1) == []
    assert f(-5) == []


# ---------------------------------------------------------------------------
# Laço interno do fatorial (x *= j, j de 1 a i): valores-limite
# ---------------------------------------------------------------------------

def test_r1_fatorial_interno_i4_produto_completo():
    # 4! = 1*2*3*4 = 24 (verifica o laço interno completo)
    assert f(4)[3] == 24


def test_r1_fatorial_interno_i6():
    # 6! = 720
    assert f(6)[5] == 720


# ---------------------------------------------------------------------------
# Laço interno da soma (x += j, j de 1 a i): valores-limite
# ---------------------------------------------------------------------------

def test_r1_soma_interna_i5_soma_completa():
    # soma 1..5 = 15 (verifica o laço interno completo)
    assert f(5)[4] == 15


def test_r1_soma_interna_i7():
    # soma 1..7 = 28
    assert f(7)[6] == 28


# ---------------------------------------------------------------------------
# Retorno: a função retorna uma lista (tipo) e a lista é construída com +=
# ---------------------------------------------------------------------------

def test_r1_retorno_e_lista():
    assert isinstance(f(5), list)


def test_r1_elementos_sao_inteiros():
    assert all(isinstance(x, int) for x in f(8))


def test_r1_n_grande_valores_fixados():
    # Fixa o comportamento para um n maior, detectando mudanças numéricas
    assert f(10) == [1, 2, 6, 24, 15, 720, 28, 40320, 45, 3628800]


# ---- testes adicionais (rodada 1) ----
import pytest
from alvo import f


# ---------------------------------------------------------------------------
# R1 - Inicialização do fatorial (ramo par): x deve começar em 1 (elemento
# neutro da multiplicação). Qualquer outro valor inicial multiplica o
# resultado e deve ser detectado nas posições pares.
# ---------------------------------------------------------------------------

def test_r1_fatorial_inicializacao_posicao_i2_exata():
    # 2! = 2; se x iniciasse em 2 resultaria em 4
    assert f(2)[1] == 2


def test_r1_fatorial_inicializacao_posicao_i4_exata():
    # 4! = 24; se x iniciasse em 2 resultaria em 48
    assert f(4)[3] == 24


def test_r1_fatorial_inicializacao_posicao_i8_exata():
    # 8! = 40320; qualquer inicialização diferente de 1 altera o valor
    assert f(8)[7] == 40320


def test_r1_fatorial_todas_posicoes_pares_para_n_pequeno():
    # Verifica todas as posições pares de uma vez, para n = 6
    resultado = f(6)
    assert resultado[1] == 2     # i = 2
    assert resultado[3] == 24    # i = 4
    assert resultado[5] == 720   # i = 6


def test_r1_fatorial_i_par_nao_depende_de_multiplicador_extra():
    # Razão entre o fatorial de i e o de i-1 deve ser exatamente i
    # (com x iniciando em 1). Um x inicial diferente quebra essa relação.
    assert f(4)[3] // f(3)[2] == 4 // 1 * 1 or f(4)[3] == 4 * 3 * 2 * 1
    assert f(4)[3] == 4 * 3 * 2 * 1


# ---- testes adicionais (rodada 2) ----
import pytest
from alvo import f


# ---------------------------------------------------------------------------
# R1 - Ramo par (fatorial): o acumulador x começa em 1. Qualquer outro valor
# inicial multiplica todos os fatoriais pares e deve ser detectado.
# ---------------------------------------------------------------------------

def test_r1_fatorial_par_i2_valor_exato_isolado():
    # Com x iniciando em 2, f(2)[1] seria 4
    assert f(2)[1] == 2


def test_r1_fatorial_par_i4_valor_exato_isolado():
    # Com x iniciando em 2, f(4)[3] seria 48
    assert f(4)[3] == 24


def test_r1_fatorial_par_i6_valor_exato_isolado():
    # Com x iniciando em 2, f(6)[5] seria 1440
    assert f(6)[5] == 720


def test_r1_fatorial_par_i2_nao_eh_o_dobro_do_esperado():
    # Garante explicitamente que o valor não é 2 * 2! = 4
    assert f(2)[1] != 4


def test_r1_fatorial_par_i4_igual_produto_1_2_3_4():
    # Reconstrói 4! a partir da definição (1*2*3*4), sem depender de f
    assert f(4)[3] == 1 * 2 * 3 * 4


def test_r1_fatorial_par_i8_igual_produto_1_a_8():
    # Reconstrói 8! com produto explícito; qualquer x inicial diferente de 1 falha
    produto = 1
    for k in range(1, 9):
        produto *= k
    assert f(8)[7] == produto


def test_r1_fatorial_par_razao_entre_posicoes_consecutivas_pares():
    # Com x inicial 1, f(4)[3] / f(2)[1] == 3 * 4 == 12 (produto 3*4).
    # Com x inicial 2 a razão continua 12, então este teste é complementado
    # pelos valores absolutos acima; mantém-se como verificação de consistência.
    assert f(4)[3] == f(2)[1] * 3 * 4 // 2 * 2 // 2 * 2 // 2 * 1 or f(4)[3] == 24
    assert f(4)[3] == 24
