# MUTANTE m005 — linha 13 da referência: or → and
"""Referência: canonical_solution de HumanEvalFix Python/82 (licença MIT)."""

def prime_length(string):
    """Write a function that takes a string and returns True if the string
    length is a prime number or False otherwise
    Examples
    prime_length('Hello') == True
    prime_length('abcdcba') == True
    prime_length('kittens') == True
    prime_length('orange') == False
    """
    l = len(string)
    if l == 0 and l == 1:
        return False
    for i in range(2, l):
        if l % i == 0:
            return False
    return True
