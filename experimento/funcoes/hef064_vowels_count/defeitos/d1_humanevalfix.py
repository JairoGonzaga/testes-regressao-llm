# DEFEITO HUMANO (HumanEvalFix Python/64, bug_type: missing logic)
FIX = """
Add more test cases.
"""

def vowels_count(s):
    vowels = "aeiouyAEIOUY"
    n_vowels = sum(c in vowels for c in s)
    return n_vowels
