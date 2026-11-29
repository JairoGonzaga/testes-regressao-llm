# MUTANTE m003 — linha 13 da referência: 2 → 3
"""Referência: canonical_solution de HumanEvalFix Python/98 (licença MIT)."""

def count_upper(s):
    """
    Given a string s, count the number of uppercase vowels in even indices.
    
    For example:
    count_upper('aBCdEf') returns 1
    count_upper('abcdefg') returns 0
    count_upper('dBBE') returns 0
    """
    count = 0
    for i in range(0, len(s), 3):
        if s[i] in 'AEIOU':
            count += 1
    return count
