# MUTANTE m001 — linha 3 da referência: '\nAdd more test cases.\n' → 'XX\nAdd more test cases.\nXX'
"""Referência: canonical_solution de HumanEvalFix Python/64 (licença MIT)."""
FIX = 'XX\nAdd more test cases.\nXX'

def vowels_count(s):
    """Write a function vowels_count which takes a string representing
    a word as input and returns the number of vowels in the string.
    Vowels in this case are 'a', 'e', 'i', 'o', 'u'. Here, 'y' is also a
    vowel, but only when it is at the end of the given word.

    Example:
    >>> vowels_count("abcde")
    2
    >>> vowels_count("ACEDY")
    3
    """
    vowels = 'aeiouAEIOU'
    n_vowels = sum((c in vowels for c in s))
    if s[-1] == 'y' or s[-1] == 'Y':
        n_vowels += 1
    return n_vowels
