# MUTANTE m006 — linha 15 da referência: == → !=
"""Referência: canonical_solution de HumanEvalFix Python/150 (licença MIT)."""

def x_or_y(n, x, y):
    """A simple program which should return the value of x if n is 
    a prime number and should return the value of y otherwise.

    Examples:
    for x_or_y(7, 34, 12) == 34
    for x_or_y(15, 8, 5) == 5
    
    """
    if n == 1:
        return y
    for i in range(2, n):
        if n % i != 0:
            return y
            break
    else:
        return x
