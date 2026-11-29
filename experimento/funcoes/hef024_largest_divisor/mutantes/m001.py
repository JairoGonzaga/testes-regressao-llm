# MUTANTE m001 — linha 10 da referência: % → //
"""Referência: canonical_solution de HumanEvalFix Python/24 (licença MIT)."""

def largest_divisor(n: int) -> int:
    """ For a given number n, find the largest number that divides n evenly, smaller than n
    >>> largest_divisor(15)
    5
    """
    for i in reversed(range(n)):
        if n // i == 0:
            return i
