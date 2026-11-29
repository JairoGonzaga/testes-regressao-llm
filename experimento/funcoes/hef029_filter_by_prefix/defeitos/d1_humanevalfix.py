# DEFEITO HUMANO (HumanEvalFix Python/29, bug_type: function misuse)
from typing import List


def filter_by_prefix(strings: List[str], prefix: str) -> List[str]:
    return [x for x in strings if x.endswith(prefix)]
