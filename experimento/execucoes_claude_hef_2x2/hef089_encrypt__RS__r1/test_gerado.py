import pytest
from alvo import encrypt


# R1 — Rotação do alfabeto: cada letra avança 4 posições (2*2) no alfabeto, com wrap-around.

# --- Exemplos da docstring (R1) ---

def test_r1_exemplo_hi():
    assert encrypt('hi') == 'lm'


def test_r1_exemplo_asdfghjkl():
    assert encrypt('asdfghjkl') == 'ewhjklnop'


def test_r1_exemplo_gf():
    assert encrypt('gf') == 'kj'


def test_r1_exemplo_et():
    assert encrypt('et') == 'ix'


# --- Caminho do if (letra pertence ao alfabeto minúsculo) ---

def test_r1_letra_a_avanca_para_e():
    assert encrypt('a') == 'e'


def test_r1_letra_z_faz_wrap_around_para_d():
    # Valor-limite superior do alfabeto: 'z' (índice 25) -> (25+4) % 26 = 3 -> 'd'
    assert encrypt('z') == 'd'


def test_r1_letra_w_limite_inferior_do_wrap():
    # 'w' (índice 22) -> (22+4) % 26 = 0 -> 'a'
    assert encrypt('w') == 'a'


def test_r1_letra_v_antes_do_wrap():
    # 'v' (índice 21) -> (21+4) % 26 = 25 -> 'z' (último valor sem wrap)
    assert encrypt('v') == 'z'


def test_r1_todas_as_letras_minusculas():
    entrada = 'abcdefghijklmnopqrstuvwxyz'
    esperado = 'efghijklmnopqrstuvwxyzabcd'
    assert encrypt(entrada) == esperado


def test_r1_rotacao_preserva_ordem_e_comprimento():
    entrada = 'abcxyz'
    saida = encrypt(entrada)
    assert len(saida) == len(entrada)
    assert saida == 'efgbcd'


# --- Caminho do else (caracteres fora de 'abcdefghijklmnopqrstuvwxyz') ---

def test_r1_maiuscula_nao_e_cifrada():
    # 'A' não está em d, então é copiado sem alteração
    assert encrypt('A') == 'A'


def test_r1_maiusculas_mantidas_mesmo_misturadas():
    assert encrypt('Hi') == 'Hm'


def test_r1_digito_e_copiado():
    assert encrypt('1') == '1'


def test_r1_digitos_misturados_com_letras():
    assert encrypt('a1b2') == 'e1f2'


def test_r1_espaco_e_copiado():
    assert encrypt('a b') == 'e f'


def test_r1_pontuacao_e_copiada():
    assert encrypt('a!b?') == 'e!f?'


def test_r1_caractere_acentuado_e_copiado():
    assert encrypt('é') == 'é'


def test_r1_simbolos_sem_letras():
    assert encrypt('!@#$%') == '!@#$%'


# --- Caminhos de entrada vazia e de laço ---

def test_r1_string_vazia_retorna_vazia():
    # Laço não executa; retorno é a string inicial vazia
    assert encrypt('') == ''


def test_r1_um_unico_caractere_nao_cifrado():
    assert encrypt('q') == 'u'


def test_r1_string_somente_com_espacos():
    assert encrypt('   ') == '   '


def test_r1_string_longa_repetitiva():
    assert encrypt('aaaa') == 'eeee'


# --- Entradas inválidas (comportamento atual: tipos não-str) ---

def test_r1_entrada_none_levanta_type_error():
    # Iterar sobre None levanta TypeError
    with pytest.raises(TypeError):
        encrypt(None)


def test_r1_entrada_inteiro_levanta_type_error():
    # Iterar sobre int levanta TypeError
    with pytest.raises(TypeError):
        encrypt(123)


def test_r1_entrada_lista_de_caracteres_retorna_string():
    # Lista de caracteres é iterável; cada item é tratado como caractere
    assert encrypt(['a', 'b']) == 'ef'


def test_r1_lista_com_item_nao_string_levanta_erro():
    # 'in' em string com item não-str (inteiro) levanta TypeError
    with pytest.raises(TypeError):
        encrypt([1])
