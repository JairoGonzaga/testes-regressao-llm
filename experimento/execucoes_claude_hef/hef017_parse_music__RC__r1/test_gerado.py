import pytest
from typing import List

from alvo import parse_music


# ---------------------------------------------------------------------------
# R1 — Mapeamento de notas: 'o' = 4 batidas, 'o|' = 2 batidas, '.|' = 1 batida
# ---------------------------------------------------------------------------


def test_r1_nota_inteira_isolada_vale_quatro_batidas():
    assert parse_music('o') == [4]


def test_r1_meia_nota_isolada_vale_duas_batidas():
    assert parse_music('o|') == [2]


def test_r1_nota_de_um_quarto_isolada_vale_uma_batida():
    assert parse_music('.|') == [1]


def test_r1_exemplo_da_docstring():
    assert parse_music('o o| .| o| o| .| .| .| .| o o') == [4, 2, 1, 2, 2, 1, 1, 1, 1, 4, 4]


def test_r1_todas_as_notas_inteiras():
    assert parse_music('o o o o') == [4, 4, 4, 4]


def test_r1_todas_as_meias_notas():
    assert parse_music('o| o| o|') == [2, 2, 2]


def test_r1_todas_as_notas_de_um_quarto():
    assert parse_music('.| .| .| .|') == [1, 1, 1, 1]


def test_r1_ordem_das_notas_e_preservada():
    assert parse_music('.| o| o .|') == [1, 2, 4, 1]


def test_r1_mesma_nota_repetida_gera_mesmo_valor():
    assert parse_music('o| o| o|') == [2, 2, 2]


# ---------------------------------------------------------------------------
# R1 (caminho de separador) — split(' ') + filtro de tokens vazios (`if x`)
# ---------------------------------------------------------------------------


def test_r1_string_vazia_retorna_lista_vazia():
    assert parse_music('') == []


def test_r1_somente_espacos_retorna_lista_vazia():
    assert parse_music('   ') == []


def test_r1_espaco_unico_retorna_lista_vazia():
    assert parse_music(' ') == []


def test_r1_espacos_no_inicio_sao_ignorados():
    assert parse_music('   o o|') == [4, 2]


def test_r1_espacos_no_fim_sao_ignorados():
    assert parse_music('o o|   ') == [4, 2]


def test_r1_espacos_no_inicio_e_fim_sao_ignorados():
    assert parse_music('  .|  o  ') == [1, 4]


def test_r1_espacos_duplos_entre_notas_sao_ignorados():
    assert parse_music('o  o|   .|') == [4, 2, 1]


def test_r1_tokens_vazios_consecutivos_sao_descartados():
    assert parse_music('o     .|     o|') == [4, 1, 2]


def test_r1_string_sem_espacos_com_uma_unica_nota_valida():
    assert parse_music('o') == [4]


# ---------------------------------------------------------------------------
# R1 (caminho de erro) — token fora do mapeamento levanta KeyError
# ---------------------------------------------------------------------------


def test_r1_token_desconhecido_levanta_keyerror():
    with pytest.raises(KeyError):
        parse_music('x')


def test_r1_token_desconhecido_no_meio_da_sequencia_levanta_keyerror():
    with pytest.raises(KeyError):
        parse_music('o x o|')


def test_r1_token_com_barra_sem_ponto_levanta_keyerror():
    with pytest.raises(KeyError):
        parse_music('|')


def test_r1_token_com_ponto_sem_barra_levanta_keyerror():
    with pytest.raises(KeyError):
        parse_music('.')


def test_r1_token_inteiro_com_barra_invertida_levanta_keyerror():
    with pytest.raises(KeyError):
        parse_music('|o')


def test_r1_token_maiusculo_levanta_keyerror():
    with pytest.raises(KeyError):
        parse_music('O')


def test_r1_token_combinado_sem_espaco_levanta_keyerror():
    # 'o.|' não é token válido: split(' ') o mantém como um único token
    with pytest.raises(KeyError):
        parse_music('o.|')


def test_r1_nota_seguida_de_barra_extra_levanta_keyerror():
    with pytest.raises(KeyError):
        parse_music('o||')


def test_r1_tabulacao_nao_e_separador_e_levanta_keyerror():
    # split(' ') não divide em tab: 'o\to|' vira um único token inválido
    with pytest.raises(KeyError):
        parse_music('o\to|')


def test_r1_quebra_de_linha_nao_e_separador_e_levanta_keyerror():
    with pytest.raises(KeyError):
        parse_music('o\no|')


def test_r1_token_valido_seguido_de_token_invalido_levanta_keyerror():
    with pytest.raises(KeyError):
        parse_music('o| abc')


# ---------------------------------------------------------------------------
# R1 (tipo de retorno) — sempre lista de int
# ---------------------------------------------------------------------------


def test_r1_retorno_e_lista():
    assert isinstance(parse_music('o o|'), list)


def test_r1_elementos_do_retorno_sao_inteiros():
    resultado = parse_music('o o| .|')
    assert all(isinstance(v, int) for v in resultado)


def test_r1_retorno_vazio_e_lista():
    resultado = parse_music('')
    assert isinstance(resultado, list)
    assert resultado == []
