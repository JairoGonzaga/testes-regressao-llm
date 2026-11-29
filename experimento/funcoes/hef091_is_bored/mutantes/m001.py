# MUTANTE m001 — linha 16 da referência: '[.?!]\\s*' → 'XX[.?!]\\s*XX'
"""Referência: canonical_solution de HumanEvalFix Python/91 (licença MIT)."""

def is_bored(S):
    """
    You'll be given a string of words, and your task is to count the number
    of boredoms. A boredom is a sentence that starts with the word "I".
    Sentences are delimited by '.', '?' or '!'.
   
    For example:
    >>> is_bored("Hello world")
    0
    >>> is_bored("The sky is blue. The sun is shining. I love this weather")
    1
    """
    import re
    sentences = re.split('XX[.?!]\\s*XX', S)
    return sum((sentence[0:2] == 'I ' for sentence in sentences))
