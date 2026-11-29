import pytest
from alvo import even_odd_palindrome


# ---------------------------------------------------------------------------
# R1 — Retorna tupla (pares, ímpares) com a contagem de palíndromos inteiros
#      no intervalo [1, n], inclusive.
# ---------------------------------------------------------------------------

# Exemplos oficiais da docstring
def test_r1_exemplo_1_entrada_3():
    assert even_odd_palindrome(3) == (1, 2)


def test_r1_exemplo_2_entrada_12():
    assert even_odd_palindrome(12) == (4, 6)


# Limite inferior do domínio (n = 1): só o 1 é palíndromo, ímpar
def test_r1_limite_inferior_n_igual_1():
    assert even_odd_palindrome(1) == (0, 1)


# n = 2: palíndromos 1 e 2 -> um ímpar e um par
def test_r1_n_igual_2():
    assert even_odd_palindrome(2) == (1, 1)


# Fronteira do ímpar: n = 9 inclui o 9 (último dígito ímpar de um palíndromo de 1 dígito)
def test_r1_n_igual_9_todos_digitos_sao_palindromos():
    assert even_odd_palindrome(9) == (4, 5)


# Fronteira de dezena: n = 10 não adiciona palíndromo novo (10 não é palíndromo)
def test_r1_n_igual_10_nao_adiciona_palindromo():
    assert even_odd_palindrome(10) == (4, 5)


# n = 11: entra o primeiro palíndromo de 2 dígitos (11, ímpar)
def test_r1_n_igual_11_primeiro_palindromo_dois_digitos():
    assert even_odd_palindrome(11) == (4, 6)


# n = 20: 22 ainda não entra; 11 é o único de 2 dígitos
def test_r1_n_igual_20_sem_palindromo_de_dois_digitos_par():
    assert even_odd_palindrome(20) == (4, 6)


# n = 22: entra o 22 (par) -> primeiro palíndromo par de 2 dígitos
def test_r1_n_igual_22_inclui_palindromo_par_de_dois_digitos():
    assert even_odd_palindrome(22) == (5, 6)


# n = 99: todos os palíndromos de 1 e 2 dígitos
def test_r1_n_igual_99_todos_palindromos_ate_dois_digitos():
    assert even_odd_palindrome(99) == (9, 9)


# n = 100: 100 não é palíndromo, contagem não muda
def test_r1_n_igual_100_nao_muda_com_centena_nao_palindromo():
    assert even_odd_palindrome(100) == (9, 9)


# n = 101: entra o primeiro palíndromo de 3 dígitos (101, ímpar)
def test_r1_n_igual_101_primeiro_palindromo_tres_digitos():
    assert even_odd_palindrome(101) == (9, 10)


# n = 111: 111 é ímpar palíndromo -> ímpares incrementam
def test_r1_n_igual_111_palindromo_tres_digitos_impar():
    assert even_odd_palindrome(111) == (9, 11)


# n = 121: 121 é ímpar palíndromo
def test_r1_n_igual_121_palindromo_tres_digitos_impar_extra():
    assert even_odd_palindrome(121) == (9, 12)


# Limite superior do domínio (n = 1000)
def test_r1_limite_superior_n_igual_1000():
    assert even_odd_palindrome(1000) == (9, 90)


# Inclusividade do intervalo: n é incluído quando é palíndromo
def test_r1_inclusivo_n_palindromo_entra_na_contagem():
    assert even_odd_palindrome(2) == (1, 1)
    assert even_odd_palindrome(3) == (1, 2)


# Inclusividade do intervalo: n não-palíndromo não entra
def test_r1_inclusivo_n_nao_palindromo_nao_entra():
    assert even_odd_palindrome(10) == even_odd_palindrome(9)


# Valor de n que não é palíndromo nem par/ímpar relevante em um intervalo pequeno
def test_r1_n_igual_4_par_palindromo_incluido():
    assert even_odd_palindrome(4) == (2, 2)


# ---------------------------------------------------------------------------
# R1 (caminhos do código) — ramos do if / elif / else
#   - i % 2 == 1 and is_palindrome(i)  -> incrementa ímpares
#   - i % 2 == 0 and is_palindrome(i)  -> incrementa pares
#   - caso contrário                   -> nada acontece
# ---------------------------------------------------------------------------

# Ramo ímpar palíndromo (1 dígito)
def test_r1_ramo_impar_palindromo_incrementa_impares():
    assert even_odd_palindrome(1) == (0, 1)


# Ramo par palíndromo (1 dígito)
def test_r1_ramo_par_palindromo_incrementa_pares():
    assert even_odd_palindrome(2) == (1, 1)


# Ramo ímpar não-palíndromo (ex.: 13 não é palíndromo, ímpar)
def test_r1_ramo_impar_nao_palindromo_nao_incrementa():
    assert even_odd_palindrome(13) == even_odd_palindrome(12)


# Ramo par não-palíndromo (ex.: 10 é par, não palíndromo)
def test_r1_ramo_par_nao_palindromo_nao_incrementa():
    assert even_odd_palindrome(10) == even_odd_palindrome(9)


# Ramo par palíndromo de 2 dígitos (44 é par palíndromo)
def test_r1_ramo_par_palindromo_dois_digitos():
    assert even_odd_palindrome(44) == (5, 9)


