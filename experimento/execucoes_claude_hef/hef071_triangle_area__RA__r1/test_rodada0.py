import pytest
from alvo import triangle_area


# ---------------------------------------------------------------------------
# R1 - Triângulo válido: retorna a área arredondada em 2 casas decimais
# ---------------------------------------------------------------------------

def test_r1_triangulo_3_4_5_area_6_00():
    # Exemplo da docstring
    assert triangle_area(3, 4, 5) == 6.00


def test_r1_triangulo_equilatero_area_arredondada():
    # Equilátero de lado 2: sqrt(3) ~ 1.7320508 -> 1.73
    assert triangle_area(2, 2, 2) == 1.73


def test_r1_triangulo_isosceles_area_arredondada():
    # Isósceles 5, 5, 6: área = 12.0
    assert triangle_area(5, 5, 6) == 12.0


def test_r1_resultado_arredondado_duas_casas():
    # Triângulo 2, 3, 4: área ~ 2.9047... -> 2.9
    resultado = triangle_area(2, 3, 4)
    assert resultado == round(resultado, 2)
    assert resultado == 2.9


def test_r1_ordem_dos_lados_nao_altera_resultado():
    assert triangle_area(3, 4, 5) == triangle_area(5, 4, 3)
    assert triangle_area(3, 4, 5) == triangle_area(4, 5, 3)


def test_r1_triangulo_com_lados_decimais():
    # 1.5, 2.0, 2.5 é triângulo retângulo: área = 1.5
    assert triangle_area(1.5, 2.0, 2.5) == 1.5


def test_r1_retorno_e_float():
    assert isinstance(triangle_area(3, 4, 5), float)


# ---------------------------------------------------------------------------
# R1 - Triângulo inválido: retorna -1
# ---------------------------------------------------------------------------

def test_r1_exemplo_docstring_invalido_retorna_menos_1():
    # Exemplo da docstring
    assert triangle_area(1, 2, 10) == -1


# ---------------------------------------------------------------------------
# Caminho 1 do if: a + b <= c  (limite: igualdade e um pouco acima)
# ---------------------------------------------------------------------------

def test_r1_condicao_a_mais_b_menor_que_c_retorna_menos_1():
    assert triangle_area(1, 2, 4) == -1


def test_r1_condicao_a_mais_b_igual_c_retorna_menos_1():
    # Limite: soma igual ao terceiro lado (degenerado)
    assert triangle_area(1, 2, 3) == -1


def test_r1_condicao_a_mais_b_maior_que_c_nao_invalida():
    # Limite logo acima: 1 + 2 > 2.999 -> válido
    assert triangle_area(1, 2, 2.999) != -1


# ---------------------------------------------------------------------------
# Caminho 2 do if: a + c <= b  (limite: igualdade e um pouco acima)
# ---------------------------------------------------------------------------

def test_r1_condicao_a_mais_c_menor_que_b_retorna_menos_1():
    assert triangle_area(1, 10, 2) == -1


def test_r1_condicao_a_mais_c_igual_b_retorna_menos_1():
    # Limite: 1 + 3 == 4
    assert triangle_area(1, 4, 3) == -1


def test_r1_condicao_a_mais_c_maior_que_b_nao_invalida():
    assert triangle_area(1, 2.999, 2) != -1


# ---------------------------------------------------------------------------
# Caminho 3 do if: b + c <= a  (limite: igualdade e um pouco acima)
# ---------------------------------------------------------------------------

def test_r1_condicao_b_mais_c_menor_que_a_retorna_menos_1():
    assert triangle_area(10, 1, 2) == -1


def test_r1_condicao_b_mais_c_igual_a_retorna_menos_1():
    # Limite: 2 + 3 == 5
    assert triangle_area(5, 2, 3) == -1


def test_r1_condicao_b_mais_c_maior_que_a_nao_invalida():
    assert triangle_area(2.999, 1, 2) != -1


# ---------------------------------------------------------------------------
# Entradas degeneradas e inválidas tratadas pelo código atual
# ---------------------------------------------------------------------------

def test_r1_lados_zero_retornam_menos_1():
    # 0 + 0 <= 0 -> -1
    assert triangle_area(0, 0, 0) == -1


def test_r1_um_lado_zero_retorna_menos_1():
    assert triangle_area(0, 3, 3) == -1


def test_r1_lado_negativo_retorna_menos_1():
    assert triangle_area(-1, 2, 2) == -1


def test_r1_todos_negativos_retornam_menos_1():
    assert triangle_area(-3, -4, -5) == -1


def test_r1_lado_nulo_com_outro_negativo_retorna_menos_1():
    assert triangle_area(-1, 1, 0) == -1


# ---------------------------------------------------------------------------
# Regra de fallback: a condição combinada usa "or"; cada uma das três
# condições isoladamente deve bastar para retornar -1
# ---------------------------------------------------------------------------

@pytest.mark.parametrize(
    "a, b, c",
    [
        (1, 2, 10),   # só a + b <= c
        (1, 10, 2),   # só a + c <= b
        (10, 1, 2),   # só b + c <= a
    ],
)
def test_r1_qualquer_condicao_isolada_invalida_triangulo(a, b, c):
    assert triangle_area(a, b, c) == -1


# ---------------------------------------------------------------------------
# Parametrizados: triângulos válidos com área conhecida
# ---------------------------------------------------------------------------

@pytest.mark.parametrize(
    "a, b, c, esperado",
    [
        (3, 4, 5, 6.00),
        (5, 5, 6, 12.0),
        (2, 2, 2, 1.73),
        (2, 3, 4, 2.9),
        (1.5, 2.0, 2.5, 1.5),
    ],
)
def test_r1_areas_validas_parametrizadas(a, b, c, esperado):
    assert triangle_area(a, b, c) == esperado
