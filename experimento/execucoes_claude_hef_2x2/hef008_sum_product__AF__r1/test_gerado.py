import pytest
from alvo import sum_product


# R1 — Lista vazia: soma deve ser 0 e produto deve ser 1 (elementos neutros).
def test_r1_lista_vazia_retorna_soma_zero_e_produto_um():
    assert sum_product([]) == (0, 1)


# R1 — Exemplo da docstring: soma e produto de todos os inteiros da lista.
def test_r1_exemplo_da_docstring_1_2_3_4():
    assert sum_product([1, 2, 3, 4]) == (10, 24)


# R1 — Retorno é uma tupla (soma, produto), nessa ordem.
def test_r1_retorna_tupla_com_soma_primeiro_e_produto_depois():
    resultado = sum_product([2, 3])
    assert isinstance(resultado, tuple)
    assert len(resultado) == 2
    assert resultado == (5, 6)


# R1 — Lista com um único elemento: soma e produto são o próprio elemento.
def test_r1_um_unico_elemento_positivo():
    assert sum_product([7]) == (7, 7)


# R1 — Um único elemento zero.
def test_r1_um_unico_elemento_zero():
    assert sum_product([0]) == (0, 0)


# R1 — Lista contendo zero: o produto deve ser 0 e a soma deve considerar o zero como neutro na soma.
def test_r1_lista_com_zero_produto_e_zero():
    assert sum_product([5, 0, 3]) == (8, 0)


# R1 — Inteiros negativos são somados e multiplicados normalmente.
def test_r1_inteiros_negativos():
    assert sum_product([-1, -2, -3]) == (-6, -6)


# R1 — Número par de negativos resulta em produto positivo.
def test_r1_dois_negativos_produto_positivo():
    assert sum_product([-2, -3]) == (-5, 6)


# R1 — Mistura de positivos e negativos.
def test_r1_mistura_positivos_e_negativos():
    assert sum_product([-1, 2, -3, 4]) == (2, 24)


# R1 — Soma e produto com um elemento 1 (neutro na multiplicação).
def test_r1_elemento_um_nao_altera_produto():
    assert sum_product([1, 5]) == (6, 5)


# R1 — Lista com repetições.
def test_r1_elementos_repetidos():
    assert sum_product([2, 2, 2]) == (6, 8)


# R1 — Ordem dos elementos não altera o resultado.
def test_r1_ordem_dos_elementos_nao_altera_resultado():
    assert sum_product([4, 1, 3, 2]) == sum_product([1, 2, 3, 4]) == (10, 24)


# R1 — Valores grandes: soma e produto devem ser exatos (inteiros arbitrários).
def test_r1_valores_grandes_sem_perda_de_precisao():
    assert sum_product([10**6, 10**6]) == (2 * 10**6, 10**12)


# R1 — Lista vazia retorna exatamente a tupla (0, 1), não outros valores neutros.
def test_r1_lista_vazia_tipos_e_valores_exatos():
    soma, produto = sum_product([])
    assert soma == 0
    assert produto == 1
