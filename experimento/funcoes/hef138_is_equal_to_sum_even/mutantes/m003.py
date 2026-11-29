# MUTANTE m003 — linha 10 da referência: 0 → 1
"""Referência: canonical_solution de HumanEvalFix Python/138 (licença MIT)."""

def is_equal_to_sum_even(n):
    """Evaluate whether the given number n can be written as the sum of exactly 4 positive even numbers
    Example
    is_equal_to_sum_even(4) == False
    is_equal_to_sum_even(6) == False
    is_equal_to_sum_even(8) == True
    """
    return n % 2 == 1 and n >= 8
