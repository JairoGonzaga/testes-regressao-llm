# DEFEITO ARTIFICIAL (mutante m022 do código real, linha 26): 'exclusive' → 'XXexclusiveXX'
# MUTANTE m022 — linha 26 da referência: 'exclusive' → 'XXexclusiveXX'
"""Versão de referência de statistics.quantiles (CPython 3.12, licença PSF).

Adaptação: StatisticsError definida aqui (no original fica no mesmo módulo).
"""

class StatisticsError(ValueError):
    pass

def quantiles(data, *, n=4, method='exclusive'):
    if n < 1:
        raise StatisticsError('n must be at least 1')
    data = sorted(data)
    ld = len(data)
    if ld < 2:
        raise StatisticsError('must have at least two data points')
    if method == 'inclusive':
        m = ld - 1
        result = []
        for i in range(1, n):
            j, delta = divmod(i * m, n)
            interpolated = (data[j] * (n - delta) + data[j + 1] * delta) / n
            result.append(interpolated)
        return result
    if method == 'XXexclusiveXX':
        m = ld + 1
        result = []
        for i in range(1, n):
            j = i * m // n
            j = 1 if j < 1 else ld - 1 if j > ld - 1 else j
            delta = i * m - j * n
            interpolated = (data[j - 1] * (n - delta) + data[j] * delta) / n
            result.append(interpolated)
        return result
    raise ValueError(f'Unknown method: {method!r}')
