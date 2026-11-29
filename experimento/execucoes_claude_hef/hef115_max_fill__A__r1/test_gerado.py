import pytest
from alvo import max_fill


# R1 — Exemplos da docstring

def test_r1_exemplo_1():
    # Exemplo 1: cada linha é um poço; bucket_capacity = 1 -> 6 descidas
    grid = [[0, 0, 1, 0], [0, 1, 0, 0], [1, 1, 1, 1]]
    assert max_fill(grid, 1) == 6


def test_r1_exemplo_2():
    # Exemplo 2: bucket_capacity = 2 -> 5 descidas
    grid = [[0, 0, 1, 1], [0, 0, 0, 0], [1, 1, 1, 1], [0, 1, 1, 1]]
    assert max_fill(grid, 2) == 5


def test_r1_exemplo_3_sem_agua():
    # Exemplo 3: grade sem água -> 0 descidas
    grid = [[0, 0, 0], [0, 0, 0]]
    assert max_fill(grid, 5) == 0


# R1 — Interpretação: número de descidas por poço = ceil(unidades_no_poço / capacity),
# somado sobre todos os poços (linhas). Linhas vazias não geram descidas.

def test_r1_poco_com_uma_unidade_capacidade_maxima():
    # 1 unidade com balde de capacidade 10 -> 1 descida
    assert max_fill([[1]], 10) == 1


def test_r1_poco_com_exatamente_capacidade_uma_descida():
    # 10 unidades com balde de capacidade 10 -> exatamente 1 descida (fronteira)
    assert max_fill([[1] * 10], 10) == 1


def test_r1_poco_um_acima_da_capacidade_duas_descidas():
    # 11 unidades com balde de capacidade 10 -> 2 descidas (fronteira)
    grid = [[1] * 10 + [1]]  # 11 colunas, todas com água
    assert max_fill(grid, 10) == 2


def test_r1_capacidade_um_conta_cada_unidade():
    # Com capacidade 1, cada unidade exige uma descida
    assert max_fill([[1, 1, 1, 1, 1]], 1) == 5


def test_r1_multiplos_pocos_somam_descidas():
    # Dois poços de 3 unidades, capacidade 2 -> 2 + 2 = 4
    grid = [[1, 1, 1], [1, 1, 1]]
    assert max_fill(grid, 2) == 4


def test_r1_poco_vazio_nao_gera_descida():
    # Linha vazia não contribui; apenas o poço com água conta
    grid = [[0, 0, 0], [1, 1, 0]]
    assert max_fill(grid, 1) == 2


# R1 — Fronteiras de dimensão da grade

def test_r1_grade_minima_uma_celula_com_agua():
    # grid.length = 1 e comprimento da linha = 1 (limite inferior)
    assert max_fill([[1]], 1) == 1


def test_r1_grade_minima_uma_celula_sem_agua():
    assert max_fill([[0]], 1) == 0


def test_r1_grade_maxima_100_pocos():
    # 100 poços (limite superior de linhas), cada um com 1 unidade, capacidade 1
    grid = [[1] for _ in range(100)]
    assert max_fill(grid, 1) == 100


def test_r1_grade_maxima_100_colunas_capacidade_maxima():
    # 100 colunas (limite superior), 1 poço com 100 unidades, capacidade 10 -> 10 descidas
    grid = [[1] * 100]
    assert max_fill(grid, 10) == 10


# R1 — Fronteiras de capacidade (1 <= capacity <= 10)

@pytest.mark.parametrize("capacidade", [1, 10])
def test_r1_capacidade_nos_limites_com_grade_vazia(capacidade):
    assert max_fill([[0, 0], [0, 0]], capacidade) == 0


@pytest.mark.parametrize(
    "capacidade, esperado",
    [(1, 7), (2, 4), (3, 3), (7, 1), (10, 1)],
)
def test_r1_capacidade_varia_descidas_de_um_poco_de_sete_unidades(capacidade, esperado):
    # Um poço com 7 unidades: ceil(7 / capacidade) descidas
    assert max_fill([[1] * 7], capacidade) == esperado
