# MUTANTE m002 — linha 13 da referência: True → False
"""Referência: canonical_solution de HumanEvalFix Python/57 (licença MIT)."""

def monotonic(l: list):
    """Return True is list elements are monotonically increasing or decreasing.
    >>> monotonic([1, 2, 4, 20])
    True
    >>> monotonic([1, 20, 4, 10])
    False
    >>> monotonic([4, 1, 0, -10])
    True
    """
    if l == sorted(l) or l == sorted(l, reverse=False):
        return True
    return False
