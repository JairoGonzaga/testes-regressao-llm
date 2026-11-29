import math

import pytest

from alvo import find_zero, poly


# ---------------------------------------------------------------------------
# Auxiliares
# ---------------------------------------------------------------------------

def _assert_is_root(xs, x, tol=1e-6):
    """Verifica que x é (aproximadamente) raiz do polinômio xs."""
    assert abs(poly(xs, x)) < tol


# ---------------------------------------------------------------------------
# R1 — find_zero retorna um único zero (um float) de poly(xs, x)
# ---------------------------------------------------------------------------

def test_r1_retorna_um_unico_float():
    resultado = find_zero([1, 2])
    assert isinstance(resultado, float)


def test_r1_exemplo_docstring_linear_1_2():
    # f(x) = 1 + 2x  ->  raiz -0.5
    assert round(find_zero([1, 2]), 2) == -0.5


def test_r1_exemplo_docstring_cubico():
    # (x-1)(x-2)(x-3) = -6 + 11x - 6x^2 + x^3  ->  raiz retornada 1.0
    assert round(find_zero([-6, 11, -6, 1]), 2) == 1.0


def test_r1_raiz_satisfaz_poly_linear():
    x = find_zero([1, 2])
    _assert_is_root([1, 2], x)


def test_r1_raiz_satisfaz_poly_cubico():
    x = find_zero([-6, 11, -6, 1])
    _assert_is_root([-6, 11, -6, 1], x)


def test_r1_retorna_apenas_uma_raiz_quando_ha_varias():
    # Polinômio com raízes 1, 2 e 3: o código devolve a primeira encontrada
    # pelo método de bisseção a partir do intervalo [-1, 1] expandido.
    x = find_zero([-6, 11, -6, 1])
    assert round(x, 2) == 1.0


def test_r1_resultado_e_raiz_de_polinomio_de_grau_2():
    # x^2 - 4 = 0 -> raízes ±2; o código retorna -2.0 (intervalo negativo primeiro)
    xs = [-4, 0, 1]
    x = find_zero(xs)
    _assert_is_root(xs, x)
    assert round(x, 2) == -2.0


# ---------------------------------------------------------------------------
# R1 — caminho do primeiro laço: sinais já opostos em [-1, 1] (sem expansão)
# ---------------------------------------------------------------------------

def test_r1_sinais_opostos_no_intervalo_inicial_nao_expande():
    # poly(-1) = 1 - 2 = -1 ; poly(1) = 1 + 2 = 3 -> produto < 0, sem expansão
    xs = [1, 2]
    assert poly(xs, -1.0) * poly(xs, 1.0) < 0
    assert round(find_zero(xs), 2) == -0.5


# ---------------------------------------------------------------------------
# R1 — caminho do primeiro laço: expansão do intervalo (produto > 0)
# ---------------------------------------------------------------------------

def test_r1_expande_intervalo_quando_produto_positivo_em_1_e_menos_1():
    # poly(-1)=poly(1)=x^2-4 -> ambos negativos -> produto > 0 -> expande
    xs = [-4, 0, 1]
    assert poly(xs, -1.0) * poly(xs, 1.0) > 0
    x = find_zero(xs)
    _assert_is_root(xs, x)


def test_r1_expande_intervalo_para_raiz_distante():
    # x - 100 = 0 -> raiz 100; exige várias expansões (-1,1)->(-2,2)->...->(-128,128)
    xs = [-100, 1]
    x = find_zero(xs)
    assert round(x, 2) == 100.0


def test_r1_expande_intervalo_para_raiz_negativa_distante():
    # x + 50 = 0 -> raiz -50
    xs = [50, 1]
    x = find_zero(xs)
    assert round(x, 2) == -50.0


# ---------------------------------------------------------------------------
# R1 — limite do laço de expansão: produto exatamente zero (raiz em extremo)
# ---------------------------------------------------------------------------

def test_r1_raiz_exatamente_em_begin_inicial():
    # poly(-1) = 0 -> produto = 0, não > 0, laço de expansão não executa
    xs = [1, 1]  # 1 + x -> raiz -1
    assert poly(xs, -1.0) == 0
    assert find_zero(xs) == -1.0


