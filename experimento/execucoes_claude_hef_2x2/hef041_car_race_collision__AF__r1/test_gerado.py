import pytest

from alvo import car_race_collision


# R1 — Comportamento descrito na docstring:
# n carros andam da esquerda para a direita e, simultaneamente, n carros andam
# da direita para a esquerda. Todos têm a mesma velocidade. Cada carro que vai
# para a direita colide com cada carro que vai para a esquerda exatamente uma
# vez (os carros são indestrutíveis e seguem em frente), logo o número de
# colisões é n * n.


def test_r1_n_zero_retorna_zero_colisoes():
    # Fronteira inferior: sem carros não há colisões.
    assert car_race_collision(0) == 0


def test_r1_n_um_retorna_uma_colisao():
    # Um carro para cada lado colide exatamente uma vez.
    assert car_race_collision(1) == 1


def test_r1_n_dois_retorna_quatro_colisoes():
    assert car_race_collision(2) == 4


def test_r1_n_tres_retorna_nove_colisoes():
    assert car_race_collision(3) == 9


def test_r1_n_grande_segue_produto_n_vezes_n():
    # Verifica a regra para um valor maior, sem depender de valores fixos pequenos.
    n = 100
    assert car_race_collision(n) == n * n


@pytest.mark.parametrize("n", [1, 2, 5, 10, 25])
def test_r1_resultado_e_quadrado_de_n(n):
    # Cada par (carro indo à direita, carro indo à esquerda) colide uma vez.
    assert car_race_collision(n) == n * n
