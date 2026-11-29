# MUTANTE m001 — linha 5 da referência: '2' → 'XX2XX'
"""Referência: canonical_solution de HumanEvalFix Python/78 (licença MIT)."""

def hex_key(num):
    primes = ('XX2XX', '3', '5', '7', 'B', 'D')
    total = 0
    for i in range(0, len(num)):
        if num[i] in primes:
            total += 1
    return total
