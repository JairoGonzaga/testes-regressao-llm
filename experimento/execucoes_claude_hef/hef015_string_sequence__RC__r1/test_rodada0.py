import pytest

from alvo import string_sequence


# R1 — Retorna números separados por espaço, de 0 até n inclusive.

def test_r1_zero_retorna_apenas_zero():
    # Exemplo da docstring: string_sequence(0) == '0'
    assert string_sequence(0) == '0'


def test_r1_cinco_retorna_sequencia_de_0_a_5():
    # Exemplo da docstring: string_sequence(5) == '0 1 2 3 4 5'
    assert string_sequence(5) == '0 1 2 3 4 5'


def test_r1_um_retorna_zero_e_um():
    # Valor-limite logo acima do zero: range(2) -> [0, 1]
    assert string_sequence(1) == '0 1'


def test_r1_dois_retorna_zero_a_dois():
    assert string_sequence(2) == '0 1 2'


def test_r1_inclui_o_limite_superior_n():
    # n é inclusivo: o último elemento deve ser exatamente n
    resultado = string_sequence(7)
    assert resultado.split(' ')[-1] == '7'


def test_r1_quantidade_de_elementos_e_n_mais_um():
    # Para n, a sequência tem n + 1 elementos
    for n in range(0, 15):
        assert len(string_sequence(n).split(' ')) == n + 1


def test_r1_separador_e_espaco_simples():
    # Elementos delimitados por um único espaço, sem espaços extras
    assert string_sequence(3) == '0 1 2 3'
    assert '  ' not in string_sequence(10)
    assert not string_sequence(10).startswith(' ')
    assert not string_sequence(10).endswith(' ')


def test_r1_sem_separador_apos_ultimo_elemento():
    assert string_sequence(4).endswith('4')
    assert not string_sequence(4).endswith(' ')


def test_r1_retorna_tipo_str():
    assert isinstance(string_sequence(0), str)
    assert isinstance(string_sequence(5), str)


def test_r1_sequencia_crescente_consecutiva():
    # Números consecutivos, começando em 0, sem pulos
    valores = [int(x) for x in string_sequence(12).split(' ')]
    assert valores == list(range(13))


def test_r1_valor_grande_mantem_formato():
    # Verifica o comportamento para uma entrada maior que o uso típico
    esperado = ' '.join(str(x) for x in range(101))
    assert string_sequence(100) == esperado


def test_r1_n_negativo_retorna_string_vazia():
    # Comportamento atual com entrada inválida: range(n + 1) vazio para n < -1
    # e para n == -1 também produz lista vazia.
    assert string_sequence(-1) == ''


def test_r1_n_muito_negativo_retorna_string_vazia():
    assert string_sequence(-5) == ''


@pytest.mark.parametrize("n, esperado", [
    (0, '0'),
    (1, '0 1'),
    (2, '0 1 2'),
    (5, '0 1 2 3 4 5'),
])
def test_r1_parametrizado_valores_representativos(n, esperado):
    assert string_sequence(n) == esperado
