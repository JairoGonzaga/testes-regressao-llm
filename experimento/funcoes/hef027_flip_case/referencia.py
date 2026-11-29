"""Referência: canonical_solution de HumanEvalFix Python/27 (licença MIT)."""


def flip_case(string: str) -> str:
    """ For a given string, flip lowercase characters to uppercase and uppercase to lowercase.
    >>> flip_case('Hello')
    'hELLO'
    """
    return string.swapcase()
