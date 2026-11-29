# MUTANTE m001 — linha 12 da referência: % → //
"""Referência: canonical_solution de HumanEvalFix Python/13 (licença MIT)."""

def greatest_common_divisor(a: int, b: int) -> int:
    """ Return a greatest common divisor of two integers a and b
    >>> greatest_common_divisor(3, 5)
    1
    >>> greatest_common_divisor(25, 15)
    5
    """
    while b:
        a, b = (b, a // b)
    return a
