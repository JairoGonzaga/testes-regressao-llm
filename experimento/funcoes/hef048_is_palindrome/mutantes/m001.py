# MUTANTE m001 — linha 17 da referência: 1 → 2
"""Referência: canonical_solution de HumanEvalFix Python/48 (licença MIT)."""

def is_palindrome(text: str):
    """
    Checks if given string is a palindrome
    >>> is_palindrome('')
    True
    >>> is_palindrome('aba')
    True
    >>> is_palindrome('aaaaa')
    True
    >>> is_palindrome('zbcd')
    False
    """
    for i in range(len(text)):
        if text[i] != text[len(text) - 2 - i]:
            return False
    return True
