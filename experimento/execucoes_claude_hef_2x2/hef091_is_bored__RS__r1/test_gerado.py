import pytest
from alvo import is_bored


# R1 — Contar sentenças que começam com a palavra "I" (seguida de espaço).
# Sentenças são delimitadas por '.', '?' ou '!'.


def test_r1_exemplo_sem_tedio_retorna_zero():
    # Exemplo da docstring: nenhuma sentença começa com "I "
    assert is_bored("Hello world") == 0


def test_r1_exemplo_com_um_tedio_retorna_um():
    # Exemplo da docstring: a última sentença começa com "I "
    assert is_bored("The sky is blue. The sun is shining. I love this weather") == 1


def test_r1_string_vazia_retorna_zero():
    # re.split("") gera [""], e ""[0:2] != "I "
    assert is_bored("") == 0


def test_r1_apenas_I_sem_espaco_nao_conta():
    # "I" sozinho: sentence[0:2] == "I" != "I "
    assert is_bored("I") == 0


def test_r1_I_seguido_de_espaco_conta():
    # Menor entrada válida que deve contar: "I "
    assert is_bored("I ") == 1


def test_r1_I_seguido_de_espaco_sem_delimitador_final_conta():
    assert is_bored("I am bored") == 1


def test_r1_I_seguido_de_ponto_nao_conta():
    # "I." -> sentence[0:2] == "I." != "I "
    assert is_bored("I.") == 0


def test_r1_I_seguido_de_virgula_nao_conta():
    assert is_bored("I, me") == 0


def test_r1_I_seguido_de_tab_nao_conta():
    # Apenas o caractere espaço ' ' conta; tab não
    assert is_bored("I\tlove") == 0


def test_r1_palavra_comecando_com_I_mas_nao_I_isolado_nao_conta():
    # "Is" -> sentence[0:2] == "Is" != "I "
    assert is_bored("Is it raining?") == 0


def test_r1_minuscula_i_nao_conta():
    # Comparação é case-sensitive
    assert is_bored("i love this") == 0


def test_r1_ponto_separa_sentencas():
    assert is_bored("Hi. I am here") == 1


def test_r1_interrogacao_separa_sentencas():
    assert is_bored("Are you there? I am here") == 1


def test_r1_exclamacao_separa_sentencas():
    assert is_bored("Wow! I am here") == 1


def test_r1_delimitadores_consecutivos_geram_sentenca_vazia_e_nao_contam():
    assert is_bored("...") == 0


def test_r1_delimitador_seguido_de_I_sem_espaco_nao_conta():
    # "I" logo após delimitador sem espaço: a sentença é "I..."? aqui "Hi.I" -> "I" sem espaço
    assert is_bored("Hi.I am here") == 1


def test_r1_multiplos_espacos_apos_delimitador_consumidos_pelo_split():
    # \s* consome espaços após o delimitador, então "I " ainda é detectado
    assert is_bored("Hi.    I am here") == 1


def test_r1_multiplas_sentencas_com_I_contam_todas():
    assert is_bored("I am bored. I am sad! I want to sleep? I") == 3


def test_r1_varias_sentencas_sem_I_inicial_retorna_zero():
    assert is_bored("The sky is blue. The sun is shining. The grass is green.") == 0


def test_r1_I_no_meio_da_sentenca_nao_conta():
    assert is_bored("Yesterday I went out") == 0


def test_r1_I_no_inicio_apos_espacos_iniciais_nao_conta():
    # " I am" -> sentence[0:2] == " I" != "I "
    assert is_bored(" I am here") == 0


def test_r1_I_com_espacos_iniciais_apos_delimitador_conta():
    # \s* após o delimitador remove espaços, então "I " é detectado
    assert is_bored("Hello.   I am bored") == 1


def test_r1_string_com_apenas_espacos_retorna_zero():
    assert is_bored("     ") == 0


def test_r1_delimitador_final_sem_sentenca_seguinte():
    # "I am bored." -> split gera ["I am bored", ""]; apenas a primeira conta
    assert is_bored("I am bored.") == 1


def test_r1_quebra_de_linha_nao_e_delimitador_nem_espaco_para_I():
    # "\n" não é delimitador, então "Hi\nI am" começa com "Hi"
    assert is_bored("Hi\nI am here") == 0


def test_r1_I_apos_quebra_de_linha_e_delimitador_conta_se_precedido_por_ponto():
    assert is_bored("Hi.\nI am here") == 0


def test_r1_entrada_nao_string_levanta_erro():
    # Entrada inválida: o código chama re.split, que exige str/bytes
    with pytest.raises(TypeError):
        is_bored(None)


def test_r1_entrada_inteira_levanta_erro():
    with pytest.raises(TypeError):
        is_bored(123)
