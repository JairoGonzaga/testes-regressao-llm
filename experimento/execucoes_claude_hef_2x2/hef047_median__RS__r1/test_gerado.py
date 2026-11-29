import pytest
from alvo import median


# ---------------------------------------------------------------------------
# R1 — Retorna a mediana dos elementos da lista.
# Lista de tamanho ímpar: retorna o elemento central (tipo original do item).
# Lista de tamanho par: retorna a média dos dois centrais como float.
# ---------------------------------------------------------------------------


def test_r1_exemplo_da_docstring_impar():
    # Exemplo literal da docstring: lista ímpar retorna o elemento do meio.
    assert median([3, 1, 2, 4, 5]) == 3


def test_r1_exemplo_da_docstring_par():
    # Exemplo literal da docstring: lista par retorna média dos centrais.
    assert median([-10, 4, 6, 1000, 10, 20]) == 15.0


def test_r1_impar_retorna_inteiro_original():
    # Caminho ímpar: o valor retornado é o próprio elemento (int preservado).
    resultado = median([3, 1, 2, 4, 5])
    assert resultado == 3
    assert isinstance(resultado, int)


def test_r1_par_retorna_float():
    # Caminho par: sempre divide por 2.0, então o resultado é float.
    resultado = median([1, 2, 3, 4])
    assert resultado == 2.5
    assert isinstance(resultado, float)


def test_r1_par_media_de_inteiros_iguais_retorna_float():
    # Dois centrais iguais: média continua float (2.0), não int.
    resultado = median([1, 2, 2, 3])
    assert resultado == 2.0
    assert isinstance(resultado, float)


# ---------------------------------------------------------------------------
# Caminhos do if/else sobre paridade do tamanho: len(l) % 2 == 1
# ---------------------------------------------------------------------------


def test_r1_branch_impar_tamanho_1():
    # Limite inferior do ramo ímpar: um único elemento.
    assert median([7]) == 7


def test_r1_branch_impar_tamanho_3():
    # Menor lista ímpar com mais de um elemento.
    assert median([9, 1, 5]) == 5


def test_r1_branch_par_tamanho_2():
    # Limite inferior do ramo par: dois elementos.
    assert median([10, 20]) == 15.0


def test_r1_branch_par_tamanho_4():
    # Próximo tamanho par, confirma índices len//2 - 1 e len//2.
    assert median([4, 1, 3, 2]) == 2.5


# ---------------------------------------------------------------------------
# Laço/ordenação: a função ordena antes de calcular, independente da ordem
# de entrada, e não deve alterar a lista original (sorted cria cópia).
# ---------------------------------------------------------------------------


def test_r1_ordena_entrada_desordenada():
    # Ordem de entrada não influencia o resultado.
    assert median([5, 4, 3, 2, 1]) == 3
    assert median([1, 2, 3, 4, 5]) == 3


def test_r1_nao_altera_lista_original():
    # sorted() gera nova lista: a entrada permanece inalterada.
    entrada = [3, 1, 2]
    median(entrada)
    assert entrada == [3, 1, 2]


def test_r1_lista_com_duplicatas_impar():
    # Duplicatas: a mediana é o valor central após ordenação.
    assert median([2, 2, 2, 2, 9]) == 2


def test_r1_lista_com_duplicatas_par():
    # Duplicatas nos centrais: média entre valores iguais.
    assert median([1, 3, 3, 3, 5, 7]) == 3.0


# ---------------------------------------------------------------------------
# Valores numéricos especiais: negativos, zero, floats, grandes valores.
# ---------------------------------------------------------------------------


def test_r1_valores_negativos_impar():
    assert median([-5, -1, -3]) == -3


def test_r1_valores_negativos_par():
    assert median([-4, -2, -6, -8]) == -5.0


def test_r1_zero_como_mediana():
    assert median([-1, 0, 1]) == 0


def test_r1_floats_impar():
    assert median([0.5, 1.5, 2.5]) == 1.5


def test_r1_floats_par():
    assert median([0.5, 1.5, 2.5, 3.5]) == 2.0


def test_r1_valores_grandes_par():
    # Garante que a soma intermediária não é truncada por tamanho.
    assert median([10**18, 10**18 + 2]) == float(10**18 + 1)


def test_r1_mistura_int_float_impar():
    # Mistura de tipos: ordenação compara normalmente e retorna o elemento.
    assert median([1, 2.5, 3]) == 2.5


# ---------------------------------------------------------------------------
# Entradas inválidas / de borda.
# Lista vazia: len == 0 é par; l[-1] e l[0] levantam IndexError.
# ---------------------------------------------------------------------------


def test_r1_lista_vazia_levanta_indexerror():
    # Comportamento atual para lista vazia: IndexError ao acessar l[-1].
    with pytest.raises(IndexError):
        median([])


def test_r1_tipos_nao_comparaveis_levantam_typeerror():
    # sorted() com tipos misturados não comparáveis levanta TypeError.
    with pytest.raises(TypeError):
        median([1, "a", 3])


def test_r1_none_na_lista_levanta_typeerror():
    # None não é comparável com int na ordenação.
    with pytest.raises(TypeError):
        median([1, None, 3])


def test_r1_entrada_nao_iteravel_levanta_typeerror():
    # sorted() de int levanta TypeError.
    with pytest.raises(TypeError):
        median(42)
