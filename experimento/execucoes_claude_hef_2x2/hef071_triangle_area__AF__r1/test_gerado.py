import pytest
from alvo import triangle_area


# R1 — Área de triângulo válido arredondada a 2 casas decimais
# Triângulo é válido quando a soma de quaisquer dois lados é maior que o terceiro.

def test_r1_exemplo_triangulo_3_4_5():
    # Exemplo da docstring: triangle_area(3, 4, 5) == 6.00
    assert triangle_area(3, 4, 5) == 6.00


def test_r1_exemplo_triangulo_invalido_1_2_10():
    # Exemplo da docstring: triangle_area(1, 2, 10) == -1
    assert triangle_area(1, 2, 10) == -1


def test_r1_resultado_arredondado_a_2_casas_decimais():
    # Triângulo 2, 2, 2: área = sqrt(3) ≈ 1.7320508... -> 1.73
    assert triangle_area(2, 2, 2) == 1.73


def test_r1_ordem_dos_lados_nao_altera_resultado():
    # Mesmo triângulo com lados em ordens diferentes
    assert triangle_area(5, 3, 4) == 6.00
    assert triangle_area(4, 5, 3) == 6.00


def test_r1_fronteira_soma_igual_ao_terceiro_lado_e_invalido():
    # 1 + 2 == 3: soma não é estritamente maior que o terceiro lado
    assert triangle_area(1, 2, 3) == -1


def test_r1_fronteira_soma_maior_que_terceiro_lado_e_valido():
    # 1 + 2 > 2.9 e demais somas também maiores: triângulo válido
    # Área de (2, 2, 2.9) arredondada a 2 casas
    resultado = triangle_area(2, 2, 2.9)
    assert resultado != -1
    assert resultado == round(resultado, 2)


def test_r1_invalido_quando_um_dos_lados_domina_os_outros():
    # 1 + 1 < 10 em qualquer par que envolva o lado maior
    assert triangle_area(1, 1, 10) == -1
    assert triangle_area(10, 1, 1) == -1
    assert triangle_area(1, 10, 1) == -1


def test_r1_triangulo_equilatero_valido():
    # Lado 4: área = sqrt(3)/4 * 16 = 4*sqrt(3) ≈ 6.928 -> 6.93
    assert triangle_area(4, 4, 4) == 6.93


def test_r1_triangulo_isosceles_valido():
    # Base 6, lados 5: altura 4, área = 12.00
    assert triangle_area(5, 5, 6) == 12.00


def test_r1_lados_com_decimais_validos():
    # Triângulo 1.5, 2.0, 2.5 é retângulo: área = 1.5 * 2.0 / 2 = 1.5
    assert triangle_area(1.5, 2.0, 2.5) == 1.50


def test_r1_lados_com_decimais_invalidos():
    # 0.5 + 0.5 == 1.0: não é estritamente maior
    assert triangle_area(0.5, 0.5, 1.0) == -1
