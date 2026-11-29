import pytest
from alvo import even_odd_palindrome


# ---------------------------------------------------------------------------
# R1 - Exemplos da especificação
# ---------------------------------------------------------------------------

def test_r1_exemplo_1_n_3():
    # Palíndromos 1, 2, 3 -> pares: 1 (2), ímpares: 2 (1 e 3)
    assert even_odd_palindrome(3) == (1, 2)


def test_r1_exemplo_2_n_12():
    # Palíndromos 1..9 e 11 -> pares: 2,4,6,8 (4); ímpares: 1,3,5,7,9,11 (6)
    assert even_odd_palindrome(12) == (4, 6)


# ---------------------------------------------------------------------------
# R1 - Valores-limite do domínio (1 <= n <= 10^3)
# ---------------------------------------------------------------------------

def test_r1_limite_inferior_n_1():
    # Apenas 1 (ímpar e palíndromo)
    assert even_odd_palindrome(1) == (0, 1)


def test_r1_n_2_inclui_primeiro_par():
    # 1 (ímpar), 2 (par)
    assert even_odd_palindrome(2) == (1, 1)


def test_r1_n_9_ultimo_digito_unico():
    # 1..9: pares 2,4,6,8 ; ímpares 1,3,5,7,9
    assert even_odd_palindrome(9) == (4, 5)


def test_r1_n_10_nao_palindromo_no_limite():
    # 10 não é palíndromo: contagem igual a n=9
    assert even_odd_palindrome(10) == (4, 5)


def test_r1_n_11_primeiro_palindromo_dois_digitos_impar():
    # 11 é palíndromo e ímpar
    assert even_odd_palindrome(11) == (4, 6)


def test_r1_n_10_vs_11_diferenca_no_limite():
    # Ao cruzar 10 -> 11, apenas o contador de ímpares deve incrementar
    assert even_odd_palindrome(10) == (4, 5)
    assert even_odd_palindrome(11) == (4, 6)


def test_r1_n_22_primeiro_par_de_dois_digitos():
    # 22 é palíndromo e par
    assert even_odd_palindrome(22) == (5, 6)


def test_r1_n_21_antes_do_22():
    # 21 não é palíndromo; contagem mantém-se até 22 ser incluído
    assert even_odd_palindrome(21) == (4, 6)














# ---------------------------------------------------------------------------
# R1 - Ramos do código: i%2 == 1 and palindrome (ímpar) / i%2 == 0 and palindrome (par)
# ---------------------------------------------------------------------------

def test_r1_ramo_impar_palindromo_incrementa_impares():
    # Apenas ímpares palíndromos em [1,1]
    assert even_odd_palindrome(1) == (0, 1)


def test_r1_ramo_par_palindromo_incrementa_pares():
    # Apenas par palíndromo em [1,2]
    assert even_odd_palindrome(2) == (1, 1)




def test_r1_ramo_par_nao_palindromo_nao_conta():
    # 10 e 12 são pares não-palíndromos
    assert even_odd_palindrome(12) == (4, 6)


def test_r1_ramo_par_nao_palindromo_isolado_em_10():
    # Em n=10, o par 10 não é palíndromo e não é contado
    assert even_odd_palindrome(10) == (4, 5)




def test_r1_ramo_elif_par_palindromo_em_dois_digitos():
    # Garante que o elif (par palíndromo) é alcançado após o if (ímpar) falhar
    assert even_odd_palindrome(44) == (6, 7)






# ---------------------------------------------------------------------------
# R1 - Laço e retorno
# ---------------------------------------------------------------------------

def test_r1_retorno_e_tupla():
    resultado = even_odd_palindrome(5)
    assert isinstance(resultado, tuple)
    assert len(resultado) == 2


def test_r1_retorno_ordem_pares_depois_impares():
    pares, impares = even_odd_palindrome(12)
    assert pares == 4
    assert impares == 6


def test_r1_laco_inclui_extremo_n_inclusivo():
    # range(1, n+1): n deve ser incluído. n=11 inclui 11 (ímpar palíndromo)
    assert even_odd_palindrome(11)[1] == even_odd_palindrome(10)[1] + 1


def test_r1_laco_nao_inclui_zero():
    # Entrada mínima válida é 1; 0 não deve contar como palíndromo par
    assert even_odd_palindrome(1) == (0, 1)


def test_r1_contagem_crescente_monotonica():
    # Contagens nunca diminuem ao aumentar n
    anterior = (0, 0)
    for n in range(1, 60):
        atual = even_odd_palindrome(n)
        assert atual[0] >= anterior[0]
        assert atual[1] >= anterior[1]
        anterior = atual


# ---------------------------------------------------------------------------
# R1 - Entradas inválidas (comportamento atual: não há validação explícita)
# ---------------------------------------------------------------------------

def test_r1_entrada_zero_retorna_contagem_vazia():
    # range(1, 1) é vazio -> (0, 0)
    assert even_odd_palindrome(0) == (0, 0)


def test_r1_entrada_negativa_retorna_contagem_vazia():
    # range(1, -4) é vazio -> (0, 0)
    assert even_odd_palindrome(-5) == (0, 0)


def test_r1_entrada_nao_inteira_levanta_typeerror():
    # range() exige inteiros; float deve levantar TypeError
    with pytest.raises(TypeError):
        even_odd_palindrome(3.5)


def test_r1_entrada_string_levanta_typeerror():
    with pytest.raises(TypeError):
        even_odd_palindrome("10")


def test_r1_entrada_none_levanta_typeerror():
    with pytest.raises(TypeError):
        even_odd_palindrome(None)