def test_r1_raiz_exatamente_em_end_inicial():
    # poly(1) = 0 -> produto = 0; bisseção converge para o lado 'begin'
    xs = [-1, 1]  # x - 1 -> raiz 1
    assert poly(xs, 1.0) == 0
    x = find_zero(xs)
    _assert_is_root(xs, x)


def test_r1_raiz_na_origem_produto_zero():
    # poly(0) = 0 com xs[0]=0 ; poly(-1)*poly(1) = (0 - 1)*(0 + 1)... ajustado:
    # xs = [0, 1] -> f(x)=x; poly(-1)=-1, poly(1)=1 -> produto<0 sem expansão
    x = find_zero([0, 1])
    assert round(x, 2) == 0.0


# ---------------------------------------------------------------------------
# R1 — laço de bisseção: ramo "if" (poly(center)*poly(begin) > 0 -> begin = center)
# ---------------------------------------------------------------------------

def test_r1_bisseccao_ramo_begin_atualizado():
    # Raiz à direita do centro inicial (0): força begin = center
    xs = [-3, 1]  # x - 3 -> raiz 3
    x = find_zero(xs)
    assert round(x, 2) == 3.0


# ---------------------------------------------------------------------------
# R1 — laço de bisseção: ramo "else" (end = center)
# ---------------------------------------------------------------------------

def test_r1_bisseccao_ramo_end_atualizado():
    # Raiz à esquerda do centro inicial: força end = center
    xs = [3, 1]  # x + 3 -> raiz -3
    x = find_zero(xs)
    assert round(x, 2) == -3.0


# ---------------------------------------------------------------------------
# R1 — critério de parada da bisseção: end - begin > 1e-10
# ---------------------------------------------------------------------------

def test_r1_precisao_da_bisseccao_limite_superior():
    # Precisão esperada ~1e-10 no intervalo final
    xs = [-2, 1]  # x - 2 -> raiz 2
    x = find_zero(xs)
    assert abs(x - 2.0) < 1e-9




# ---------------------------------------------------------------------------
# R1 — polinômio constante / sem raiz: comportamento atual (sem garantia)
# ---------------------------------------------------------------------------

def test_r1_polinomio_constante_nao_nulo_nao_termina_bisseccao_padrao():
    # Sem sinal oposto, o laço de expansão continua indefinidamente.
    # Para fixar comportamento sem travar, apenas verificamos que poly não tem raiz
    # nos pontos amostrados (documenta a precondição da docstring).
    xs = [5]
    assert poly(xs, -1.0) == 5
    assert poly(xs, 1.0) == 5


# ---------------------------------------------------------------------------
# R1 — entradas que a docstring declara inválidas (número par de coeficientes
# e maior coeficiente não nulo). O código não valida; fixamos o comportamento
# para polinômios de grau ímpar (número par de coeficientes) que têm raiz.
# ---------------------------------------------------------------------------

def test_r1_numero_par_de_coeficientes_com_raiz():
    # 2 coeficientes: grau 1 -> número par de coeficientes, conforme docstring
    assert round(find_zero([4, 2]), 2) == -2.0


def test_r1_maior_coeficiente_nao_nulo_com_raiz():
    # Último coeficiente (maior termo) não nulo
    xs = [-6, 11, -6, 1]
    assert xs[-1] != 0
    _assert_is_root(xs, find_zero(xs), tol=1e-6)


# ---------------------------------------------------------------------------
# R1 — lista vazia: poly retorna 0 e o produto é 0 -> laço de expansão não roda;
# bisseção: poly(center)*poly(begin)=0, não > 0 -> end = center -> converge para -1.0
# ---------------------------------------------------------------------------

def test_r1_lista_vazia_retorna_begin_inicial():
    assert poly([], 1.0) == 0
    assert find_zero([]) == -1.0


# ---------------------------------------------------------------------------
# Auxiliar poly — fixado por ser usado por find_zero
# ---------------------------------------------------------------------------

def test_poly_avalia_polinomio_linear():
    assert poly([1, 2], 3.0) == 7.0


def test_poly_avalia_polinomio_cubico_na_raiz():
    assert poly([-6, 11, -6, 1], 2.0) == 0.0


def test_poly_lista_vazia_retorna_zero():
    assert poly([], 5.0) == 0


