import pytest
from alvo import encode


# ---------------------------------------------------------------------------
# R1 - Exemplos da docstring
# ---------------------------------------------------------------------------

def test_r1_exemplo_docstring_test():
    assert encode('test') == 'TGST'


def test_r1_exemplo_docstring_this_is_a_message():
    assert encode('This is a message') == 'tHKS KS C MGSSCGG'


# ---------------------------------------------------------------------------
# R1 - Inversão de caixa (swapcase) em todas as letras
# ---------------------------------------------------------------------------

def test_r1_swapcase_consoantes_minusculas_viram_maiusculas():
    assert encode('bcdfg') == 'BCDFG'


def test_r1_swapcase_consoantes_maiusculas_viram_minusculas():
    assert encode('BCDFG') == 'bcdfg'


def test_r1_swapcase_misto_consoantes():
    assert encode('bCdFg') == 'BcDfG'


# ---------------------------------------------------------------------------
# R1 - Vogais minúsculas substituídas por letra 2 posições à frente
# ---------------------------------------------------------------------------

def test_r1_vogal_a_minuscula_vira_c_maiuscula():
    # 'a' -> swapcase 'A' -> 'A' + 2 = 'C'
    assert encode('a') == 'C'


def test_r1_vogal_e_minuscula_vira_g_maiuscula():
    assert encode('e') == 'G'


def test_r1_vogal_i_minuscula_vira_k_maiuscula():
    assert encode('i') == 'K'


def test_r1_vogal_o_minuscula_vira_q_maiuscula():
    assert encode('o') == 'Q'


def test_r1_vogal_u_minuscula_vira_w_maiuscula():
    assert encode('u') == 'W'


# ---------------------------------------------------------------------------
# R1 - Vogais maiúsculas: swapcase para minúscula, depois +2 (minúscula)
# ---------------------------------------------------------------------------

def test_r1_vogal_a_maiuscula_vira_c_minuscula():
    assert encode('A') == 'c'


def test_r1_vogal_e_maiuscula_vira_g_minuscula():
    assert encode('E') == 'g'


def test_r1_vogal_i_maiuscula_vira_k_minuscula():
    assert encode('I') == 'k'


def test_r1_vogal_o_maiuscula_vira_q_minuscula():
    assert encode('O') == 'q'


def test_r1_vogal_u_maiuscula_vira_w_minuscula():
    assert encode('U') == 'w'


# ---------------------------------------------------------------------------
# R1 - Consoantes não são substituídas (apenas invertidas de caixa)
# ---------------------------------------------------------------------------

def test_r1_consoante_nao_sofre_deslocamento():
    assert encode('b') == 'B'
    assert encode('z') == 'Z'
    assert encode('Z') == 'z'


def test_r1_letra_y_nao_e_vogal_no_codigo():
    # 'y' não está em "aeiouAEIOU": apenas swapcase
    assert encode('y') == 'Y'
    assert encode('Y') == 'y'


# ---------------------------------------------------------------------------
# R1 - Valores-limite do alfabeto para vogais (u/U é a última vogal)
# ---------------------------------------------------------------------------

def test_r1_limite_vogal_mais_alta_u_nao_ultrapassa_alfabeto_maiusculo():
    # 'u' -> 'U' -> 'W'; verifica que o deslocamento ocorre corretamente no limite
    assert encode('u') == 'W'
    assert encode('U') == 'w'


def test_r1_vogais_vizinhas_do_limite_nao_sao_deslocadas_incorretamente():
    # 'v' e 't' são consoantes próximas às vogais e não devem ser alteradas em deslocamento
    assert encode('t') == 'T'
    assert encode('v') == 'V'


# ---------------------------------------------------------------------------
# R1 - Entrada vazia
# ---------------------------------------------------------------------------

def test_r1_entrada_vazia_retorna_string_vazia():
    assert encode('') == ''


# ---------------------------------------------------------------------------
# R1 - Mensagem somente com vogais
# ---------------------------------------------------------------------------

def test_r1_somente_vogais_minusculas():
    assert encode('aeiou') == 'CGKQW'


def test_r1_somente_vogais_maiusculas():
    assert encode('AEIOU') == 'cgkqw'


def test_r1_somente_vogais_mistas():
    assert encode('aEiOu') == 'CgKqW'


# ---------------------------------------------------------------------------
# R1 - Mensagem somente com consoantes
# ---------------------------------------------------------------------------

def test_r1_somente_consoantes_minusculas():
    assert encode('xyz') == 'XYZ'


def test_r1_somente_consoantes_maiusculas():
    assert encode('XYZ') == 'xyz'


# ---------------------------------------------------------------------------
# R1 - Palavras com vogais e consoantes misturadas
# ---------------------------------------------------------------------------

def test_r1_palavra_com_mistura_vogais_consoantes():
    assert encode('Hello') == 'hGLLQ'




# ---------------------------------------------------------------------------
# R1 - Espaços e separação de palavras (entrada "assume only letters",
#      mas o código preserva caracteres não alfabéticos sem alterá-los)
# ---------------------------------------------------------------------------

def test_r1_espacos_sao_preservados():
    assert encode('a b') == 'C B'


def test_r1_multiplos_espacos_preservados():
    assert encode('a  b') == 'C  B'


# ---------------------------------------------------------------------------
# R1 - Caracteres não alfabéticos são preservados sem alteração
# ---------------------------------------------------------------------------

def test_r1_digitos_sao_preservados():
    assert encode('a1b2') == 'C1B2'


def test_r1_pontuacao_e_preservada():
    assert encode('a,b.') == 'C,B.'


def test_r1_caracteres_especiais_preservados():
    assert encode('!@#') == '!@#'


# ---------------------------------------------------------------------------
# R1 - Entradas inválidas (tipos não-string)
# ---------------------------------------------------------------------------

def test_r1_entrada_none_levanta_attribute_error():
    with pytest.raises(AttributeError):
        encode(None)


def test_r1_entrada_inteiro_levanta_attribute_error():
    with pytest.raises(AttributeError):
        encode(123)


def test_r1_entrada_lista_levanta_attribute_error():
    with pytest.raises(AttributeError):
        encode(['a', 'b'])


# ---------------------------------------------------------------------------
# R1 - Letras acentuadas / não-ASCII (comportamento atual: não são vogais
#      do conjunto, então apenas sofrem swapcase)
# ---------------------------------------------------------------------------

def test_r1_letra_acentuada_sofre_apenas_swapcase():
    assert encode('á') == 'Á'
    assert encode('Á') == 'á'


def test_r1_letra_c_cedilha_sofre_apenas_swapcase():
    assert encode('ç') == 'Ç'


# ---------------------------------------------------------------------------
# R1 - Idempotência parcial / propriedade de duas aplicações (comportamento atual)
# ---------------------------------------------------------------------------

def test_r1_aplicar_duas_vezes_nao_restaura_original_por_causa_do_deslocamento():
    # encode('a') == 'C'; encode('C') == 'c'
    assert encode(encode('a')) == 'c'
