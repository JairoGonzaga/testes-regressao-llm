# DEFEITO HUMANO (HumanEvalFix Python/22, bug_type: variable misuse)
from typing import List, Any


def filter_integers(values: List[Any]) -> List[int]:
    out = [x for x in values if isinstance(x, int)]
    return values
