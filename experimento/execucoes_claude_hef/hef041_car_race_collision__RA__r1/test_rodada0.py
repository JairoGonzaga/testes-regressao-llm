import pytest

from alvo import car_race_collision


# R1: o número de colisões é n**2 (cada um dos n carros da esquerda para a direita
# colide com cada um dos n carros da direita para a esquerda, uma única vez).


def test_r1_n_zero_retorna_zero():
    # Valor-limite inferior: sem carros, não há colisões.
    assert car_race_collision(0) == 0


def test_r1_n_um_retorna_um():
    # Menor caso com colisão: um carro de cada lado.
    assert car_race_collision(1) == 1


def test_r1_n_dois_retorna_quatro():
    assert car_race_collision(2) == 4


def test_r1_n_tres_retorna_nove():
    assert car_race_collision(3) == 9


def test_r1_n_dez_retorna_cem():
    assert car_race_collision(10) == 100


def test_r1_n_grande_retorna_quadrado_exato():
    # Valor grande para fixar o comportamento sem arredondamento.
    assert car_race_collision(1000) == 1_000_000


def test_r1_resultado_cresce_quadraticamente():
    # Fixa a forma quadrática: f(n) = n**2 para uma sequência de valores.
    esperados = {n: n * n for n in range(0, 21)}
    for n, esperado in esperados.items():
        assert car_race_collision(n) == esperado


def test_r1_n_um_a_mais_que_quadrado_anterior():
    # Diferença entre valores consecutivos: f(n) - f(n-1) == 2n - 1.
    for n in range(1, 15):
        assert car_race_collision(n) - car_race_collision(n - 1) == 2 * n - 1


def test_r1_valor_retornado_e_inteiro():
    # O código devolve int (potência inteira de int).
    resultado = car_race_collision(5)
    assert isinstance(resultado, int)
    assert resultado == 25


def test_r1_n_negativo_retorna_quadrado_positivo():
    # Entrada fora do domínio: o código não valida e devolve n**2.
    # Fixado como comportamento atual.
    assert car_race_collision(-1) == 1
    assert car_race_collision(-3) == 9


def test_r1_n_float_retorna_float():
    # Entrada não inteira: o código não valida tipo e devolve n**2 em float.
    assert car_race_collision(2.0) == 4.0
    assert car_race_collision(1.5) == 2.25


def test_r1_n_none_levanta_type_error():
    # Entrada inválida: None não suporta a operação de potência.
    with pytest.raises(TypeError):
        car_race_collision(None)


def test_r1_n_string_levanta_type_error():
    # Entrada inválida: string não suporta ** com int.
    with pytest.raises(TypeError):
        car_race_collision("3")
