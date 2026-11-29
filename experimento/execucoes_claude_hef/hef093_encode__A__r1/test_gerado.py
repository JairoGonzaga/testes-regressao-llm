import pytest
from alvo import encode


# R1 — Troca de caixa de todas as letras (maiúsculas viram minúsculas e vice-versa)
# R1 — Vogais substituídas pela letra 2 posições à frente no alfabeto inglês
# R1 — Premissa: apenas letras são consideradas


def test_r1_exemplo_da_docstring_test():
    # Exemplo fornecido na especificação
    assert encode('test') == 'TGST'


def test_r1_exemplo_da_docstring_this_is_a_message():
    # Exemplo fornecido na especificação
    assert encode('This is a message') == 'tHKS KS C MGSSCGG'


def test_r1_troca_caixa_minuscula_para_maiuscula_em_consoantes():
    # Consoantes minúsculas devem virar maiúsculas
    assert encode('bcd') == 'BCD'


def test_r1_troca_caixa_maiuscula_para_minuscula_em_consoantes():
    # Consoantes maiúsculas devem virar minúsculas
    assert encode('BCD') == 'bcd'


def test_r1_vogal_minuscula_substituida_por_letra_duas_posicoes_a_frente():
    # 'a' -> 'c' (2 posições à frente), com caixa invertida -> 'C'
    assert encode('a') == 'C'


def test_r1_vogal_maiuscula_substituida_por_letra_duas_posicoes_a_frente():
    # 'A' -> 'C' (2 posições à frente), com caixa invertida -> 'c'
    assert encode('A') == 'c'


def test_r1_todas_as_vogais_minusculas():
    # a->c, e->g, i->k, o->q, u->w; caixa invertida
    assert encode('aeiou') == 'CGKQW'


def test_r1_todas_as_vogais_maiusculas():
    # A->c, E->g, I->k, O->q, U->w; caixa invertida
    assert encode('AEIOU') == 'cgkqw'


def test_r1_vogais_com_caixa_mista():
    assert encode('aEiOu') == 'CgKqW'


def test_r1_vogal_u_avanca_para_w():
    # Fronteira superior do alfabeto dentro das vogais: 'u' -> 'w'
    assert encode('u') == 'W'


def test_r1_vogal_y_nao_e_tratada_como_vogal():
    # 'y' não consta na lista de vogais: apenas troca de caixa
    assert encode('y') == 'Y'
    assert encode('Y') == 'y'


def test_r1_consoante_nao_e_substituida_por_letra_deslocada():
    # Consoantes apenas trocam de caixa, sem deslocamento de letra
    assert encode('t') == 'T'
    assert encode('s') == 'S'


def test_r1_palavra_com_vogais_e_consoantes():
    # 'hello': h->H, e->g, l->L, l->L, o->q
    assert encode('hello') == 'HgLLQ'


def test_r1_preserva_espacos():
    # Premissa "apenas letras": espaços permanecem inalterados
    assert encode('a b') == 'C B'


def test_r1_string_vazia_retorna_string_vazia():
    # Fronteira: entrada vazia
    assert encode('') == ''


def test_r1_apenas_vogais_em_maiusculas_e_minusculas_se_invertem_e_deslocam():
    assert encode('Aa') == 'cC'
