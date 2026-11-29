# MUTANTE m002 — linha 6 da referência: '/' → 'XX/XX'
"""Referência: canonical_solution de HumanEvalFix Python/144 (licença MIT)."""

def simplify(x, n):
    a, b = x.split('/')
    c, d = n.split('XX/XX')
    numerator = int(a) * int(c)
    denom = int(b) * int(d)
    if numerator / denom == int(numerator / denom):
        return True
    return False
