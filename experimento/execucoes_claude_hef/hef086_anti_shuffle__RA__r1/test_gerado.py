import pytest
from alvo import anti_shuffle


# ---------------------------------------------------------------------------
# R1 - Ordenação dos caracteres de cada palavra por valor ASCII,
#      preservando a ordem das palavras e dos espaços.
# ---------------------------------------------------------------------------

def test_r1_palavra_unica_ja_ordenada():
    # 'Hi': 'H' (72) < 'i' (105), já está ordenada
    assert anti_shuffle('Hi') == 'Hi'


def test_r1_palavra_unica_desordenada():
    assert anti_shuffle('hello') == 'ehllo'


def test_r1_duas_palavras_com_pontuacao():
    assert anti_shuffle('Hello World!!!') == 'Hello !!!Wdlor'


def test_r1_ordem_das_palavras_preservada():
    assert anti_shuffle('zyx cba') == 'xyz abc'


def test_r1_ordenacao_por_ascii_maiusculas_antes_de_minusculas():
    # 'B' (66) < 'a' (97)
    assert anti_shuffle('aB') == 'Ba'


def test_r1_ordenacao_por_ascii_digitos_antes_de_letras():
    # '0' (48) < '9' (57) < 'a' (97)
    assert anti_shuffle('a9 0') == '9a 0'


def test_r1_caracteres_repetidos_sao_ordenados():
    assert anti_shuffle('banana') == 'aaabnn'


# ---------------------------------------------------------------------------
# R1 (cont.) - Preservação de espaços (split por ' ' mantém espaços vazios)
# ---------------------------------------------------------------------------

def test_r1_espaco_simples_entre_palavras_preservado():
    assert anti_shuffle('ba dc') == 'ab cd'


def test_r1_espacos_multiplos_consecutivos_preservados():
    # split(' ') gera strings vazias que são reunidas com ' ' novamente
    assert anti_shuffle('ba  dc') == 'ab  cd'


def test_r1_espaco_no_inicio_preservado():
    assert anti_shuffle(' ba') == ' ab'


def test_r1_espaco_no_fim_preservado():
    assert anti_shuffle('ba ') == 'ab '


def test_r1_multiplos_espacos_no_inicio_e_fim_preservados():
    assert anti_shuffle('  ba  ') == '  ab  '


# ---------------------------------------------------------------------------
# R1 (cont.) - Tratamento de whitespace que NÃO é espaço ' '
# (o código só separa por ' '; tabs e quebras de linha ficam dentro da palavra)
# ---------------------------------------------------------------------------

def test_r1_tab_nao_e_separador_ordena_junto_com_a_palavra():
    # '\t' (9) < 'a' (97) < 'b' (98)
    assert anti_shuffle('ba\tc') == '\tabc'


def test_r1_quebra_de_linha_nao_e_separador():
    # '\n' (10) < 'a' (97)
    assert anti_shuffle('ba\nc') == '\nabc'


# ---------------------------------------------------------------------------
# R1 (cont.) - Limites de tamanho de entrada
# ---------------------------------------------------------------------------

def test_r1_string_vazia_retorna_string_vazia():
    # ''.split(' ') == [''], sorted vazio -> ''
    assert anti_shuffle('') == ''


def test_r1_apenas_um_espaco():
    assert anti_shuffle(' ') == ' '


def test_r1_apenas_espacos_multiplos():
    assert anti_shuffle('   ') == '   '


def test_r1_um_unico_caractere():
    assert anti_shuffle('z') == 'z'


def test_r1_um_unico_caractere_com_espaco_ao_redor():
    assert anti_shuffle(' z ') == ' z '


# ---------------------------------------------------------------------------
# R1 (cont.) - Caracteres não ASCII (ordenação por code point do Python)
# ---------------------------------------------------------------------------

def test_r1_caracteres_nao_ascii_ordenados_por_codepoint():
    # 'é' (233) > 'a' (97) > '1' (49)? -> ordem: '1'(49) 'a'(97) 'é'(233)
    assert anti_shuffle('éa1') == '1aé'


# ---------------------------------------------------------------------------
# R1 (cont.) - Entradas inválidas: o código não valida tipo; comportamento atual
# ---------------------------------------------------------------------------

def test_r1_entrada_none_levanta_attribute_error():
    with pytest.raises(AttributeError):
        anti_shuffle(None)


def test_r1_entrada_inteira_levanta_attribute_error():
    with pytest.raises(AttributeError):
        anti_shuffle(123)


def test_r1_entrada_lista_levanta_attribute_error():
    # list não possui método split(' ') como str
    with pytest.raises(AttributeError):
        anti_shuffle(['ba', 'dc'])


def test_r1_entrada_bytes_levanta_type_error():
    # bytes.split(' ') com str argumento -> TypeError
    with pytest.raises(TypeError):
        anti_shuffle(b'ba dc')
