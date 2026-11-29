import pytest
from alvo import triangle_area


# R1 — Área de triângulo = (base * altura) / 2, conforme exemplo da docstring.

def test_r1_exemplo_da_docstring():
    # Exemplo explícito da especificação: triangle_area(5, 3) == 7.5
    assert triangle_area(5, 3) == 7.5


def test_r1_base_e_altura_inteiras_resultado_par():
    # (4 * 6) / 2 = 12
    assert triangle_area(4, 6) == 12


def test_r1_resultado_fracionario():
    # (3 * 3) / 2 = 4.5
    assert triangle_area(3, 3) == 4.5


def test_r1_ordem_dos_argumentos_base_altura():
    # A área depende de base * altura; trocar a ordem não altera o produto.
    assert triangle_area(3, 5) == triangle_area(5, 3)


def test_r1_base_zero_resulta_em_area_zero():
    # Valor-limite: (0 * h) / 2 = 0
    assert triangle_area(0, 10) == 0


def test_r1_altura_zero_resulta_em_area_zero():
    # Valor-limite: (b * 0) / 2 = 0
    assert triangle_area(10, 0) == 0


def test_r1_valores_decimais():
    # (2.5 * 4.0) / 2 = 5.0
    assert triangle_area(2.5, 4.0) == pytest.approx(5.0)


def test_r1_valores_unitarios():
    # (1 * 1) / 2 = 0.5
    assert triangle_area(1, 1) == 0.5
