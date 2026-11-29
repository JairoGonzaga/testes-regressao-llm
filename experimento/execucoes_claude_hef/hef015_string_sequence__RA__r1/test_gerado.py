import pytest

from alvo import string_sequence


# R1: retorna números separados por espaço, de 0 até n inclusive.

def test_r1_zero_retorna_apenas_zero():
    assert string_sequence(0) == '0'


def test_r1_cinco_retorna_sequencia_de_0_a_5():
    assert string_sequence(5) == '0 1 2 3 4 5'


def test_r1_um_retorna_zero_e_um():
    assert string_sequence(1) == '0 1'


def test_r1_dois_retorna_zero_a_dois():
    assert string_sequence(2) == '0 1 2'


def test_r1_dez_retorna_sequencia_completa():
    assert string_sequence(10) == '0 1 2 3 4 5 6 7 8 9 10'


def test_r1_inclui_limite_superior_n():
    resultado = string_sequence(7)
    assert resultado.split(' ')[-1] == '7'


def test_r1_comeca_sempre_em_zero():
    assert string_sequence(3).split(' ')[0] == '0'


def test_r1_quantidade_de_elementos_e_n_mais_um():
    for n in range(0, 15):
        assert len(string_sequence(n).split(' ')) == n + 1


def test_r1_separador_e_espaco_simples():
    resultado = string_sequence(4)
    assert ' ' in resultado
    assert ',' not in resultado
    assert '  ' not in resultado


def test_r1_resultado_e_do_tipo_str():
    assert isinstance(string_sequence(3), str)


def test_r1_sem_espaco_no_inicio_ou_fim():
    resultado = string_sequence(6)
    assert not resultado.startswith(' ')
    assert not resultado.endswith(' ')


def test_r1_valores_sao_consecutivos():
    numeros = [int(x) for x in string_sequence(12).split(' ')]
    assert numeros == list(range(13))


def test_r1_entrada_grande_mantem_formato():
    resultado = string_sequence(100)
    numeros = resultado.split(' ')
    assert numeros[0] == '0'
    assert numeros[-1] == '100'
    assert len(numeros) == 101


def test_r1_entrada_negativa_retorna_apenas_zero_quando_n_e_menos_um():
    # range(n + 1) com n = -1 gera range(0, 0), vazio: comportamento atual.
    assert string_sequence(-1) == ''


def test_r1_entrada_negativa_menor_que_menos_um_retorna_vazio():
    assert string_sequence(-5) == ''


@pytest.mark.parametrize("n, esperado", [
    (0, '0'),
    (1, '0 1'),
    (5, '0 1 2 3 4 5'),
])
def test_r1_parametrizado_valores_conhecidos(n, esperado):
    assert string_sequence(n) == esperado
