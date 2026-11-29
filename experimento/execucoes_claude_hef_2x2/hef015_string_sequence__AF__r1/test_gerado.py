import pytest

from alvo import string_sequence


# R1 — Retorna uma string com os números de 0 até n (inclusive), separados por espaço.

def test_r1_exemplo_docstring_zero():
    # Exemplo da docstring: n = 0 produz apenas '0'.
    assert string_sequence(0) == "0"


def test_r1_exemplo_docstring_cinco():
    # Exemplo da docstring: n = 5 produz '0 1 2 3 4 5'.
    assert string_sequence(5) == "0 1 2 3 4 5"


def test_r1_limite_inferior_zero_sem_espacos():
    # Fronteira inferior: n = 0 não deve conter separadores.
    resultado = string_sequence(0)
    assert " " not in resultado
    assert resultado == "0"


def test_r1_limite_um_inclui_extremos():
    # Fronteira pequena: n = 1 deve incluir 0 e 1 (inclusive).
    assert string_sequence(1) == "0 1"


def test_r1_inclui_n_inclusive():
    # O valor n deve aparecer no final da sequência (inclusive).
    resultado = string_sequence(7)
    assert resultado.split(" ")[-1] == "7"


def test_r1_sequencia_completa_e_ordenada():
    # Todos os números de 0 a n aparecem, em ordem crescente, separados por espaço.
    n = 10
    esperado = " ".join(str(i) for i in range(n + 1))
    assert string_sequence(n) == esperado


def test_r1_quantidade_de_elementos_igual_n_mais_um():
    # A sequência contém exatamente n + 1 números.
    n = 12
    assert len(string_sequence(n).split(" ")) == n + 1


def test_r1_separador_e_espaco_simples():
    # Os números são delimitados por exatamente um espaço.
    resultado = string_sequence(4)
    assert resultado == "0 1 2 3 4"
    assert "  " not in resultado


def test_r1_retorna_string():
    # O tipo de retorno é str.
    assert isinstance(string_sequence(3), str)


@pytest.mark.parametrize("n", [0, 1, 2, 3, 5, 9, 20])
def test_r1_parametrizado_sequencia_crescente_de_zero_a_n(n):
    # Para diversos valores de n, a sequência vai de 0 a n sem lacunas.
    valores = [int(x) for x in string_sequence(n).split(" ")]
    assert valores == list(range(n + 1))
