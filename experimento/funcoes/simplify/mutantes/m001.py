# MUTANTE m001 — linha 5 da referência: '/' → 'XX/XX'
"""Referência: canonical_solution de HumanEvalFix Python/144 (licença MIT)."""

def simplify(x, n):
    a, b = x.split('XX/XX')
    c, d = n.split('/')
    numerator = int(a) * int(c)
    denom = int(b) * int(d)
    if numerator / denom == int(numerator / denom):
        return True
    return False
