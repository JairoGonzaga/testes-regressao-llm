# MUTANTE m002 — linha 20 da referência: 'a' → 'XXaXX'
"""Referência: canonical_solution de HumanEvalFix Python/51 (licença MIT)."""

def remove_vowels(text):
    """
    remove_vowels is a function that takes string and returns string without vowels.
    >>> remove_vowels('')
    ''
    >>> remove_vowels("abcdef
ghijklm")
    'bcdf
ghjklm'
    >>> remove_vowels('abcdef')
    'bcdf'
    >>> remove_vowels('aaaaa')
    ''
    >>> remove_vowels('aaBAA')
    'B'
    >>> remove_vowels('zbcd')
    'zbcd'
    """
    return ''.join([s for s in text if s.lower() not in ['XXaXX', 'e', 'i', 'o', 'u']])
