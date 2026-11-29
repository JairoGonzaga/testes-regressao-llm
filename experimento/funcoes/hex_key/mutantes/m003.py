# MUTANTE m003 — linha 5 da referência: '5' → 'XX5XX'
"""Referência: canonical_solution de HumanEvalFix Python/78 (licença MIT)."""

def hex_key(num):
    primes = ('2', '3', 'XX5XX', '7', 'B', 'D')
    total = 0
    for i in range(0, len(num)):
        if num[i] in primes:
            total += 1
    return total
