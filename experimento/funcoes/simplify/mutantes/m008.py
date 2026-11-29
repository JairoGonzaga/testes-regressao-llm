# MUTANTE m008 — linha 10 da referência: True → False
"""Referência: canonical_solution de HumanEvalFix Python/144 (licença MIT)."""

def simplify(x, n):
    a, b = x.split('/')
    c, d = n.split('/')
    numerator = int(a) * int(c)
    denom = int(b) * int(d)
    if numerator / denom == int(numerator / denom):
        return False
    return False
