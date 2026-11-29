# DEFEITO HUMANO (HumanEvalFix Python/4, bug_type: variable misuse)
from typing import List


def mean_absolute_deviation(numbers: List[float]) -> float:
    mean = sum(numbers) / len(numbers)
    return sum(abs(x - mean) for x in numbers) / mean
