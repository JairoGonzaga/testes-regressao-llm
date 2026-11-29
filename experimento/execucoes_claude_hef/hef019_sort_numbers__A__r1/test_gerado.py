import pytest

from alvo import sort_numbers


# R1 — Entrada: string delimitada por espaços com números por extenso de 'zero' a 'nine'.
# R1 — Saída: a mesma string, com as palavras ordenadas do menor para o maior.


def test_r1_exemplo_da_docstring():
    # Caso exato da docstring.
    assert sort_numbers('three one five') == 'one three five'


def test_r1_todos_os_digitos_em_ordem_reversa():
    entrada = 'nine eight seven six five four three two one zero'
    esperado = 'zero one two three four five six seven eight nine'
    assert sort_numbers(entrada) == esperado


def test_r1_todos_os_digitos_ja_ordenados():
    entrada = 'zero one two three four five six seven eight nine'
    assert sort_numbers(entrada) == entrada


def test_r1_palavra_unica():
    assert sort_numbers('seven') == 'seven'


def test_r1_palavras_repetidas_permanecem_todas():
    assert sort_numbers('two zero two one') == 'zero one two two'


def test_r1_menor_e_maior_valor_nas_extremidades():
    assert sort_numbers('nine zero') == 'zero nine'


def test_r1_sem_alterar_os_tokens_apenas_reordenar():
    entrada = 'eight three five one'
    saida = sort_numbers(entrada)
    assert sorted(saida.split()) == sorted(entrada.split())
    assert saida == 'one three five eight'


def test_r1_saida_e_string():
    assert isinstance(sort_numbers('four two'), str)


def test_r1_entrada_vazia_retorna_string_vazia():
    # Fronteira: zero tokens. A regra exige uma string delimitada por espaços;
    # uma string vazia não contém números e deve resultar em string vazia.
    assert sort_numbers('') == ''


@pytest.mark.parametrize(
    'entrada, esperado',
    [
        ('one', 'one'),
        ('one two', 'one two'),
        ('two one', 'one two'),
        ('five four three two one zero', 'zero one two three four five'),
    ],
)
def test_r1_parametrizado_ordenacao(entrada, esperado):
    assert sort_numbers(entrada) == esperado
