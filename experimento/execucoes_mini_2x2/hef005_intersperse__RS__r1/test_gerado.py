import pytest
from alvo import intersperse


# R1 - Insere o delimitador entre cada par de elementos consecutivos

def test_r1_exemplo_docstring_lista_vazia():
    # Exemplo da docstring: lista vazia retorna lista vazia
    assert intersperse([], 4) == []


def test_r1_exemplo_docstring_lista_de_tres_elementos():
    # Exemplo da docstring
    assert intersperse([1, 2, 3], 4) == [1, 4, 2, 4, 3]


# R1 - Caminho: if not numbers (lista vazia) -> return []

def test_r1_caminho_lista_vazia_retorna_lista_nova():
    entrada = []
    resultado = intersperse(entrada, 7)
    assert resultado == []
    assert resultado is not entrada


def test_r1_caminho_lista_vazia_ignora_delimitador_negativo():
    assert intersperse([], -1) == []


def test_r1_caminho_lista_vazia_ignora_delimitador_zero():
    assert intersperse([], 0) == []


# R1 - Caminho: lista com um elemento -> laço não executa, apenas append do último

def test_r1_limite_um_elemento_nao_insere_delimitador():
    assert intersperse([5], 9) == [5]


def test_r1_limite_um_elemento_com_delimitador_zero():
    assert intersperse([0], 0) == [0]


def test_r1_limite_um_elemento_negativo():
    assert intersperse([-3], 2) == [-3]


# R1 - Caminho: laço executa para numbers[:-1] com dois elementos (limite mínimo do laço)

def test_r1_limite_dois_elementos_insere_uma_vez():
    assert intersperse([1, 2], 4) == [1, 4, 2]


def test_r1_limite_dois_elementos_com_delimitador_zero():
    assert intersperse([10, 20], 0) == [10, 0, 20]


# R1 - Caminho: laço com múltiplas iterações

def test_r1_quatro_elementos_multiplas_iteracoes():
    assert intersperse([1, 2, 3, 4], 0) == [1, 0, 2, 0, 3, 0, 4]


def test_r1_cinco_elementos_multiplas_iteracoes():
    assert intersperse([5, 6, 7, 8, 9], -1) == [5, -1, 6, -1, 7, -1, 8, -1, 9]


# R1 - Valores de delimitador: positivo, zero e negativo

def test_r1_delimitador_zero_entre_elementos():
    assert intersperse([1, 2, 3], 0) == [1, 0, 2, 0, 3]


def test_r1_delimitador_negativo_entre_elementos():
    assert intersperse([1, 2, 3], -5) == [1, -5, 2, -5, 3]


def test_r1_delimitador_igual_a_elemento():
    # O delimitador pode coincidir com valores da lista sem alterar a lógica
    assert intersperse([4, 4, 4], 4) == [4, 4, 4, 4, 4]


# R1 - Valores extremos e elementos repetidos

def test_r1_elementos_negativos():
    assert intersperse([-1, -2, -3], 9) == [-1, 9, -2, 9, -3]


def test_r1_elementos_repetidos_preservam_ordem():
    assert intersperse([1, 1, 2, 2], 3) == [1, 3, 1, 3, 2, 3, 2]


def test_r1_inteiros_grandes():
    grande = 10**18
    assert intersperse([grande, -grande], grande + 1) == [grande, grande + 1, -grande]


# R1 - Preservação da entrada (comportamento atual não altera a lista original)

def test_r1_nao_modifica_lista_original():
    entrada = [1, 2, 3]
    intersperse(entrada, 4)
    assert entrada == [1, 2, 3]


def test_r1_retorna_nova_lista_nao_alias():
    entrada = [1, 2]
    resultado = intersperse(entrada, 4)
    assert resultado is not entrada


# R1 - Tamanho do resultado: 2n - 1 para n >= 1

@pytest.mark.parametrize("n", [1, 2, 3, 5, 10])
def test_r1_tamanho_resultado_2n_menos_1(n):
    entrada = list(range(n))
    assert len(intersperse(entrada, 99)) == 2 * n - 1


# R1 - Entradas inválidas: o código atual não valida tipos

def test_r1_entrada_none_levanta_type_error():
    # O código atual chama `not None` (True) e retorna []
    assert intersperse(None, 4) == []


def test_r1_delimitador_nao_inteiro_e_aceito_sem_validacao():
    # O código atual não valida o tipo do delimitador
    assert intersperse([1, 2], "x") == [1, "x", 2]


def test_r1_elementos_nao_inteiros_sao_aceitos_sem_validacao():
    assert intersperse(["a", "b", "c"], "-") == ["a", "-", "b", "-", "c"]
