import pytest
from alvo import vowels_count


# R1 — Contagem de vogais (a, e, i, o, u, maiúsculas ou minúsculas) e 'y'/'Y' final.

# --- Exemplos da docstring ---

def test_r1_exemplo_docstring_abcde():
    assert vowels_count("abcde") == 2


def test_r1_exemplo_docstring_acedy():
    assert vowels_count("ACEDY") == 3


# --- Caminho: laço de contagem, cada vogal minúscula ---

@pytest.mark.parametrize("vogal", ["a", "e", "i", "o", "u"])
def test_r1_cada_vogal_minuscula_conta_uma(vogal):
    assert vowels_count(vogal) == 1


# --- Caminho: laço de contagem, cada vogal maiúscula ---

@pytest.mark.parametrize("vogal", ["A", "E", "I", "O", "U"])
def test_r1_cada_vogal_maiuscula_conta_uma(vogal):
    assert vowels_count(vogal) == 1


# --- Caminho: consoantes não contam ---

def test_r1_somente_consoantes_retorna_zero():
    assert vowels_count("bcdfg") == 0


def test_r1_consoantes_maiusculas_retornam_zero():
    assert vowels_count("BCDFG") == 0


# --- Caminho: 'y' no meio da palavra não conta (ramo if falso) ---



def test_r1_y_no_meio_com_vogal_final():
    # 'y' no meio não conta; apenas a vogal 'o' é contada.
    assert vowels_count("ayo") == 2


# --- Caminho: 'y' final minúsculo (ramo if verdadeiro, primeira condição) ---

def test_r1_y_final_minusculo_conta():
    assert vowels_count("y") == 1


def test_r1_y_final_minusculo_em_palavra_sem_vogais():
    assert vowels_count("bcdy") == 1




# --- Caminho: 'Y' final maiúsculo (ramo if verdadeiro, segunda condição) ---

def test_r1_y_final_maiusculo_conta():
    assert vowels_count("Y") == 1


def test_r1_y_final_maiusculo_em_palavra_sem_vogais():
    assert vowels_count("BCDY") == 1




# --- Valores-limite do 'y' final ---

def test_r1_palavra_terminando_em_y_sem_mais_nada_conta_uma_vez():
    # 'y' é a única letra: conta via ramo final e não há vogal no laço.
    assert vowels_count("y") == 1


def test_r1_palavra_terminando_em_z_nao_adiciona_y():
    # Último caractere não é 'y'/'Y': ramo final não executa.
    assert vowels_count("yz") == 0


def test_r1_palavra_terminando_em_consoante_com_y_no_meio():
    assert vowels_count("yb") == 0


def test_r1_y_inicial_e_final_conta_apenas_o_final():
    # 'y' inicial não entra no laço (não é vogal); só o 'y' final conta.
    assert vowels_count("yy") == 1




# --- Caminho: palavras mistas ---

def test_r1_palavra_mista_maiusculas_e_minusculas():
    assert vowels_count("AbCdEfY") == 3


def test_r1_palavra_com_todas_vogais_e_y_final():
    assert vowels_count("aeiouy") == 6


def test_r1_palavra_com_todas_vogais_maiusculas_e_y_final_maiusculo():
    assert vowels_count("AEIOUY") == 6


def test_r1_vogais_repetidas_sao_contadas_todas():
    assert vowels_count("aaaa") == 4


def test_r1_vogais_repetidas_com_y_final():
    assert vowels_count("aaaay") == 5


# --- Caminho: string vazia (s[-1] levanta IndexError) ---

def test_r1_string_vazia_levanta_indexerror():
    with pytest.raises(IndexError):
        vowels_count("")


# --- Caracteres não alfabéticos ---

def test_r1_caracteres_nao_alfabeticos_nao_contam():
    assert vowels_count("1 2 3 !@#") == 0


def test_r1_espacos_nao_contam_como_vogal():
    assert vowels_count("a e i o u") == 5




def test_r1_vogal_acentuada_nao_conta():
    # 'á' não está na lista de vogais do código.
    assert vowels_count("á") == 0


def test_r1_y_final_apos_caractere_nao_alfabetico():
    assert vowels_count("a!y") == 2


# --- Entradas inválidas (comportamento atual) ---

def test_r1_none_levanta_typeerror():
    with pytest.raises(TypeError):
        vowels_count(None)


def test_r1_inteiro_levanta_typeerror():
    with pytest.raises(TypeError):
        vowels_count(123)


def test_r1_lista_de_strings_nao_levanta_erro_e_conta_por_elemento():
    # Com lista, 'c in vowels' compara elementos inteiros com a string de vogais
    # (ramo de comparação); s[-1] é o último elemento, aqui 'y'.
    # O comportamento atual é: lista ["a", "b", "y"] -> 1 (de "a") + 1 (y final) = 2.
    assert vowels_count(["a", "b", "y"]) == 2
