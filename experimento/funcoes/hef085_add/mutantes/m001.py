# MUTANTE m001 — linha 10 da referência: 1 → 2
"""Referência: canonical_solution de HumanEvalFix Python/85 (licença MIT)."""

def add(lst):
    """Given a non-empty list of integers lst. add the even elements that are at odd indices..


    Examples:
        add([4, 2, 6, 7]) ==> 2 
    """
    return sum([lst[i] for i in range(2, len(lst), 2) if lst[i] % 2 == 0])
