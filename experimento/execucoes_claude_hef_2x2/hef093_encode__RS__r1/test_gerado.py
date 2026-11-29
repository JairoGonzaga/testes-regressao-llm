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
# R1 - Troca de caixa (swapcase) em todas as letras
# ---------------------------------------------------------------------------

def test_r1_troca_caixa_consoantes_minusculas_para_maiusculas():
    # 'bcdfg' não contém vogais: deve apenas trocar a caixa
    assert encode('bcdfg') == 'BCDFG'


def test_r1_troca_caixa_consoantes_maiusculas_para_minusculas():
    assert encode('BCDFG') == 'bcdfg'


def test_r1_troca_caixa_mista_consoantes():
    assert encode('bCdFg') == 'BcDfG'


# ---------------------------------------------------------------------------
# R1 - Substituição de vogais: deslocamento de +2 no alfabeto (ord + 2)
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


def test_r1_vogal_a_maiuscula_vira_c_minuscula():
    # 'A' -> swapcase 'a' -> 'a' + 2 = 'c'
    assert encode('A') == 'c'


def test_r1_vogal_e_maiuscula_vira_g_minuscula():
    assert encode('E') == 'g'


def test_r1_vogal_i_maiuscula_vira_k_minuscula():
    assert encode('I') == 'k'


def test_r1_vogal_o_maiuscula_vira_q_minuscula():
    assert encode('O') == 'q'


def test_r1_vogal_u_maiuscula_vira_w_minuscula():
    assert encode('U') == 'w'


def test_r1_todas_as_vogais_minusculas():
    assert encode('aeiou') == 'CGKQW'


def test_r1_todas_as_vogais_maiusculas():
    assert encode('AEIOU') == 'cgkqw'


# ---------------------------------------------------------------------------
# R1 - Vogais X consoantes: apenas vogais são substituídas
# ---------------------------------------------------------------------------

def test_r1_consoante_nao_e_substituida_por_deslocamento():
    # 'b' é consoante: só troca caixa, sem deslocamento
    assert encode('b') == 'B'


def test_r1_letra_y_nao_e_tratada_como_vogal():
    assert encode('y') == 'Y'
    assert encode('Y') == 'y'


def test_r1_consoantes_proximas_de_vogais_nao_sao_substituidas():
    # 'd' (vizinha de 'c'), 'f' (vizinha de 'e'), 'h' (vizinha de 'g')
    assert encode('dfh') == 'DFH'


def test_r1_letra_imediatamente_antes_de_vogal_nao_e_substituida():
    # 'z' e 'x' não são vogais
    assert encode('xz') == 'XZ'


# ---------------------------------------------------------------------------
# R1 - Valores-limite do deslocamento (vogal 'u' + 2 ultrapassa a vogal)
# ---------------------------------------------------------------------------

def test_r1_limite_u_maiuscula_minuscula_mapeamento_correto():
    assert encode('uU') == 'Ww'


# ---------------------------------------------------------------------------
# R1 - Mensagens com espaços, pontuação e outros caracteres (caminho de passagem)
# ---------------------------------------------------------------------------

def test_r1_espacos_sao_preservados():
    assert encode('a b') == 'C B'


def test_r1_espacos_multiplos_preservados():
    assert encode('a  e') == 'C  G'


def test_r1_digitos_sao_preservados_sem_alteracao():
    assert encode('a1e2') == 'C1G2'


def test_r1_pontuacao_e_preservada():
    assert encode('a,e!') == 'C,G!'


def test_r1_quebra_de_linha_e_preservada():
    assert encode('a\ne') == 'C\nG'


# ---------------------------------------------------------------------------
# R1 - Caminhos limite: entrada vazia e de um único caractere
# ---------------------------------------------------------------------------

def test_r1_string_vazia_retorna_string_vazia():
    assert encode('') == ''


def test_r1_um_caractere_consoante_minuscula():
    assert encode('z') == 'Z'


def test_r1_um_caractere_consoante_maiuscula():
    assert encode('Z') == 'z'


def test_r1_um_caractere_nao_letra_permanece_igual():
    assert encode('!') == '!'


def test_r1_um_espaco_permanece_igual():
    assert encode(' ') == ' '


# ---------------------------------------------------------------------------
# R1 - Entradas com todas as letras do alfabeto
# ---------------------------------------------------------------------------

def test_r1_alfabeto_minusculo_completo():
    assert encode('abcdefghijklmnopqrstuvwxyz') == 'CBCDGFGHKJKLMNQPQRSTWVWXYZ'


def test_r1_alfabeto_maiusculo_completo():
    assert encode('ABCDEFGHIJKLMNOPQRSTUVWXYZ') == 'cbcdgfghkjklmnqpqrstwvwxyz'


# ---------------------------------------------------------------------------
# R1 - Entradas inválidas: o código não valida tipo; deve levantar exceção
# ---------------------------------------------------------------------------

def test_r1_entrada_none_levanta_attribute_error():
    with pytest.raises(AttributeError):
        encode(None)


def test_r1_entrada_inteiro_levanta_attribute_error():
    with pytest.raises(AttributeError):
        encode(123)


def test_r1_entrada_lista_levanta_attribute_error():
    with pytest.raises(AttributeError):
        encode(['a', 'e'])


def test_r1_entrada_bytes_levanta_attribute_error():
    # bytes não possui swapcase()
    with pytest.raises(AttributeError):
        encode(b'ae')


# ---------------------------------------------------------------------------
# R1 - Caracteres Unicode não ASCII (comportamento atual preservado)
# ---------------------------------------------------------------------------

def test_r1_letra_acentuada_nao_e_vogal_para_o_codigo():
    # 'á' não está em "aeiouAEIOU": apenas troca caixa
    assert encode('á') == 'Á'


def test_r1_letra_acentuada_maiuscula_nao_e_substituida():
    assert encode('É') == 'é'
