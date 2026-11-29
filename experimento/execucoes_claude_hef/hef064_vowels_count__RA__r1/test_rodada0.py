import pytest
from alvo import vowels_count


# ---------------------------------------------------------------------------
# R1 — Contagem de vogais 'aeiouAEIOU' e 'y'/'Y' somente no final da palavra
# ---------------------------------------------------------------------------

# Exemplos da docstring
def test_r1_exemplo_docstring_abcde():
    assert vowels_count("abcde") == 2


def test_r1_exemplo_docstring_acedy():
    assert vowels_count("ACEDY") == 3


# Caminho: contagem de vogais minúsculas (sem 'y' final)
def test_r1_vogais_minusculas_todas():
    assert vowels_count("aeiou") == 5


# Caminho: contagem de vogais maiúsculas
def test_r1_vogais_maiusculas_todas():
    assert vowels_count("AEIOU") == 5


# Caminho: mistura de maiúsculas e minúsculas
def test_r1_vogais_mistas_caixa():
    assert vowels_count("aEiOu") == 5


# Caminho: string sem vogais e sem 'y' final
def test_r1_sem_vogais_retorna_zero():
    assert vowels_count("bcdfg") == 0


# Caminho: 'y' no meio da palavra não conta
def test_r1_y_no_meio_nao_conta():
    assert vowels_count("sync") == 0


def test_r1_y_no_meio_com_vogal_no_fim():
    # 'y' no meio não conta; apenas 'a' e 'e' do fim contam
    assert vowels_count("ayae") == 3


# Caminho: 'y' minúsculo no final conta (if s[-1] == 'y')
def test_r1_y_minusculo_final_conta():
    assert vowels_count("happy") == 2


# Caminho: 'Y' maiúsculo no final conta (or s[-1] == 'Y')
def test_r1_y_maiusculo_final_conta():
    assert vowels_count("HAPPY") == 2


def test_r1_y_maiusculo_final_palavra_so_y():
    assert vowels_count("Y") == 1


def test_r1_y_minusculo_final_palavra_so_y():
    assert vowels_count("y") == 1


# Caminho: 'y' final com vogais antes
def test_r1_y_final_sem_outras_vogais():
    assert vowels_count("bcdy") == 1


# Valor-limite: string de um caractere
def test_r1_um_caractere_vogal():
    assert vowels_count("a") == 1


def test_r1_um_caractere_consoante():
    assert vowels_count("b") == 0


# Valor-limite: 'y' não é vogal quando não está no final, mesmo sendo a última letra antes de outra
def test_r1_y_antes_de_consoante_nao_conta():
    assert vowels_count("yb") == 0


# Caminho: 'y' seguido de letra que não é o último caractere
def test_r1_y_inicio_palavra_nao_final():
    assert vowels_count("yes") == 1


# Caminho: string vazia — s[-1] lança IndexError (comportamento atual)
def test_r1_entrada_vazia_levanta_indexerror():
    with pytest.raises(IndexError):
        vowels_count("")


# Entrada com caracteres não alfabéticos: são ignorados na contagem
def test_r1_caracteres_nao_alfabeticos_ignorados():
    assert vowels_count("a1e2i3o!u") == 5


# Entrada com espaços
def test_r1_espaco_nao_conta():
    assert vowels_count("a e i o u") == 5


# Último caractere não-letra: 'y' antes de espaço não é considerado final
def test_r1_y_seguido_de_espaco_nao_conta_como_final():
    assert vowels_count("ay ") == 1


# Entrada apenas com vogais e 'y' final
def test_r1_apenas_vogais_mais_y_final():
    assert vowels_count("aeiouy") == 6


# Entrada com acento: caracteres acentuados não são vogais da lista
def test_r1_vogais_acentuadas_nao_contam():
    assert vowels_count("áéíóú") == 0


# Entrada longa para garantir o laço sobre toda a string
def test_r1_string_longa():
    s = "a" * 1000 + "b" * 1000 + "y"
    assert vowels_count(s) == 1001
