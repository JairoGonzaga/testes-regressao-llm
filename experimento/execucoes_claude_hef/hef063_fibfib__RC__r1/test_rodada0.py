import pytest

from alvo import fibfib


# R1 - Casos base da sequência
def test_r1_caso_base_n_zero_retorna_zero():
    assert fibfib(0) == 0


def test_r1_caso_base_n_um_retorna_zero():
    assert fibfib(1) == 0


def test_r1_caso_base_n_dois_retorna_um():
    assert fibfib(2) == 1


# R1 - Valores da docstring
def test_r1_exemplo_docstring_n_um():
    assert fibfib(1) == 0


def test_r1_exemplo_docstring_n_cinco():
    assert fibfib(5) == 4


def test_r1_exemplo_docstring_n_oito():
    assert fibfib(8) == 24


# R1 - Relação de recorrência: fibfib(n) = fibfib(n-1) + fibfib(n-2) + fibfib(n-3)
@pytest.mark.parametrize("n", [3, 4, 5, 6, 7, 8, 9, 10, 15, 20])
def test_r1_recorrencia_para_n_maior_que_dois(n):
    assert fibfib(n) == fibfib(n - 1) + fibfib(n - 2) + fibfib(n - 3)


# R1 - Valores de sequência fixados (valores atuais do código)
@pytest.mark.parametrize(
    "n, esperado",
    [
        (0, 0),
        (1, 0),
        (2, 1),
        (3, 1),
        (4, 2),
        (5, 4),
        (6, 7),
        (7, 13),
        (8, 24),
        (9, 44),
        (10, 81),
        (11, 149),
        (12, 274),
    ],
)
def test_r1_valores_sequencia_fixados(n, esperado):
    assert fibfib(n) == esperado


# R1 - Limite logo acima dos casos base (primeiro caso recursivo)
def test_r1_limite_primeiro_caso_recursivo_n_tres():
    # fibfib(3) = fibfib(2) + fibfib(1) + fibfib(0) = 1 + 0 + 0
    assert fibfib(3) == 1


# R1 - Tipo de retorno
def test_r1_retorna_inteiro():
    assert isinstance(fibfib(10), int)


# Entradas negativas: o código não as trata explicitamente.
# Para n < 0 não há caso base, então a recursão não termina (RecursionError).
def test_r1_entrada_negativa_causa_recursion_error():
    with pytest.raises(RecursionError):
        fibfib(-1)
