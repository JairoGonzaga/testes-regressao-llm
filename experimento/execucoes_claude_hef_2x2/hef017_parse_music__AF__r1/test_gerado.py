import pytest
from alvo import parse_music


# R1 - Exemplo da docstring
def test_r1_exemplo_da_docstring():
    assert parse_music('o o| .| o| o| .| .| .| .| o o') == [4, 2, 1, 2, 2, 1, 1, 1, 1, 4, 4]


# R1 - Legenda: 'o' = 4 batidas
def test_r1_whole_note_vale_quatro_batidas():
    assert parse_music('o') == [4]


# R1 - Legenda: 'o|' = 2 batidas
def test_r1_half_note_vale_duas_batidas():
    assert parse_music('o|') == [2]


# R1 - Legenda: '.|' = 1 batida
def test_r1_quarter_note_vale_uma_batida():
    assert parse_music('.|') == [1]


# R1 - Separação por espaços: a ordem das notas é preservada
def test_r1_ordem_das_notas_preservada():
    assert parse_music('.| o| o') == [1, 2, 4]


# R1 - Sequência com apenas uma das figuras repetida
def test_r1_sequencia_de_todas_as_mesmas_notas():
    assert parse_music('o o o') == [4, 4, 4]
    assert parse_music('o| o|') == [2, 2]
    assert parse_music('.| .| .| .|') == [1, 1, 1, 1]


# R1 - Entrada vazia: nenhuma nota, lista vazia
def test_r1_string_vazia_retorna_lista_vazia():
    assert parse_music('') == []


# R1 - Notas separadas por múltiplos espaços não geram notas extras
def test_r1_espacos_multiplos_nao_criam_notas_extras():
    assert parse_music('o   o|  .|') == [4, 2, 1]