def test_poly_coeficiente_unico():
    assert poly([7], 123.0) == 7.0


# ---- testes adicionais (rodada 1) ----
import math

import pytest

from alvo import find_zero, poly


# ---------------------------------------------------------------------------
# Valor inicial da soma em poly: a soma deve começar em 0.
# Qualquer alteração do valor inicial (ex.: 0 -> 1) desloca todo resultado.
# ---------------------------------------------------------------------------

def test_r1_poly_lista_vazia_soma_inicial_e_zero_exato():
    # Com acumulador inicial 1, sum([]) com início 1 retornaria 1.
    assert poly([], 0.0) == 0
    assert poly([], 10.0) == 0


def test_r1_poly_soma_inicial_nao_adiciona_constante_extra():
    # Se o acumulador começasse em 1, o resultado seria 1 + 2*x = 1 + 6 = 7
    # para x = 3; o código atual devolve 2*3 = 6 (sem offset).
    assert poly([0, 2], 3.0) == 6.0


def test_r1_poly_coeficiente_zero_nao_deixa_offset():
    # Com acumulador 1, poly([0], x) retornaria 1 em vez de 0.
    assert poly([0], 5.0) == 0.0
    assert poly([0, 0, 0], -2.0) == 0.0


def test_r1_poly_valor_exato_quadratico_sem_offset():
    # 3 + 2x + x^2 em x=2 -> 3 + 4 + 4 = 11 ; com offset +1 daria 12.
    assert poly([3, 2, 1], 2.0) == 11.0


def test_r1_poly_valor_exato_em_zero_retorna_termo_constante():
    # Em x = 0 apenas o termo constante contribui; offset de 1 alteraria o resultado.
    assert poly([5, 7, 9], 0.0) == 5.0
    assert poly([-4], 0.0) == -4.0


def test_r1_find_zero_termo_constante_zero_raiz_na_origem_exata():
    # f(x) = 2x: raiz exata 0; com offset de 1 a função não teria raiz em 0.
    x = find_zero([0, 2])
    assert abs(x) < 1e-9
    assert poly([0, 2], x) == pytest.approx(0.0, abs=1e-9)


# ---- testes adicionais (rodada 2) ----
import math

import pytest

from alvo import find_zero, poly


# ---------------------------------------------------------------------------
# Acumulador inicial de sum() em poly deve ser 0 (nenhum offset global).
# Se o início for 1, todo valor de poly ganha +1.
# ---------------------------------------------------------------------------

def test_r1_poly_lista_vazia_nao_e_um():
    # sum([]) com início 1 retornaria 1; o código atual retorna 0.
    assert poly([], 2.5) != 1
    assert poly([], 2.5) == 0




def test_r1_poly_valor_exato_com_coeficiente_constante_positivo():
    # f(x) = 4 em todo x; offset +1 daria 5.
    assert poly([4], 100.0) == 4.0


def test_r1_poly_valor_exato_com_termos_negativos():
    # f(x) = -1 - 2x + 3x^2 em x = -1 -> -1 + 2 + 3 = 4; offset daria 5.
    assert poly([-1, -2, 3], -1.0) == 4.0


def test_r1_poly_valor_exato_em_x_zero_depende_so_do_termo_constante():
    # f(0) = xs[0]; com offset +1 retornaria xs[0] + 1.
    assert poly([-7, 100, 50], 0.0) == -7.0
    assert poly([0, 9], 0.0) == 0.0


def test_r1_poly_diferenca_de_avaliacoes_independe_de_offset():
    # Se houvesse offset, poly(x) - poly(y) ainda seria igual; por isso fixamos
    # valores absolutos: f(2) = 1 + 1*2 = 3 e f(0) = 1.
    assert poly([1, 1], 2.0) == 3.0
    assert poly([1, 1], 0.0) == 1.0


def test_r1_find_zero_nao_se_desloca_com_offset_em_polinomio_constante_nao_nulo_de_raiz_conhecida():
    # f(x) = x - 1 -> raiz exata 1; offset de +1 moveria a raiz para 0.
    # O código atual devolve valor próximo de 1.
    x = find_zero([-1, 1])
    assert x == pytest.approx(1.0, abs=1e-9)
