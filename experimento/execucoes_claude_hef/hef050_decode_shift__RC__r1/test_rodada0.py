import pytest

from alvo import decode_shift, encode_shift


# R1 - decode_shift recebe string codificada por encode_shift e retorna a string decodificada.


def test_r1_decodifica_palavra_simples():
    # "fgh" foi gerado por encode_shift("abc")
    assert decode_shift("fgh") == "abc"


def test_r1_decodifica_alfabeto_completo_minusculo():
    codificado = encode_shift("abcdefghijklmnopqrstuvwxyz")
    assert decode_shift(codificado) == "abcdefghijklmnopqrstuvwxyz"


def test_r1_roundtrip_encode_depois_decode_restaura_original():
    original = "hello"
    assert decode_shift(encode_shift(original)) == original


def test_r1_valor_esperado_fixo_para_hello_codificado():
    # encode_shift("hello") == "mjqqt"; decode deve voltar a "hello"
    assert decode_shift("mjqqt") == "hello"


# R1 - limites do laco de caracteres e do modulo 26


def test_r1_limite_inferior_letra_a_com_wrap_para_v():
    # 'a' - 5 -> wrap-around para 'v'
    assert decode_shift("a") == "v"


def test_r1_limite_superior_letra_z_sem_wrap():
    # 'z' - 5 -> 'u'
    assert decode_shift("z") == "u"


def test_r1_letra_e_com_wrap_para_z():
    # 'e' - 5 -> 'z' (cruza o inicio do alfabeto)
    assert decode_shift("e") == "z"


def test_r1_letra_f_sem_wrap_para_a():
    # 'f' - 5 -> 'a' (limite exato sem cruzar o zero)
    assert decode_shift("f") == "a"


def test_r1_letra_y_com_wrap_intermediario():
    assert decode_shift("y") == "t"


# R1 - entrada vazia


def test_r1_string_vazia_retorna_string_vazia():
    assert decode_shift("") == ""


# R1 - caracteres unicos / multiplos em sequencia


def test_r1_caractere_unico_repetido():
    assert decode_shift("kkkk") == "ffff"


def test_r1_mistura_de_wrap_e_nao_wrap_na_mesma_string():
    # 'f'->'a' (sem wrap), 'a'->'v' (wrap)
    assert decode_shift("fa") == "av"


# R1 - entradas fora do intervalo a-z (comportamento atual, fixado por regressao)


def test_r1_maiusculas_nao_sao_tratadas_como_letras_do_alfabeto():
    # ord('A') - 5 - ord('a') e negativo; modulo 26 em Python fica positivo
    # 'A' (65) -> chr(((65-5-97) % 26) + 97) = chr(((-37) % 26) + 97)
    assert decode_shift("A") == chr(((65 - 5 - 97) % 26) + 97)
    assert decode_shift("A") == "p"












# R1 - tipo de entrada invalido (comportamento atual: erro do Python)


def test_r1_entrada_none_levanta_type_error():
    with pytest.raises(TypeError):
        decode_shift(None)


def test_r1_entrada_inteiro_levanta_type_error():
    with pytest.raises(TypeError):
        decode_shift(123)


