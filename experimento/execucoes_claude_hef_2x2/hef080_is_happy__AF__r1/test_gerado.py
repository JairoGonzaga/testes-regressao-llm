import pytest
from alvo import is_happy


# R1 — Uma string é "happy" se seu comprimento for pelo menos 3 e
# cada 3 letras consecutivas forem distintas.


def test_r1_string_vazia_nao_e_happy():
    # Fronteira inferior: comprimento 0 < 3
    assert is_happy("") is False


def test_r1_uma_letra_nao_e_happy():
    # Exemplo da docstring: is_happy(a) => False
    assert is_happy("a") is False


def test_r1_duas_letras_iguais_nao_sao_happy():
    # Exemplo da docstring: is_happy(aa) => False
    assert is_happy("aa") is False


def test_r1_duas_letras_distintas_nao_sao_happy():
    # Comprimento 2 < 3, mesmo com letras distintas
    assert is_happy("ab") is False


def test_r1_fronteira_comprimento_tres_distinto_e_happy():
    # Fronteira: comprimento exatamente 3 com 3 letras distintas
    assert is_happy("adb") is True


def test_r1_fronteira_comprimento_tres_repetido_nao_e_happy():
    # Exemplo da docstring: is_happy(xyy) => False
    assert is_happy("xyy") is False


def test_r1_comprimento_quatro_todas_distintas_e_happy():
    # Exemplo da docstring: is_happy(abcd) => True
    assert is_happy("abcd") is True


def test_r1_comprimento_quatro_com_pares_repetidos_nao_e_happy():
    # Exemplo da docstring: is_happy(aabb) => False
    assert is_happy("aabb") is False


def test_r1_repeticao_em_janela_de_tres_consecutivas_nao_e_happy():
    # Letra repetida em janela de 3 consecutivas (posições 0 e 2): "abab"
    # as janelas são "aba" (repetida) e "bab" (repetida) -> False
    assert is_happy("abab") is False


def test_r1_repeticao_nao_consecutiva_fora_de_janela_de_tres_e_happy():
    # Cada janela de 3 consecutivas tem letras distintas: "abcabc"
    # janelas: "abc", "bca", "cab", "abc" -> todas distintas -> True
    assert is_happy("abcabc") is True


def test_r1_letra_repetida_a_distancia_tres_e_happy():
    # "abca": janelas "abc" e "bca", ambas distintas -> True
    # (a repetição de 'a' está a distância 3, fora de qualquer janela)
    assert is_happy("abca") is True


def test_r1_repeticao_no_final_nao_e_happy():
    # Janela final "bcc" contém repetição -> False
    assert is_happy("abcc") is False


def test_r1_repeticao_no_inicio_nao_e_happy():
    # Janela inicial "aab" contém repetição -> False
    assert is_happy("aab") is False
