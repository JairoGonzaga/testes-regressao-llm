# DEFEITO HUMANO (HumanEvalFix Python/2, bug_type: excess logic)
def truncate_number(number: float) -> float:
    return number % 1.0 + 1.0
