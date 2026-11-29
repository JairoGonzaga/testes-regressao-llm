import pytest
from alvo import make_a_pile


# R1: a pilha tem n níveis; o primeiro nível tem n pedras
def test_r1_primeiro_nivel_tem_n_pedras_n_impar():
    assert make_a_pile(3)[0] == 3


def test_r1_primeiro_nivel_tem_n_pedras_n_par():
    assert make_a_pile(4)[0] == 4


def test_r1_tamanho_da_lista_igual_a_n():
    assert len(make_a_pile(5)) == 5


# R1: exemplo da docstring
def test_r1_exemplo_docstring_n3():
    assert make_a_pile(3) == [3, 5, 7]


# R1: n ímpar -> níveis seguintes são os próximos ímpares (passo 2)
def test_r1_n_impar_proximos_sao_impares_n5():
    assert make_a_pile(5) == [5, 7, 9, 11, 13]


def test_r1_n_impar_menor_caso_n1():
    assert make_a_pile(1) == [1]


# R1: n par -> níveis seguintes são os próximos pares (passo 2)
def test_r1_n_par_proximos_sao_pares_n4():
    assert make_a_pile(4) == [4, 6, 8, 10]


def test_r1_n_par_menor_caso_n2():
    assert make_a_pile(2) == [2, 4]


# R1: valores-limite entre paridades adjacentes
def test_r1_limite_n_impar_vs_par_n1_e_n2():
    assert make_a_pile(1) != make_a_pile(2)
    assert make_a_pile(2) == [2, 4]


def test_r1_limite_n_par_n6_e_impar_n7():
    assert make_a_pile(6) == [6, 8, 10, 12, 14, 16]
    assert make_a_pile(7) == [7, 9, 11, 13, 15, 17, 19]


# R1: laço for i in range(n) -> caminho de n = 0 (lista vazia)
def test_r1_n_zero_retorna_lista_vazia():
    assert make_a_pile(0) == []


# R1: n negativo -> range vazio, comportamento atual é lista vazia
def test_r1_n_negativo_retorna_lista_vazia():
    assert make_a_pile(-1) == []


def test_r1_n_negativo_grande_retorna_lista_vazia():
    assert make_a_pile(-10) == []


# R1: fórmula n + 2*i para cada índice i (índice i representa nível i+1)
def test_r1_formula_incremento_dois_por_nivel():
    resultado = make_a_pile(6)
    diffs = [resultado[i + 1] - resultado[i] for i in range(len(resultado) - 1)]
    assert all(d == 2 for d in diffs)


def test_r1_elemento_no_indice_i_eh_n_mais_2i():
    n = 8
    resultado = make_a_pile(n)
    for i, valor in enumerate(resultado):
        assert valor == n + 2 * i


# R1: tipo de retorno é list de inteiros
def test_r1_retorno_eh_lista():
    assert isinstance(make_a_pile(3), list)


def test_r1_elementos_sao_inteiros():
    assert all(isinstance(x, int) for x in make_a_pile(4))


# R1: entradas grandes mantêm o padrão
def test_r1_n_grande_mantem_padrao():
    resultado = make_a_pile(100)
    assert len(resultado) == 100
    assert resultado[0] == 100
    assert resultado[-1] == 100 + 2 * 99


# R1: entradas inválidas não tratadas explicitamente pelo código
# (tipo não inteiro): o código atual levanta TypeError
def test_r1_entrada_float_levanta_typeerror():
    with pytest.raises(TypeError):
        make_a_pile(2.5)


def test_r1_entrada_none_levanta_typeerror():
    with pytest.raises(TypeError):
        make_a_pile(None)


def test_r1_entrada_string_levanta_typeerror():
    with pytest.raises(TypeError):
        make_a_pile("3")
