# MUTANTE m001 — linha 8 da referência: 1 → 2
"""Referência: canonical_solution de HumanEvalFix Python/83 (licença MIT)."""

def starts_one_ends(n):
    """
    Given a positive integer n, return the count of the numbers of n-digit
    positive integers that start or end with 1.
    """
    if n == 2:
        return 1
    return 18 * 10 ** (n - 2)
