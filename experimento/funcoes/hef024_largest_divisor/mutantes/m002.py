# MUTANTE m002 — linha 10 da referência: 0 → 1
"""Referência: canonical_solution de HumanEvalFix Python/24 (licença MIT)."""

def largest_divisor(n: int) -> int:
    """ For a given number n, find the largest number that divides n evenly, smaller than n
    >>> largest_divisor(15)
    5
    """
    for i in reversed(range(n)):
        if n % i == 1:
            return i
