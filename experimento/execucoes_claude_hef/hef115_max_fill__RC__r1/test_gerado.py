import pytest
from alvo import max_fill


# ---------------------------------------------------------------------------
# R1 - Exemplos da docstring (comportamento principal)
# ---------------------------------------------------------------------------

def test_r1_exemplo_1_docstring():
    grid = [[0, 0, 1, 0], [0, 1, 0, 0], [1, 1, 1, 1]]
    assert max_fill(grid, 1) == 6


def test_r1_exemplo_2_docstring():
    grid = [[0, 0, 1, 1], [0, 0, 0, 0], [1, 1, 1, 1], [0, 1, 1, 1]]
    assert max_fill(grid, 2) == 5


def test_r1_exemplo_3_docstring_sem_agua():
    grid = [[0, 0, 0], [0, 0, 0]]
    assert max_fill(grid, 5) == 0


# ---------------------------------------------------------------------------
# R1 - Caminho do cálculo: math.ceil(sum(linha) / capacity) somado por linha
# ---------------------------------------------------------------------------

def test_r1_linha_unica_exata_na_capacidade():
    # sum=4, capacity=4 -> ceil(1.0) = 1
    assert max_fill([[1, 1, 1, 1]], 4) == 1


def test_r1_linha_unica_um_acima_da_capacidade():
    # sum=5, capacity=4 -> ceil(1.25) = 2
    assert max_fill([[1, 1, 1, 1, 1]], 4) == 2


def test_r1_linha_unica_um_abaixo_da_capacidade():
    # sum=3, capacity=4 -> ceil(0.75) = 1
    assert max_fill([[1, 1, 1, 0]], 4) == 1


def test_r1_linha_com_um_unico_balde_necessario_para_agua_menor_que_capacidade():
    assert max_fill([[0, 0, 1, 0]], 10) == 1


def test_r1_capacidade_1_soma_cada_unidade_de_agua():
    grid = [[1, 1, 1], [1, 0, 1]]
    # sums: 3 e 2 -> ceil(3/1)+ceil(2/1) = 5
    assert max_fill(grid, 1) == 5


def test_r1_capacidade_1_com_linha_sem_agua_contribui_zero():
    assert max_fill([[0, 0, 0], [1, 0, 0]], 1) == 1


def test_r1_soma_de_varias_linhas_com_arredondamento_por_linha():
    # sums: 3 -> ceil(3/2)=2 ; 1 -> ceil(1/2)=1 ; total 3
    grid = [[1, 1, 1], [1, 0, 0]]
    assert max_fill(grid, 2) == 3


def test_r1_arredondamento_nao_e_global():
    # Se fosse ceil(total/capacity): total=4, cap=3 -> 2. Atual: 2 + 2 = 4
    grid = [[1, 1, 0], [1, 1, 0]]
    assert max_fill(grid, 3) == 2


def test_r1_capacidade_maxima_10():
    grid = [[1] * 10, [1] * 11]
    # ceil(10/10)=1 ; ceil(11/10)=2 -> 3
    assert max_fill(grid, 10) == 3


def test_r1_linha_com_capacidade_10_exata():
    assert max_fill([[1] * 10], 10) == 1


def test_r1_linha_com_capacidade_10_um_acima():
    assert max_fill([[1] * 11], 10) == 2


def test_r1_grade_toda_cheia():
    grid = [[1, 1, 1, 1] for _ in range(3)]
    # cada linha: ceil(4/2)=2 -> 6
    assert max_fill(grid, 2) == 6


def test_r1_grade_de_uma_celula_com_agua():
    assert max_fill([[1]], 1) == 1


def test_r1_grade_de_uma_celula_sem_agua():
    assert max_fill([[0]], 1) == 0


def test_r1_grade_de_uma_celula_sem_agua_capacidade_maxima():
    assert max_fill([[0]], 10) == 0


def test_r1_grade_grande_tamanho_limite_100_linhas():
    grid = [[1] * 100 for _ in range(100)]
    # cada linha: ceil(100/10)=10 -> 1000
    assert max_fill(grid, 10) == 1000


def test_r1_grade_grande_zeros_limite_100_linhas():
    grid = [[0] * 100 for _ in range(100)]
    assert max_fill(grid, 10) == 0


