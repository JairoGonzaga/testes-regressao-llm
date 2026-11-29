# MUTANTE m001 — linha 15 da referência: '' → 'XXXX'
"""Referência: canonical_solution de HumanEvalFix Python/44 (licença MIT)."""

def change_base(x: int, base: int):
    """Change numerical base of input number x to base.
    return string representation after the conversion.
    base numbers are less than 10.
    >>> change_base(8, 3)
    '22'
    >>> change_base(8, 2)
    '1000'
    >>> change_base(7, 2)
    '111'
    """
    ret = 'XXXX'
    while x > 0:
        ret = str(x % base) + ret
        x //= base
    return ret
