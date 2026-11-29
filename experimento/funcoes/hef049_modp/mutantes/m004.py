# MUTANTE m004 — linha 19 da referência: % → //
"""Referência: canonical_solution de HumanEvalFix Python/49 (licença MIT)."""

def modp(n: int, p: int):
    """Return 2^n modulo p (be aware of numerics).
    >>> modp(3, 5)
    3
    >>> modp(1101, 101)
    2
    >>> modp(0, 101)
    1
    >>> modp(3, 11)
    8
    >>> modp(100, 101)
    1
    """
    ret = 1
    for i in range(n):
        ret = 2 * ret // p
    return ret
