import pytest
from alvo import intersperse


# R1 — Inserir 'delimeter' entre cada dois elementos consecutivos da lista `numbers`.

def test_r1_lista_vazia_retorna_lista_vazia():
    # Exemplo da docstring: intersperse([], 4) -> []
    assert intersperse([], 4) == []


def test_r1_exemplo_da_docstring_tres_elementos():
    # Exemplo da docstring: intersperse([1, 2, 3], 4) -> [1, 4, 2, 4, 3]
    assert intersperse([1, 2, 3], 4) == [1, 4, 2, 4, 3]


def test_r1_um_elemento_nao_recebe_delimitador():
    # Não há dois elementos consecutivos, portanto nenhum delimitador é inserido.
    assert intersperse([7], 4) == [7]


def test_r1_dois_elementos_recebem_um_delimitador_entre_eles():
    # Há exatamente um par consecutivo, logo exatamente uma inserção.
    assert intersperse([1, 2], 4) == [1, 4, 2]


def test_r1_delimitador_inserido_entre_todos_os_pares_consecutivos():
    # Com n elementos devem existir n-1 inserções, uma entre cada par consecutivo.
    resultado = intersperse([10, 20, 30, 40, 50], 0)
    assert resultado == [10, 0, 20, 0, 30, 0, 40, 0, 50]
    assert len(resultado) == 2 * 5 - 1


def test_r1_ordem_original_dos_elementos_e_preservada():
    # Os elementos originais devem aparecer na mesma ordem, apenas separados pelo delimitador.
    entrada = [5, 3, 9, 1]
    resultado = intersperse(entrada, -1)
    assert resultado[::2] == entrada


def test_r1_delimitador_negativo():
    # O delimitador é um inteiro qualquer, inclusive negativo.
    assert intersperse([1, 2, 3], -4) == [1, -4, 2, -4, 3]


def test_r1_delimitador_zero():
    # Zero é um inteiro válido como delimitador.
    assert intersperse([1, 2, 3], 0) == [1, 0, 2, 0, 3]


def test_r1_elementos_repetidos_sao_tratados_normalmente():
    # Valores repetidos na entrada não alteram a regra de inserção.
    assert intersperse([2, 2, 2], 9) == [2, 9, 2, 9, 2]


def test_r1_delimitador_igual_a_elemento_da_lista():
    # O delimitador pode coincidir com um valor presente na lista sem afetar a regra.
    assert intersperse([1, 4, 2], 4) == [1, 4, 4, 4, 2]


def test_r1_nao_modifica_a_lista_de_entrada():
    # A entrada não deve ser alterada pela execução da função.
    entrada = [1, 2, 3]
    copia = list(entrada)
    intersperse(entrada, 4)
    assert entrada == copia
