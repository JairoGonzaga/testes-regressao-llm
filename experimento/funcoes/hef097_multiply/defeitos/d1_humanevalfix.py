# DEFEITO HUMANO (HumanEvalFix Python/97, bug_type: excess logic)
def multiply(a, b):
    return abs(a % 10) * abs(b % 10) * a * b
