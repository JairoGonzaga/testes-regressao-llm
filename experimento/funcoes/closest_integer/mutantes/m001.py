# MUTANTE m001 — linha 7 da referência: '.' → 'XX.XX'
"""Referência: canonical_solution de HumanEvalFix Python/99 (licença MIT)."""

def closest_integer(value):
    from math import floor, ceil
    if value.count('XX.XX') == 1:
        while value[-1] == '0':
            value = value[:-1]
    num = float(value)
    if value[-2:] == '.5':
        if num > 0:
            res = ceil(num)
        else:
            res = floor(num)
    elif len(value) > 0:
        res = int(round(num))
    else:
        res = 0
    return res
