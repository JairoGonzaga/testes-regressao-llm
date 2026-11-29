import pytest

from alvo import sort_numbers


# ---------------------------------------------------------------------------
# R1 — Ordenação de números por extenso, do menor para o maior
# ---------------------------------------------------------------------------

def test_r1_exemplo_da_docstring():
    assert sort_numbers('three one five') == 'one three five'


def test_r1_ordena_todas_as_palavras_validas_do_menor_para_o_maior():
    entrada = 'nine eight seven six five four three two one zero'
    assert sort_numbers(entrada) == 'zero one two three four five six seven eight nine'


def test_r1_ordem_ja_correta_permanece_igual():
    assert sort_numbers('zero one two three') == 'zero one two three'


def test_r1_ordem_inversa_e_ordenada():
    assert sort_numbers('nine eight') == 'eight nine'


def test_r1_palavras_repetidas_sao_mantidas():
    assert sort_numbers('two one two one') == 'one one two two'


def test_r1_palavra_unica_retorna_a_propria_palavra():
    assert sort_numbers('seven') == 'seven'


def test_r1_zero_e_menor_que_um():
    assert sort_numbers('one zero') == 'zero one'


def test_r1_nove_e_maior_que_oito():
    assert sort_numbers('nine eight') == 'eight nine'


# ---------------------------------------------------------------------------
# R1 — Valores-limite e casos de borda da entrada
# ---------------------------------------------------------------------------

def test_r1_entrada_vazia_retorna_string_vazia():
    assert sort_numbers('') == ''


def test_r1_apenas_espacos_retorna_string_vazia():
    assert sort_numbers('   ') == ''


def test_r1_espacos_extras_no_inicio_sao_ignorados():
    assert sort_numbers('   three one') == 'one three'


def test_r1_espacos_extras_no_fim_sao_ignorados():
    assert sort_numbers('three one   ') == 'one three'


def test_r1_espacos_multiplos_entre_palavras_sao_ignorados():
    assert sort_numbers('three    one     five') == 'one three five'


def test_r1_espacos_no_meio_e_nas_bordas_combinados():
    assert sort_numbers('  five   zero  ') == 'zero five'


# ---------------------------------------------------------------------------
# R1 — Entradas inválidas (comportamento atual: KeyError)
# ---------------------------------------------------------------------------

def test_r1_palavra_desconhecida_levanta_key_error():
    with pytest.raises(KeyError):
        sort_numbers('three ten one')


def test_r1_digito_numerico_levanta_key_error():
    with pytest.raises(KeyError):
        sort_numbers('1 two')


def test_r1_maiusculas_levantam_key_error():
    with pytest.raises(KeyError):
        sort_numbers('Three One')


def test_r1_palavra_com_espaco_interno_levanta_key_error():
    with pytest.raises(KeyError):
        sort_numbers('thr ee one')


def test_r1_palavra_parcial_levanta_key_error():
    with pytest.raises(KeyError):
        sort_numbers('thre one')


def test_r1_tabulacao_nao_e_separador_e_levanta_key_error():
    with pytest.raises(KeyError):
        sort_numbers('three\tone')


def test_r1_quebra_de_linha_nao_e_separador_e_levanta_key_error():
    with pytest.raises(KeyError):
        sort_numbers('three\none')
