# DEFEITO HUMANO (HumanEvalFix Python/26, bug_type: operator misuse)
from typing import List


def remove_duplicates(numbers: List[int]) -> List[int]:
    import collections
    c = collections.Counter(numbers)
    return [n for n in numbers if c[n] < 1]
