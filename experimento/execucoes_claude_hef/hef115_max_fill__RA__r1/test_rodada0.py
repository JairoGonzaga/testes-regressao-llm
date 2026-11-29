import pytest
from alvo import max_fill


# ---------------------------------------------------------------------------
# R1 - Exemplos da especificação original
# ---------------------------------------------------------------------------

def test_r1_exemplo_1_spec():
    grid = [[0, 0, 1, 0], [0, 1, 0, 0], [1, 1, 1, 1]]
    assert max_fill(grid, 1) == 6


def test_r1_exemplo_2_spec():
    grid = [[0, 0, 1, 1], [0, 0, 0, 0], [1, 1, 1, 1], [0, 1, 1, 1]]
    assert max_fill(grid, 2) == 5


def test_r1_exemplo_3_spec_grade_vazia():
    grid = [[0, 0, 0], [0, 0, 0]]
    assert max_fill(grid, 5) == 0


# ---------------------------------------------------------------------------
# R1 - Caminhos do código: soma por linha, ceil(soma / capacidade)
# ---------------------------------------------------------------------------

def test_r1_linha_sem_agua_contribui_zero():
    assert max_fill([[0, 0, 0, 0]], 3) == 0


def test_r1_linha_com_uma_unidade_capacidade_1():
    assert max_fill([[1]], 1) == 1


def test_r1_linha_com_uma_unidade_capacidade_maior_que_1():
    assert max_fill([[1]], 10) == 1


def test_r1_soma_igual_capacidade_exata():
    # ceil(3/3) == 1 : limite exato, sem arredondamento para cima
    assert max_fill([[1, 1, 1]], 3) == 1


def test_r1_soma_um_acima_da_capacidade():
    # ceil(4/3) == 2 : limite logo acima da capacidade
    assert max_fill([[1, 1, 1, 1]], 3) == 2


def test_r1_soma_um_abaixo_da_capacidade():
    # ceil(2/3) == 1
    assert max_fill([[1, 1, 0]], 3) == 1


def test_r1_soma_dois_multiplos_da_capacidade():
    # ceil(6/3) == 2
    assert max_fill([[1, 1, 1, 1, 1, 1]], 3) == 2


def test_r1_soma_multiplo_mais_um_da_capacidade():
    # ceil(7/3) == 3
    assert max_fill([[1, 1, 1, 1, 1, 1, 1]], 3) == 3


def test_r1_linha_totalmente_cheia_capacidade_1():
    assert max_fill([[1, 1, 1, 1]], 1) == 4


def test_r1_linha_totalmente_cheia_capacidade_maxima():
    assert max_fill([[1, 1, 1, 1]], 10) == 1


def test_r1_soma_por_linha_independentes():
    # Cada linha é um poço independente: linha A ceil(2/2)=1, linha B ceil(1/2)=1
    assert max_fill([[1, 1], [1, 0]], 2) == 2


def test_r1_varias_linhas_somam_contribuicoes():
    # ceil(1/1)+ceil(2/1)+ceil(3/1) = 1+2+3 = 6
    grid = [[1, 0, 0], [1, 1, 0], [1, 1, 1]]
    assert max_fill(grid, 1) == 6


def test_r1_linhas_vazias_misturadas_com_cheias():
    grid = [[0, 0], [1, 1], [0, 0], [1, 0]]
    # ceil(0/2)=0, ceil(2/2)=1, ceil(0/2)=0, ceil(1/2)=1
    assert max_fill(grid, 2) == 2


def test_r1_uma_unica_linha_grade_1x1_vazia():
    assert max_fill([[0]], 1) == 0


def test_r1_uma_unica_linha_grade_1x1_cheia():
    assert max_fill([[1]], 5) == 1


def test_r1_grade_com_linhas_repetidas():
    grid = [[1, 1, 0], [1, 1, 0], [1, 1, 0]]
    # cada linha ceil(2/2)=1 -> total 3
    assert max_fill(grid, 2) == 3


