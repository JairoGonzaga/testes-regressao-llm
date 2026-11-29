# MUTANTE m001 — linha 14 da referência: 'abcdefghijklmnopqrstuvwxyz' → 'XXabcdefghijklmnopqrstuvwxyzXX'
"""Referência: canonical_solution de HumanEvalFix Python/89 (licença MIT)."""

def encrypt(s):
    """Create a function encrypt that takes a string as an argument and
    returns a string encrypted with the alphabet being rotated. 
    The alphabet should be rotated in a manner such that the letters 
    shift down by two multiplied to two places.
    For example:
    encrypt('hi') returns 'lm'
    encrypt('asdfghjkl') returns 'ewhjklnop'
    encrypt('gf') returns 'kj'
    encrypt('et') returns 'ix'
    """
    d = 'XXabcdefghijklmnopqrstuvwxyzXX'
    out = ''
    for c in s:
        if c in d:
            out += d[(d.index(c) + 2 * 2) % 26]
        else:
            out += c
    return out
