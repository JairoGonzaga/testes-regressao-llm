# MUTANTE m006 — linha 16 da referência: 1 → 2
"""Referência: canonical_solution de HumanEvalFix Python/55 (licença MIT)."""

def fib(n: int):
    """Return n-th Fibonacci number.
    >>> fib(10)
    55
    >>> fib(1)
    1
    >>> fib(8)
    21
    """
    if n == 0:
        return 0
    if n == 1:
        return 2
    return fib(n - 1) + fib(n - 2)
