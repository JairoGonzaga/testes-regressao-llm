# MUTANTE m005 — linha 6 da referência: 0 → 1
"""Referência: canonical_solution de HumanEvalFix Python/68 (licença MIT)."""

def pluck(arr):
    if len(arr) == 0:
        return []
    evens = list(filter(lambda x: x % 2 == 1, arr))
    if evens == []:
        return []
    return [min(evens), arr.index(min(evens))]