# Ramo ímpar palíndromo de 3 dígitos (202 é par, 303 é ímpar)
def test_r1_ramo_par_palindromo_tres_digitos_202():
    assert even_odd_palindrome(202) == (10, 9)


def test_r1_ramo_impar_palindromo_tres_digitos_303():
    assert even_odd_palindrome(303) == (10, 10)


# ---------------------------------------------------------------------------
# R1 (laço for) — caminhos de iteração
#   - intervalo 1..n inclusive -> laço executa n vezes
#   - n = 1 é o menor caso do laço (uma única iteração)
# ---------------------------------------------------------------------------

def test_r1_laco_uma_iteracao_n_igual_1():
    assert even_odd_palindrome(1) == (0, 1)


def test_r1_laco_duas_iteracoes_n_igual_2():
    assert even_odd_palindrome(2) == (1, 1)


# ---------------------------------------------------------------------------
# R1 (função auxiliar is_palindrome) — caminhos de str(n) == str(n)[::-1]
#   - verdadeiro: palíndromo de 1 dígito, 2 dígitos, 3 dígitos
#   - falso: número com dígitos diferentes nas pontas
# ---------------------------------------------------------------------------

def test_r1_is_palindrome_verdadeiro_um_digito():
    assert even_odd_palindrome(5) == (2, 3)


def test_r1_is_palindrome_verdadeiro_dois_digitos_mesmo_digito():
    assert even_odd_palindrome(55) == (4, 8)


def test_r1_is_palindrome_falso_dois_digitos_distintos():
    assert even_odd_palindrome(12) == (4, 6)


def test_r1_is_palindrome_falso_tres_digitos_distintos():
    assert even_odd_palindrome(123) == (9, 10)


def test_r1_is_palindrome_verdadeiro_tres_digitos_pontas_iguais():
    assert even_odd_palindrome(131) == (9, 11)


# ---------------------------------------------------------------------------
# R2 — Entradas inválidas (conforme Note 1: 1 <= n <= 10^3)
#      O código atual não valida entrada; comportamento observado:
#      n = 0 -> range vazio -> (0, 0)
#      n < 0 -> range vazio -> (0, 0)
# ---------------------------------------------------------------------------

def test_r2_entrada_zero_retorna_zero_zero():
    assert even_odd_palindrome(0) == (0, 0)


def test_r2_entrada_negativa_retorna_zero_zero():
    assert even_odd_palindrome(-1) == (0, 0)


def test_r2_entrada_negativa_grande_retorna_zero_zero():
    assert even_odd_palindrome(-1000) == (0, 0)


# ---------------------------------------------------------------------------
# R2 — Tipo do retorno: tupla de dois inteiros (pares, ímpares)
#      Note 2: "returned tuple has the number of even and odd integer palindromes respectively."
# ---------------------------------------------------------------------------

def test_r2_retorno_e_tupla_de_dois_elementos():
    resultado = even_odd_palindrome(12)
    assert isinstance(resultado, tuple)
    assert len(resultado) == 2


def test_r2_retorno_elementos_sao_inteiros():
    pares, impares = even_odd_palindrome(12)
    assert isinstance(pares, int)
    assert isinstance(impares, int)


def test_r2_ordem_e_pares_primeiro_impares_depois():
    pares, impares = even_odd_palindrome(3)
    assert pares == 1
    assert impares == 2


# ---------------------------------------------------------------------------
# R2 — Valor de referência do limite superior (10^3) com soma consistente
#      Soma de pares + ímpares deve ser igual ao número de palíndromos em [1, n]
# ---------------------------------------------------------------------------

def test_r2_soma_pares_impares_igual_total_palindromos_ate_1000():
    pares, impares = even_odd_palindrome(1000)
    assert pares + impares == 99


def test_r2_soma_pares_impares_igual_total_palindromos_ate_12():
    pares, impares = even_odd_palindrome(12)
    assert pares + impares == 10


# ---------------------------------------------------------------------------
# R2 — Valores de fronteira em torno de potências de dez
# ---------------------------------------------------------------------------

def test_r2_fronteira_n_igual_9_antes_da_dezena():
    assert even_odd_palindrome(9) == (4, 5)


def test_r2_fronteira_n_igual_10_depois_da_dezena():
    assert even_odd_palindrome(10) == (4, 5)


def test_r2_fronteira_n_igual_99_antes_da_centena():
    assert even_odd_palindrome(99) == (9, 9)


def test_r2_fronteira_n_igual_100_depois_da_centena():
    assert even_odd_palindrome(100) == (9, 9)


def test_r2_fronteira_n_igual_999_antes_do_milhar():
    assert even_odd_palindrome(999) == (9, 90)


def test_r2_fronteira_n_igual_1000_limite_superior():
    assert even_odd_palindrome(1000) == (9, 90)


# ---------------------------------------------------------------------------
# Verificação parametrizada de consistência para pequenos valores
# ---------------------------------------------------------------------------

@pytest.mark.parametrize(
    "n, esperado",
    [
        (1, (0, 1)),
        (2, (1, 1)),
        (3, (1, 2)),
        (4, (2, 2)),
        (5, (2, 3)),
        (9, (4, 5)),
        (11, (4, 6)),
        (12, (4, 6)),
        (22, (5, 6)),
        (101, (9, 10)),
        (1000, (9, 90)),
    ],
)
def test_r1_parametrizado_valores_conhecidos(n, esperado):
    assert even_odd_palindrome(n) == esperado
