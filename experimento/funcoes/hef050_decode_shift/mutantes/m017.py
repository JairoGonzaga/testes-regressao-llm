# MUTANTE m017 — linha 15 da referência: 'a' → 'XXaXX'
"""Referência: canonical_solution de HumanEvalFix Python/50 (licença MIT)."""

def encode_shift(s: str):
    """
    returns encoded string by shifting every character by 5 in the alphabet.
    """
    return ''.join([chr((ord(ch) + 5 - ord('a')) % 26 + ord('a')) for ch in s])

def decode_shift(s: str):
    """
    takes as input string encoded with encode_shift function. Returns decoded string.
    """
    return ''.join([chr((ord(ch) - 5 - ord('a')) % 26 + ord('XXaXX')) for ch in s])
