import pytest
from alvo import move_one_ball


# ---------------------------------------------------------------------------
# R1 - Rotação à direita: retorna True quando alguma sequência de right shifts
# produz a ordem não decrescente, False caso contrário.
# ---------------------------------------------------------------------------

# Caminho: len(arr) == 0 -> return True
def test_r1_lista_vazia_retorna_true():
    assert move_one_ball([]) is True


# Caminho: lista de um único elemento -> laço executa uma vez, sem divergência
def test_r1_um_elemento_retorna_true():
    assert move_one_ball([1]) is True


# Caminho: arr já ordenado -> min_index == 0, my_arr == sorted_array
def test_r1_ja_ordenado_retorna_true():
    assert move_one_ball([1, 2, 3, 4, 5]) is True


# Exemplo oficial da docstring: True após 2 right shifts
def test_r1_exemplo_docstring_true():
    assert move_one_ball([3, 4, 5, 1, 2]) is True


# Exemplo oficial da docstring: False, nenhuma rotação ordena
def test_r1_exemplo_docstring_false():
    assert move_one_ball([3, 5, 4, 1, 2]) is False


# Caminho: min_index no último índice (rotação mínima de 1 posição)
def test_r1_minimo_na_ultima_posicao_retorna_true():
    assert move_one_ball([2, 3, 4, 5, 1]) is True


# Caminho: min_index == 1 (rotação de n-1 posições)
def test_r1_minimo_na_segunda_posicao_retorna_true():
    assert move_one_ball([5, 1, 2, 3, 4]) is True


# Caminho: min_index no meio do array
def test_r1_minimo_no_meio_retorna_true():
    assert move_one_ball([4, 5, 1, 2, 3]) is True


# Caminho: duas posições fora de ordem além da rotação -> False
def test_r1_duas_quebras_retorna_false():
    assert move_one_ball([1, 3, 2, 4, 5]) is False


# Caminho: sequência decrescente -> False
def test_r1_decrescente_retorna_false():
    assert move_one_ball([5, 4, 3, 2, 1]) is False


# Caminho: decrescente de dois elementos -> False


# Caminho: dois elementos já ordenados -> True
def test_r1_dois_elementos_ordenados_retorna_true():
    assert move_one_ball([1, 2]) is True


# Caminho: primeira divergência ocorre no último índice -> False
def test_r1_divergencia_so_no_ultimo_indice_retorna_false():
    assert move_one_ball([1, 2, 3, 5, 4]) is False


# Caminho: rotação válida com valores negativos


# Caminho: negativos fora de ordem -> False


# Valores-limite de inteiros grandes
def test_r1_valores_grandes_rotacionados_retorna_true():
    assert move_one_ball([10**9, 10**9 + 1, -(10**9)]) is True


# Lista com um único elemento negativo
def test_r1_um_elemento_negativo_retorna_true():
    assert move_one_ball([-7]) is True


# Elementos duplicados não são garantidos pela especificação, mas o código
# atual devolve este resultado; fixamos o comportamento atual.


# Entrada inválida: None não é tratado pelo código -> TypeError (len(None))
def test_r1_entrada_none_levanta_type_error():
    with pytest.raises(TypeError):
        move_one_ball(None)


# Entrada inválida: inteiro não iterável -> TypeError
def test_r1_entrada_inteiro_levanta_type_error():
    with pytest.raises(TypeError):
        move_one_ball(5)


# Entrada inválida: elementos não comparáveis entre si -> TypeError no sorted/min
def test_r1_elementos_misturados_tipos_levanta_type_error():
    with pytest.raises(TypeError):
        move_one_ball([1, "a", 3])


# Tupla é aceita (len, sorted, min, index funcionam), e a concatenação
# arr[min:] + arr[:min] falha por tipos diferentes -> TypeError no retorno.
