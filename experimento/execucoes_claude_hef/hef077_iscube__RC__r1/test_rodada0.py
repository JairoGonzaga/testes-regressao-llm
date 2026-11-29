import pytest
from alvo import iscube


# ---------------------------------------------------------------------------
# R1 - Exemplos da docstring
# ---------------------------------------------------------------------------

def test_r1_exemplo_1_retorna_true():
    assert iscube(1) is True


def test_r1_exemplo_2_retorna_false():
    assert iscube(2) is False


def test_r1_exemplo_negativo_retorna_true():
    assert iscube(-1) is True


def test_r1_exemplo_64_retorna_true():
    assert iscube(64) is True


def test_r1_exemplo_zero_retorna_true():
    assert iscube(0) is True


def test_r1_exemplo_180_retorna_false():
    assert iscube(180) is False


# ---------------------------------------------------------------------------
# R1 - Cubos perfeitos positivos e negativos (caminho de sucesso)
# ---------------------------------------------------------------------------

@pytest.mark.parametrize("n", [1, 2, 3, 4, 5, 10, 11, 100, 1000])
def test_r1_cubo_perfeito_positivo_retorna_true(n):
    assert iscube(n ** 3) is True


@pytest.mark.parametrize("n", [1, 2, 3, 4, 5, 10, 11, 100, 1000])
def test_r1_cubo_perfeito_negativo_retorna_true(n):
    assert iscube(-(n ** 3)) is True


# ---------------------------------------------------------------------------
# R1 - Valores que não são cubos perfeitos (caminho de falha)
# ---------------------------------------------------------------------------

@pytest.mark.parametrize("valor", [2, 3, 4, 5, 9, 10, 26, 28, 63, 65, 126, 180])
def test_r1_nao_cubo_positivo_retorna_false(valor):
    assert iscube(valor) is False


@pytest.mark.parametrize("valor", [-2, -3, -4, -9, -10, -26, -28, -63, -65, -180])
def test_r1_nao_cubo_negativo_retorna_false(valor):
    # O código aplica abs(), então o resultado para negativos é o mesmo de seu módulo
    assert iscube(valor) is False


# ---------------------------------------------------------------------------
# R1 - Valores-limite ao redor de cubos perfeitos (vizinhança de n**3)
# ---------------------------------------------------------------------------

@pytest.mark.parametrize("n", [2, 3, 4, 5, 10])
def test_r1_limite_um_abaixo_do_cubo_retorna_false(n):
    assert iscube(n ** 3 - 1) is False


@pytest.mark.parametrize("n", [2, 3, 4, 5, 10])
def test_r1_limite_um_acima_do_cubo_retorna_false(n):
    assert iscube(n ** 3 + 1) is False


@pytest.mark.parametrize("n", [2, 3, 4, 5, 10])
def test_r1_limite_um_abaixo_do_cubo_negativo_retorna_false(n):
    assert iscube(-(n ** 3) + 1) is False


@pytest.mark.parametrize("n", [2, 3, 4, 5, 10])
def test_r1_limite_um_acima_do_cubo_negativo_retorna_false(n):
    assert iscube(-(n ** 3) - 1) is False


# ---------------------------------------------------------------------------
# R1 - Limites de ordem de grandeza e casos de borda do arredondamento
# ---------------------------------------------------------------------------

def test_r1_zero_retorna_true():
    assert iscube(0) is True


def test_r1_um_retorna_true():
    assert iscube(1) is True


def test_r1_menos_um_retorna_true():
    assert iscube(-1) is True


def test_r1_dois_retorna_false():
    assert iscube(2) is False


def test_r1_menos_dois_retorna_false():
    assert iscube(-2) is False


def test_r1_cubo_grande_positivo_retorna_true():
    assert iscube(1000000 ** 3) is True


def test_r1_cubo_grande_negativo_retorna_true():
    assert iscube(-(1000000 ** 3)) is True


def test_r1_grande_nao_cubo_retorna_false():
    assert iscube(1000000 ** 3 + 1) is False


def test_r1_grande_nao_cubo_negativo_retorna_false():
    assert iscube(-(1000000 ** 3 + 1)) is False


# ---------------------------------------------------------------------------
# R1 - Simetria: abs() faz iscube(a) == iscube(-a)
# ---------------------------------------------------------------------------

@pytest.mark.parametrize("valor", [0, 1, 2, 8, 9, 27, 28, 64, 180, 1000])
def test_r1_simetria_entre_positivo_e_negativo(valor):
    assert iscube(valor) == iscube(-valor)


# ---------------------------------------------------------------------------
# R1 - Tipo de retorno (bool estrito, conforme os exemplos)
# ---------------------------------------------------------------------------

@pytest.mark.parametrize("valor", [0, 1, -1, 2, 64, 180])
def test_r1_retorno_e_booleano(valor):
    assert isinstance(iscube(valor), bool)
