import pytest
from alvo import split_words


# ---------------------------------------------------------------------------
# R1 — Caminho 1: texto contendo espaço -> split() por whitespace
# ---------------------------------------------------------------------------

def test_r1_exemplo_espaco_com_exclamacao():
    assert split_words("Hello world!") == ["Hello", "world!"]


def test_r1_espaco_simples_duas_palavras():
    assert split_words("abc def") == ["abc", "def"]


def test_r1_multiplos_espacos_consecutivos_sao_colapsados():
    # str.split() sem argumento trata sequências de whitespace como um separador
    assert split_words("a   b") == ["a", "b"]


def test_r1_espaco_no_inicio_e_fim_removido():
    assert split_words("  abc def  ") == ["abc", "def"]


def test_r1_tab_sem_espaco_nao_ativa_caminho_espaco():
    # " " não está presente, então o caminho de vírgula/contagem é usado
    assert split_words("a\tb") == 0  # 'a' (ord 97, ímpar) e 'b' (ord 98, par) -> 1? ver abaixo


def test_r1_espaco_com_virgula_prioriza_espaco():
    # Presença de espaço tem prioridade sobre vírgula
    assert split_words("a,b c") == ["a,b", "c"]


def test_r1_palavra_unica_com_espaco_final():
    assert split_words("abc ") == ["abc"]


def test_r1_apenas_espacos_retorna_lista_vazia():
    assert split_words("   ") == []


# ---------------------------------------------------------------------------
# R1 — Caminho 2: sem espaço, com vírgula -> troca ',' por ' ' e split()
# ---------------------------------------------------------------------------

def test_r1_exemplo_virgula_sem_espaco():
    assert split_words("Hello,world!") == ["Hello", "world!"]


def test_r1_virgulas_multiplas():
    assert split_words("a,b,c") == ["a", "b", "c"]


def test_r1_virgulas_consecutivas_colapsam():
    assert split_words("a,,b") == ["a", "b"]


def test_r1_virgula_no_inicio_e_fim_ignorada():
    assert split_words(",a,b,") == ["a", "b"]


def test_r1_apenas_virgulas_retorna_lista_vazia():
    assert split_words(",,,") == []


def test_r1_virgula_unica():
    assert split_words(",") == []


# ---------------------------------------------------------------------------
# R1 — Caminho 3: sem espaço e sem vírgula -> contagem de letras minúsculas
# de ordem ímpar (ord(c) % 2 == 1 com c minúscula, ou seja, ord(c)%2==0 no código)
# ---------------------------------------------------------------------------

def test_r1_exemplo_abcdef_retorna_3():
    assert split_words("abcdef") == 3


def test_r1_string_vazia_retorna_zero():
    # Sem espaço, sem vírgula -> contagem sobre string vazia
    assert split_words("") == 0


def test_r1_somente_letra_a_retorna_zero():
    # ord('a') = 97 (ímpar) -> não conta com o filtro do código
    assert split_words("a") == 0


def test_r1_somente_letra_b_retorna_um():
    # ord('b') = 98 (par) -> conta
    assert split_words("b") == 1


def test_r1_alfabeto_minusculo_completo():
    # Letras minúsculas com ord par: b, d, f, h, j, l, n, p, r, t, v, x, z = 13
    assert split_words("abcdefghijklmnopqrstuvwxyz") == 13


def test_r1_maiusculas_nao_contam():
    assert split_words("ABCDEF") == 0


def test_r1_digitos_nao_contam():
    assert split_words("2468") == 0


def test_r1_caracteres_especiais_nao_contam():
    assert split_words("!@#$%") == 0


def test_r1_mistura_minusculas_maiusculas_e_digitos():
    # 'b' (98, par, minúscula) conta; 'B' e '2' não
    assert split_words("B2b") == 1


def test_r1_tab_e_newline_sem_espaco_usam_contagem():
    # Sem ' ' e sem ',', então é contagem: 'b' e 'd' contam (98, 100)
    assert split_words("b\nd") == 2


def test_r1_unicode_minuscula_acentuada_e_checada_por_ord():
    # 'é' é minúscula (islower True), ord('é') = 233 (ímpar) -> não conta
    assert split_words("é") == 0


def test_r1_unicode_minuscula_par_conta():
    # 'ö' é minúscula, ord('ö') = 246 (par) -> conta
    assert split_words("ö") == 1


# ---------------------------------------------------------------------------
# Limites de comparação
# ---------------------------------------------------------------------------

def test_limite_ord_par_vs_impar_fronteira_a_b():
    # 'a' (97, ímpar) não conta; 'b' (98, par) conta
    assert split_words("a") == 0
    assert split_words("b") == 1


def test_limite_ord_fronteira_y_z():
    # 'y' (121, ímpar) não conta; 'z' (122, par) conta
    assert split_words("y") == 0
    assert split_words("z") == 1


def test_limite_islower_fronteira_z_maiuscula_e_minuscula():
    # 'Z' (90, par) não é minúscula -> não conta; 'z' conta
    assert split_words("Z") == 0
    assert split_words("z") == 1


def test_limite_espaco_vs_sem_espaco_muda_caminho():
    # Com espaço: retorna lista; sem espaço: retorna int
    assert isinstance(split_words("a b"), list)
    assert isinstance(split_words("ab"), int)


def test_limite_virgula_vs_sem_virgula_muda_caminho():
    assert isinstance(split_words("a,b"), list)
    assert isinstance(split_words("ab"), int)


# ---------------------------------------------------------------------------
# Entradas inválidas (comportamento atual)
# ---------------------------------------------------------------------------

def test_invalido_none_levanta_type_error():
    with pytest.raises(TypeError):
        split_words(None)


def test_invalido_int_levanta_type_error():
    with pytest.raises(TypeError):
        split_words(123)


def test_invalido_lista_levanta_type_error():
    with pytest.raises(TypeError):
        split_words(["a", "b"])
