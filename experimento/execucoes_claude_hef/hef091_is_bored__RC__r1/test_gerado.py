import pytest
from alvo import is_bored


# ---------------------------------------------------------------------------
# R1 — Contagem de "boredoms": sentenças que começam com a palavra "I"
# ---------------------------------------------------------------------------

def test_r1_exemplo_docstring_sem_tedio():
    # Exemplo da docstring: nenhuma sentença começa com "I "
    assert is_bored("Hello world") == 0


def test_r1_exemplo_docstring_com_tedio():
    # Exemplo da docstring: uma sentença começa com "I "
    assert is_bored("The sky is blue. The sun is shining. I love this weather") == 1


def test_r1_string_vazia_retorna_zero():
    # Caminho: S vazio -> re.split devolve [''] -> nenhum match
    assert is_bored("") == 0


def test_r1_apenas_espacos_retorna_zero():
    assert is_bored("     ") == 0


def test_r1_apenas_delimitadores_retorna_zero():
    assert is_bored("...???!!!") == 0


# ---------------------------------------------------------------------------
# R1 — Caminho: a sentença começa com "I " (com espaço) -> conta
# ---------------------------------------------------------------------------

def test_r1_I_no_inicio_da_string_conta():
    assert is_bored("I am bored") == 1


def test_r1_I_seguido_de_espaco_conta():
    assert is_bored("I ") == 1


def test_r1_I_sozinho_sem_espaco_nao_conta():
    # sentence[0:2] == "I" (1 caractere) != "I "
    assert is_bored("I") == 0


def test_r1_I_seguido_de_tab_nao_conta():
    # Só "I " (espaço literal) é aceito, não qualquer espaço em branco
    assert is_bored("I\tlove this") == 0


def test_r1_I_seguido_de_newline_nao_conta():
    assert is_bored("I\nlove this") == 0


def test_r1_I_seguido_de_outro_caractere_nao_conta():
    assert is_bored("Ia bored") == 0


def test_r1_I_minusculo_nao_conta():
    # A comparação é sensível a maiúsculas: "i " != "I "
    assert is_bored("i am bored") == 0


def test_r1_palavra_comecando_com_I_mas_nao_I_palavra_nao_conta():
    # "Income " começa com "I" mas sentence[0:2] == "In"
    assert is_bored("Income is high") == 0


def test_r1_palavra_I_apos_delimitador_conta():
    assert is_bored("Hello. I am bored") == 1


# ---------------------------------------------------------------------------
# R1 — Delimitadores: '.', '?' e '!' separam sentenças
# ---------------------------------------------------------------------------

def test_r1_delimitador_ponto_separa_sentencas():
    assert is_bored("Hello.I am bored") == 1


def test_r1_delimitador_interrogacao_separa_sentencas():
    assert is_bored("Hello?I am bored") == 1


def test_r1_delimitador_exclamacao_separa_sentencas():
    assert is_bored("Hello!I am bored") == 1


def test_r1_virgula_nao_separa_sentencas():
    # ',' não é delimitador: "Hello, I am bored" é uma única sentença "Hello, I..."
    assert is_bored("Hello, I am bored") == 0


def test_r1_ponto_e_virgula_nao_separa_sentencas():
    assert is_bored("Hello; I am bored") == 0


def test_r1_delimitador_seguido_de_multiplos_espacos_conta():
    # re.split consome \s* após o delimitador
    assert is_bored("Hello.     I am bored") == 1


def test_r1_delimitador_seguido_de_newline_conta():
    assert is_bored("Hello.\nI am bored") == 1


def test_r1_delimitador_sem_espaco_depois_conta():
    assert is_bored("Hello.I am bored") == 1


def test_r1_multiplas_sentencas_com_I_conta_todas():
    assert is_bored("I am sad. I am tired! I am hungry? I am done") == 4


def test_r1_mistura_de_delimitadores_conta_todas():
    assert is_bored("I eat. I sleep! I code? I read") == 4


def test_r1_I_so_depois_de_mais_de_um_delimitador():
    assert is_bored("Wait...I am here") == 1


def test_r1_I_no_meio_da_sentenca_nao_conta():
    assert is_bored("Today I went home") == 0




def test_r1_delimitador_final_nao_gera_contagem_extra():
    assert is_bored("I am bored.") == 1


def test_r1_sentencas_iniciadas_por_I_separadas_por_virgula_nao_contam():
    assert is_bored("I am, I am, I am") == 1




def test_r1_I_seguido_de_espaco_apos_quebra_de_linha_conta():
    assert is_bored("Hello\nI am bored") == 0
    assert is_bored("Hello.\nI am bored") == 1
