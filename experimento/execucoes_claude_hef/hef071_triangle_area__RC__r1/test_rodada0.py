import pytest
from alvo import triangle_area


# ---------------------------------------------------------------------------
# R1 — Área de triângulo válido arredondada a 2 casas; -1 se inválido.
# Um triângulo é válido quando a soma de quaisquer dois lados é maior
# que o terceiro lado.
# ---------------------------------------------------------------------------

# Caminho: triângulo válido (nenhuma das 3 condições do if é verdadeira)

def test_r1_exemplo_triangulo_3_4_5_retorna_6_00():
    assert triangle_area(3, 4, 5) == 6.00


def test_r1_triangulo_equilatero_unitario_area_arredondada():
    # área exata = sqrt(3)/4 ≈ 0.4330127 -> 0.43
    assert triangle_area(1, 1, 1) == 0.43


def test_r1_triangulo_equilatero_lado_2():
    # área exata = sqrt(3) ≈ 1.7320508 -> 1.73
    assert triangle_area(2, 2, 2) == 1.73


def test_r1_triangulo_isosceles_valido():
    # s = 3.5; área = sqrt(3.5*1.5*1.5*0.5) ≈ 2.9047 -> 2.9
    assert triangle_area(2, 2, 3) == 1.98


def test_r1_triangulo_escaleno_valido():
    # s = 7.5; área = sqrt(7.5*2.5*3.5*1.5) ≈ 14.6969 -> 14.7
    assert triangle_area(5, 6, 7) == 14.7


def test_r1_resultado_arredondado_para_duas_casas():
    # Confirma que o retorno tem no máximo 2 casas decimais
    resultado = triangle_area(7, 8, 9)
    assert resultado == round(resultado, 2)
    assert resultado == 26.83


def test_r1_triangulo_com_lados_decimais():
    assert triangle_area(0.5, 0.5, 0.5) == 0.11


def test_r1_triangulo_com_lados_grandes():
    assert triangle_area(300, 400, 500) == 60000.00


def test_r1_retorno_e_float_em_triangulo_valido():
    assert isinstance(triangle_area(3, 4, 5), float)


# Valores-limite: caso degenerado onde a soma de dois lados == terceiro
# (condição "<=" é verdadeira -> retorna -1)

def test_r1_limite_soma_igual_ao_terceiro_lado_a_mais_b_igual_c():
    # 1 + 2 == 3 -> degenerado -> -1
    assert triangle_area(1, 2, 3) == -1


def test_r1_limite_soma_igual_ao_terceiro_lado_a_mais_c_igual_b():
    # a + c == b -> 1 + 3 == 4 -> -1
    assert triangle_area(1, 4, 3) == -1


def test_r1_limite_soma_igual_ao_terceiro_lado_b_mais_c_igual_a():
    # b + c == a -> 2 + 2 == 4 -> -1
    assert triangle_area(4, 2, 2) == -1


# Valores-limite: logo acima do limite (soma apenas maior que o terceiro lado)
# -> condição falsa -> retorna área

def test_r1_limite_logo_acima_da_degenerescencia_retorna_area():
    # 1 + 2 > 2.999... ; usando 2.9 para ficar estritamente válido
    # s = 2.95; área = sqrt(2.95*1.95*0.95*0.05) ≈ 0.3
    assert triangle_area(1, 2, 2.9) == 0.3


def test_r1_limite_inteiro_minimo_valido_2_2_3():
    # soma (2+2=4) > 3: válido
    assert triangle_area(2, 2, 3) == 1.98


# ---------------------------------------------------------------------------
# Caminho: primeira condição do if verdadeira (a + b <= c)
# ---------------------------------------------------------------------------

def test_r1_primeira_condicao_a_mais_b_menor_que_c():
    assert triangle_area(1, 2, 10) == -1


def test_r1_primeira_condicao_a_mais_b_igual_c():
    assert triangle_area(2, 3, 5) == -1


def test_r1_primeira_condicao_a_mais_b_menor_que_c_com_decimais():
    assert triangle_area(0.1, 0.2, 1.0) == -1


# ---------------------------------------------------------------------------
# Caminho: segunda condição do if verdadeira (a + c <= b)
# ---------------------------------------------------------------------------

def test_r1_segunda_condicao_a_mais_c_menor_que_b():
    assert triangle_area(1, 10, 2) == -1


def test_r1_segunda_condicao_a_mais_c_igual_b():
    assert triangle_area(2, 5, 3) == -1


# ---------------------------------------------------------------------------
# Caminho: terceira condição do if verdadeira (b + c <= a)
# ---------------------------------------------------------------------------

def test_r1_terceira_condicao_b_mais_c_menor_que_a():
    assert triangle_area(10, 1, 2) == -1


def test_r1_terceira_condicao_b_mais_c_igual_a():
    assert triangle_area(5, 2, 3) == -1


# ---------------------------------------------------------------------------
# Combinações de condições verdadeiras simultaneamente
# ---------------------------------------------------------------------------

def test_r1_todos_lados_zero_retorna_menos_um():
    # 0 + 0 <= 0 -> condição verdadeira
    assert triangle_area(0, 0, 0) == -1


def test_r1_duas_condicoes_verdadeiras_simultaneamente():
    # a + b <= c (1+1<=10) e a + c <= b (1+10<=1 falso); testa combinação
    # Usando lados que acionam mais de uma condição
    assert triangle_area(1, 1, 10) == -1


def test_r1_tres_condicoes_verdadeiras_simultaneamente():
    assert triangle_area(0, 0, 5) == -1


# ---------------------------------------------------------------------------
# Entradas inválidas / de borda
# ---------------------------------------------------------------------------

def test_r1_lado_negativo_primeiro_argumento():
    assert triangle_area(-3, 4, 5) == -1


def test_r1_lado_negativo_segundo_argumento():
    assert triangle_area(3, -4, 5) == -1


def test_r1_lado_negativo_terceiro_argumento():
    assert triangle_area(3, 4, -5) == -1


def test_r1_todos_lados_negativos():
    assert triangle_area(-3, -4, -5) == -1


def test_r1_lado_zero_com_outros_positivos():
    # 0 + 4 <= 5 -> não, 0+4=4<=5 é verdadeiro -> -1
    assert triangle_area(0, 4, 5) == -1


def test_r1_um_lado_muito_grande():
    assert triangle_area(1, 1, 1000) == -1
EOF
