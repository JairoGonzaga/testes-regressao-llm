import pytest
from alvo import sort_array


# R1 — Ordenação ascendente quando soma(primeiro, último) é ímpar
# R1 — Ordenação descendente quando soma(primeiro, último) é par
# R1 — Não altera o array original (cópia)
# R1 — Exemplos da docstring


def test_r1_lista_vazia_retorna_lista_vazia():
    # Exemplo da docstring: sort_array([]) => []
    assert sort_array([]) == []


def test_r1_elemento_unico_retorna_o_mesmo_elemento():
    # Exemplo da docstring: sort_array([5]) => [5]
    # Primeiro e último são o mesmo índice: soma = 10 (par) -> descendente, resultado igual
    assert sort_array([5]) == [5]


def test_r1_soma_impar_ordena_ascendente_exemplo_docstring():
    # Exemplo da docstring: primeiro=2, último=5, soma=7 (ímpar) -> ascendente
    assert sort_array([2, 4, 3, 0, 1, 5]) == [0, 1, 2, 3, 4, 5]


def test_r1_soma_par_ordena_descendente_exemplo_docstring():
    # Exemplo da docstring: primeiro=2, último=6, soma=8 (par) -> descendente
    assert sort_array([2, 4, 3, 0, 1, 5, 6]) == [6, 5, 4, 3, 2, 1, 0]


def test_r1_soma_impar_com_valores_simples():
    # primeiro=1, último=2, soma=3 (ímpar) -> ascendente
    assert sort_array([1, 9, 2]) == [1, 2, 9]


def test_r1_soma_par_com_valores_simples():
    # primeiro=1, último=3, soma=4 (par) -> descendente
    assert sort_array([1, 9, 3]) == [9, 3, 1]


def test_r1_soma_zero_eh_par_ordena_descendente():
    # primeiro=0, último=0 (lista de um elemento não serve); usar dois zeros nas pontas
    # primeiro=0, último=0, soma=0 (par) -> descendente
    assert sort_array([0, 7, 2, 0]) == [7, 2, 0, 0]


def test_r1_soma_zero_com_elemento_unico_nao_altera():
    # Fronteira: valor 0 isolado, soma = 0 (par) -> descendente, resultado [0]
    assert sort_array([0]) == [0]


def test_r1_soma_impar_com_zero_na_ponta():
    # primeiro=0, último=3, soma=3 (ímpar) -> ascendente
    assert sort_array([0, 5, 1, 3]) == [0, 1, 3, 5]


def test_r1_soma_par_com_duplicados():
    # primeiro=4, último=4, soma=8 (par) -> descendente
    assert sort_array([4, 1, 4, 2, 4]) == [4, 4, 4, 2, 1]


def test_r1_soma_impar_com_duplicados():
    # primeiro=2, último=3, soma=5 (ímpar) -> ascendente
    assert sort_array([2, 3, 1, 3, 2, 3]) == [1, 2, 2, 3, 3, 3]


def test_r1_soma_par_com_todos_iguais():
    # primeiro=7, último=7, soma=14 (par) -> descendente; todos iguais
    assert sort_array([7, 7, 7, 7]) == [7, 7, 7, 7]


def test_r1_nao_altera_array_original_ascendente():
    # Nota da docstring: don't change the given array
    original = [2, 4, 3, 0, 1, 5]
    copia_referencia = list(original)
    sort_array(original)
    assert original == copia_referencia


def test_r1_nao_altera_array_original_descendente():
    # Nota da docstring: don't change the given array
    original = [2, 4, 3, 0, 1, 5, 6]
    copia_referencia = list(original)
    sort_array(original)
    assert original == copia_referencia


def test_r1_retorna_novo_objeto_nao_o_mesmo_array():
    # "return a copy": o retorno deve ser uma cópia, não a mesma referência
    original = [2, 4, 3, 0, 1, 5]
    resultado = sort_array(original)
    assert resultado is not original


def test_r1_resultado_preserva_os_mesmos_elementos():
    # Ordenar deve apenas reordenar, sem perder ou criar elementos
    entrada = [9, 2, 7, 4, 1, 8]
    resultado = sort_array(entrada)
    assert sorted(resultado) == sorted(entrada)
    assert len(resultado) == len(entrada)
