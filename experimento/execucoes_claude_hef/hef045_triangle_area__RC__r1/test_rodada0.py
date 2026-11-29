import pytest

from alvo import triangle_area


# R1 - Área de triângulo = (base * altura) / 2.0, conforme docstring (exemplo 5, 3 -> 7.5)

def test_r1_exemplo_da_docstring():
    assert triangle_area(5, 3) == 7.5


def test_r1_retorna_float():
    resultado = triangle_area(5, 3)
    assert isinstance(resultado, float)


def test_r1_divisao_por_dois_gera_float_mesmo_com_produto_par():
    assert triangle_area(4, 2) == 4.0
    assert isinstance(triangle_area(4, 2), float)


def test_r1_produto_impar_resulta_em_meio():
    assert triangle_area(3, 3) == 4.5


def test_r1_base_um_altura_um():
    assert triangle_area(1, 1) == 0.5


def test_r1_base_zero():
    assert triangle_area(0, 10) == 0.0


def test_r1_altura_zero():
    assert triangle_area(10, 0) == 0.0


def test_r1_ambos_zero():
    assert triangle_area(0, 0) == 0.0


def test_r1_valores_grandes():
    assert triangle_area(1000000, 2000000) == 1000000000000.0


def test_r1_valores_fracionarios():
    assert triangle_area(2.5, 4) == 5.0
    assert triangle_area(1.5, 3.0) == 2.25


def test_r1_negativo_na_base_retorna_negativo():
    # Comportamento atual: não há validação; o cálculo segue a fórmula
    assert triangle_area(-5, 3) == -7.5


def test_r1_negativo_na_altura_retorna_negativo():
    assert triangle_area(5, -3) == -7.5


def test_r1_ambos_negativos_retorna_positivo():
    assert triangle_area(-5, -3) == 7.5


def test_r1_tipos_mistos_inteiro_e_float():
    assert triangle_area(5, 3.0) == 7.5
    assert triangle_area(5.0, 3) == 7.5


def test_r1_entrada_nao_numerica_levanta_type_error():
    # Comportamento atual: a multiplicação de str por int não é suportada na divisão
    with pytest.raises(TypeError):
        triangle_area("5", 3)


def test_r1_none_levanta_type_error():
    with pytest.raises(TypeError):
        triangle_area(None, 3)


def test_r1_argumentos_faltantes_levantam_type_error():
    with pytest.raises(TypeError):
        triangle_area(5)
