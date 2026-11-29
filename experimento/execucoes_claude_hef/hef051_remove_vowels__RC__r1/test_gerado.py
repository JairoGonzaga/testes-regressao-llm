import pytest

from alvo import remove_vowels


# ---------------------------------------------------------------------------
# R1 — Comportamento descrito na docstring (exemplos canônicos)
# ---------------------------------------------------------------------------

def test_r1_string_vazia_retorna_string_vazia():
    assert remove_vowels('') == ''


def test_r1_remove_vogais_preservando_newline():
    assert remove_vowels("abcdef\nghijklm") == 'bcdf\nghjklm'


def test_r1_remove_vogais_minusculas_simples():
    assert remove_vowels('abcdef') == 'bcdf'


def test_r1_string_composta_apenas_de_vogais_retorna_vazia():
    assert remove_vowels('aaaaa') == ''


def test_r1_remove_vogais_maiusculas_e_minusculas_mantendo_consoantes_maiusculas():
    assert remove_vowels('aaBAA') == 'B'


def test_r1_sem_vogais_retorna_texto_original():
    assert remove_vowels('zbcd') == 'zbcd'


# ---------------------------------------------------------------------------
# R1 — Caminhos e valores-limite da comparação `s.lower() not in [...]`
# ---------------------------------------------------------------------------

@pytest.mark.parametrize("vogal", ['a', 'e', 'i', 'o', 'u'])
def test_r1_cada_vogal_minuscula_e_removida(vogal):
    assert remove_vowels(vogal) == ''


@pytest.mark.parametrize("vogal", ['A', 'E', 'I', 'O', 'U'])
def test_r1_cada_vogal_maiuscula_e_removida(vogal):
    assert remove_vowels(vogal) == ''


@pytest.mark.parametrize("vogal", ['a', 'e', 'i', 'o', 'u'])
def test_r1_vogal_removida_no_meio_do_texto(vogal):
    assert remove_vowels(f'b{vogal}c') == 'bc'


@pytest.mark.parametrize("consoante", ['b', 'c', 'd', 'z', 'y', 'w'])
def test_r1_consoantes_minusculas_sao_preservadas(consoante):
    assert remove_vowels(consoante) == consoante


@pytest.mark.parametrize("consoante", ['B', 'C', 'D', 'Z', 'Y', 'W'])
def test_r1_consoantes_maiusculas_sao_preservadas(consoante):
    assert remove_vowels(consoante) == consoante


@pytest.mark.parametrize("vizinho", ['`', 'b', 'f', 'v', 'A' - 'A' + '@', '[', '{', '/', ':'])
def test_r1_caracteres_vizinhos_de_vogais_nao_sao_removidos(vizinho):
    # Caracteres adjacentes em código (ex.: ASCII ao redor de 'a', 'e', 'i', 'o', 'u')
    # não são vogais e devem ser preservados.
    assert remove_vowels(vizinho) == vizinho


def test_r1_vogal_seguida_de_caractere_nao_vogal_preserva_o_nao_vogal():
    assert remove_vowels('ab') == 'b'
    assert remove_vowels('ba') == 'b'


def test_r1_preserva_ordem_dos_caracteres_restantes():
    assert remove_vowels('programacao') == 'prgrmcc'


def test_r1_preserva_digitos_e_simbolos():
    assert remove_vowels('a1e2i3o4u5!') == '12345!'


def test_r1_preserva_espacos_e_tabulacoes():
    assert remove_vowels('a e\ti\no u') == ' \t\n '


def test_r1_preserva_multiplas_quebras_de_linha():
    assert remove_vowels('a\n\ne\n') == '\n\n\n'


def test_r1_remove_vogais_acentuadas_nao_e_feito_pela_funcao():
    # A função considera apenas a, e, i, o, u (sem acento): letras acentuadas são preservadas.
    assert remove_vowels('áéíóú') == 'áéíóú'


def test_r1_vogal_com_til_ou_cedilha_preservada():
    assert remove_vowels('ãçõ') == 'ãçõ'


def test_r1_string_longa_com_mistura_de_casos():
    entrada = 'AaEeIiOoUuBbCcDd'
    assert remove_vowels(entrada) == 'BbCcDd'


def test_r1_sequencia_de_vogais_totalmente_removida():
    assert remove_vowels('aeiouAEIOU') == ''


def test_r1_unicode_nao_latino_preservado():
    assert remove_vowels('日本語') == '日本語'


def test_r1_entrada_com_apenas_espacos_preservada():
    assert remove_vowels('   ') == '   '


def test_r1_nao_modifica_string_de_entrada():
    # Strings são imutáveis; garante que a chamada devolve novo valor.
    original = 'hello'
    resultado = remove_vowels(original)
    assert original == 'hello'
    assert resultado == 'hll'


def test_r1_retorna_tipo_str():
    assert isinstance(remove_vowels('abc'), str)
