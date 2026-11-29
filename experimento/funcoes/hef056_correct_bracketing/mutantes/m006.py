# MUTANTE m006 — linha 22 da referência: 1 → 2
"""Referência: canonical_solution de HumanEvalFix Python/56 (licença MIT)."""

def correct_bracketing(brackets: str):
    """ brackets is a string of "<" and ">".
    return True if every opening bracket has a corresponding closing bracket.

    >>> correct_bracketing("<")
    False
    >>> correct_bracketing("<>")
    True
    >>> correct_bracketing("<<><>>")
    True
    >>> correct_bracketing("><<>")
    False
    """
    depth = 0
    for b in brackets:
        if b == '<':
            depth += 1
        else:
            depth -= 2
        if depth < 0:
            return False
    return depth == 0