def test_r1_grade_mista_limites_de_capacidade():
    grid = [[1, 0, 1, 0, 1], [0, 0, 0, 0, 0], [1, 1, 1, 1, 1]]
    # sums 3,0,5; cap 3 -> ceil(1)+0+ceil(5/3)=1+0+2=3
    assert max_fill(grid, 3) == 3


def test_r1_ordem_das_linhas_nao_altera_resultado():
    a = [[1, 1, 1], [0, 0, 1], [1, 0, 0]]
    b = [[1, 0, 0], [1, 1, 1], [0, 0, 1]]
    assert max_fill(a, 2) == max_fill(b, 2) == 4


# ---------------------------------------------------------------------------
# R1 - Entradas inválidas / bordas tratadas pelo código atual
# ---------------------------------------------------------------------------

def test_r1_grade_vazia_retorna_zero():
    # sum([]) == 0 -> comportamento atual: 0
    assert max_fill([], 3) == 0


def test_r1_capacidade_zero_levanta_zero_division_error():
    # Restrição viola capacity >= 1; comportamento atual: ZeroDivisionError
    with pytest.raises(ZeroDivisionError):
        max_fill([[1, 1]], 0)


def test_r1_capacidade_negativa_produz_resultado_negativo():
    # Restrição viola capacity >= 1; comportamento atual: ceil(2/-1) = -2
    assert max_fill([[1, 1]], -1) == -2


def test_r1_linha_vazia_contribui_zero():
    # sum([])=0 -> ceil(0/cap)=0
    assert max_fill([[]], 3) == 0


def test_r1_linhas_vazias_misturadas_com_linhas_validas():
    assert max_fill([[], [1, 1, 1], []], 2) == 2


def test_r1_valor_nao_binario_e_somado_como_inteiro():
    # Restrição viola grid[i][j] in {0,1}; comportamento atual: soma os valores
    assert max_fill([[2, 3]], 5) == 1
    assert max_fill([[2, 3]], 2) == 3


def test_r1_valor_booleano_e_somado_como_inteiro():
    assert max_fill([[True, False, True]], 1) == 2


def test_r1_capacidade_float_usa_divisao_real():
    # sum=3, cap=2.0 -> ceil(1.5)=2
    assert max_fill([[1, 1, 1]], 2.0) == 2


def test_r1_grid_como_tupla_de_tuplas_funciona():
    assert max_fill(((1, 1, 0), (0, 1, 0)), 1) == 3


# ---- testes adicionais (rodada 1) ----
import pytest
from alvo import max_fill


# ---- testes adicionais (rodada 2) ----
import ast
import inspect
import pytest
from alvo import max_fill


def _literal_de_string_no_corpo():
    fonte = inspect.getsource(max_fill)
    arvore = ast.parse(fonte)
    func = arvore.body[0]
    for no in func.body:
        if isinstance(no, ast.Expr) and isinstance(no.value, ast.Constant) and isinstance(no.value.value, str):
            return no.value.value
    return None


def test_r1_literal_de_string_existe_no_corpo_da_funcao():
    assert _literal_de_string_no_corpo() is not None


def test_r1_literal_de_string_comeca_com_quebra_de_linha_e_texto_original():
    literal = _literal_de_string_no_corpo()
    assert literal.startswith("\n    You are given a rectangular grid of wells.")


def test_r1_literal_de_string_termina_com_restricao_de_capacidade():
    literal = _literal_de_string_no_corpo()
    assert literal.endswith("* 1 <= capacity <= 10\n    ")


def test_r1_literal_de_string_nao_comeca_com_marcador_estranho():
    literal = _literal_de_string_no_corpo()
    assert not literal.startswith("XX")


def test_r1_literal_de_string_nao_termina_com_marcador_estranho():
    literal = _literal_de_string_no_corpo()
    assert not literal.endswith("XX")


def test_r1_literal_de_string_contem_os_tres_exemplos_da_especificacao():
    literal = _literal_de_string_no_corpo()
    assert "grid : [[0,0,1,0], [0,1,0,0], [1,1,1,1]]" in literal
    assert "grid : [[0,0,1,1], [0,0,0,0], [1,1,1,1], [0,1,1,1]]" in literal
    assert "grid : [[0,0,0], [0,0,0]]" in literal
