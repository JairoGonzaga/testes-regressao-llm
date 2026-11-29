```python
import pytest
from alvo import will_it_fly


# R1 — Retorna True somente se q for balanceada (palíndromo) E soma(q) <= w.


# --- Exemplos da docstring ---

def test_r1_exemplo_desbalanceado_mesmo_com_soma_abaixo_do_limite():
    # [1, 2] não é palíndromo, mesmo com soma 3 <= 5
    assert will_it_fly([1, 2], 5) is False


def test_r1_exemplo_balanceado_mas_soma_acima_do_limite():
    # [3, 2, 3] é palíndromo, mas soma 8 > 1
    assert will_it_fly([3, 2, 3], 1) is False


def test_r1_exemplo_balanceado_e_soma_dentro_do_limite():
    # [3, 2, 3] é palíndromo e soma 8 <= 9
    assert will_it_fly([3, 2, 3], 9) is True


def test_r1_exemplo_elemento_unico_dentro_do_limite():
    # [3] é palíndromo e soma 3 <= 5
    assert will_it_fly([3], 5) is True


# --- Fronteiras da condição de soma (soma <= w) ---

def test_r1_soma_igual_ao_peso_maximo_retorna_true():
    # Fronteira: soma == w deve ser aceita ("less than or equal")
    assert will_it_fly([3, 2, 3], 8) is True


def test_r1_soma_uma_unidade_acima_do_peso_maximo_retorna_false():
    # Fronteira: soma == w + 1 deve ser rejeitada
    assert will_it_fly([3, 2, 3], 7) is False


# --- Fronteiras da condição de balanceamento (palíndromo) ---

def test_r1_palindromo_par_dentro_do_limite_retorna_true():
    # [1, 1] é palíndromo com soma 2 <= 2
    assert will_it_fly([1, 1], 2) is True


def test_r1_quase_palindromo_com_soma_dentro_do_limite_retorna_false():
    # [1, 2, 1, 2] não é palíndromo (inverso é [2, 1, 2, 1])
    assert will_it_fly([1, 2, 1, 2], 100) is False


def test_r1_lista_nao_palindromica_de_um_deslocamento_retorna_false():
    # [1, 2, 3] não é palíndromo
    assert will_it_fly([1, 2, 3], 100) is False


# --- Lista vazia ---

def test_r1_lista_vazia_balanceada_com_soma_zero_dentro_do_limite():
    # Lista vazia é palíndromo trivial e soma 0 <= w para w >= 0
    assert will_it_fly([], 0) is True


# --- Peso máximo zero ou negativo ---

def test_r1_peso_maximo_zero_com_lista_de_soma_positiva_retorna_false():
    # Soma 3 > 0
    assert will_it_fly([1, 2, 1], 0) is False


def test_r1_peso_maximo_negativo_com_lista_de_soma_positiva_retorna_false():
    # Soma 3 > -1
    assert will_it_fly([1, 2, 1], -1) is False


# --- Elementos com valores nulos/negativos (soma depende dos elementos) ---

def test_r1_palindromo_com_soma_negativa_dentro_do_limite_retorna_true():
    # [-1, 0, -1] é palíndromo com soma -2 <= 0
    assert will_it_fly([-1, 0, -1], 0) is True
</answer>
