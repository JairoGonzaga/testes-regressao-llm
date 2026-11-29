# MUTANTE m001 — linha 11 da referência: ' ' → 'XX XX'
"""Referência: canonical_solution de HumanEvalFix Python/15 (licença MIT)."""

def string_sequence(n: int) -> str:
    """ Return a string containing space-delimited numbers starting from 0 upto n inclusive.
    >>> string_sequence(0)
    '0'
    >>> string_sequence(5)
    '0 1 2 3 4 5'
    """
    return 'XX XX'.join([str(x) for x in range(n + 1)])
