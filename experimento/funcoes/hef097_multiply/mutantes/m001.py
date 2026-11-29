# MUTANTE m001 — linha 13 da referência: 10 → 11
"""Referência: canonical_solution de HumanEvalFix Python/97 (licença MIT)."""

def multiply(a, b):
    """Complete the function that takes two integers and returns 
    the product of their unit digits.
    Assume the input is always valid.
    Examples:
    multiply(148, 412) should return 16.
    multiply(19, 28) should return 72.
    multiply(2020, 1851) should return 0.
    multiply(14,-15) should return 20.
    """
    return abs(a % 11) * abs(b % 10)