def test_r1_grade_com_muitas_linhas_limite_superior():
    # 100 linhas, cada uma com uma unidade, capacidade 1 -> 100
    grid = [[1] for _ in range(100)]
    assert max_fill(grid, 1) == 100


def test_r1_grade_com_muitas_colunas_limite_superior():
    # uma linha de 100 colunas cheia, capacidade 10 -> ceil(100/10)=10
    grid = [[1] * 100]
    assert max_fill(grid, 10) == 10


def test_r1_grade_maxima_100x100_cheia_capacidade_10():
    grid = [[1] * 100 for _ in range(100)]
    # cada linha ceil(100/10)=10 -> total 1000
    assert max_fill(grid, 10) == 1000


def test_r1_grade_maxima_100x100_vazia():
    grid = [[0] * 100 for _ in range(100)]
    assert max_fill(grid, 1) == 0


def test_r1_capacidade_minima_1_com_padrao_misto():
    grid = [[1, 0, 1], [0, 0, 0], [1, 1, 1]]
    # ceil(2/1)+0+ceil(3/1) = 5
    assert max_fill(grid, 1) == 5


def test_r1_capacidade_maxima_10_com_soma_menor_que_capacidade():
    grid = [[1, 0, 1, 0, 0]]
    # ceil(2/10) = 1
    assert max_fill(grid, 10) == 1


def test_r1_capacidade_10_soma_exatamente_10():
    grid = [[1] * 10]
    assert max_fill(grid, 10) == 1


def test_r1_capacidade_10_soma_11():
    grid = [[1] * 11]
    assert max_fill(grid, 10) == 2


def test_r1_capacidade_10_soma_20():
    grid = [[1] * 20]
    assert max_fill(grid, 10) == 2


def test_r1_capacidade_10_soma_21():
    grid = [[1] * 21]
    assert max_fill(grid, 10) == 3


# ---------------------------------------------------------------------------
# R1 - Tipos de entrada aceitos pelo código atual (comportamento observado)
# ---------------------------------------------------------------------------

def test_r1_grid_como_tuplas_aceito():
    grid = [(1, 0, 1), (0, 1, 1)]
    # ceil(2/2)+ceil(2/2) = 2
    assert max_fill(grid, 2) == 2


def test_r1_grid_com_booleanos_aceito():
    grid = [[True, False, True], [False, False, False]]
    # sum -> 2 e 0: ceil(2/2)+0 = 1
    assert max_fill(grid, 2) == 1


def test_r1_capacidade_float_aceita_e_arredonda_para_cima():
    # ceil(3/2.0) == 2
    assert max_fill([[1, 1, 1]], 2.0) == 2


def test_r1_capacidade_float_fracionaria():
    # ceil(3/1.5) == 2
    assert max_fill([[1, 1, 1]], 1.5) == 2


# ---------------------------------------------------------------------------
# R1 - Entradas inválidas: comportamento atual (exceções propagadas)
# ---------------------------------------------------------------------------

def test_r1_capacidade_zero_levanta_zero_division():
    with pytest.raises(ZeroDivisionError):
        max_fill([[1, 0]], 0)


def test_r1_grid_vazio_retorna_zero():
    # sum([]) == 0 -> resultado 0
    assert max_fill([], 3) == 0


def test_r1_linha_vazia_retorna_zero():
    # sum([]) == 0 para a linha, ceil(0/capacidade)=0
    assert max_fill([[]], 3) == 0


def test_r1_capacidade_none_levanta_type_error():
    with pytest.raises(TypeError):
        max_fill([[1, 0]], None)


def test_r1_grid_none_levanta_type_error():
    with pytest.raises(TypeError):
        max_fill(None, 2)


def test_r1_grid_com_valor_nao_numerico_levanta_type_error():
    with pytest.raises(TypeError):
        max_fill([["a", "b"]], 2)
