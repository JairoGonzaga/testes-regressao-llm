# DEFEITO HUMANO (HumanEvalFix Python/62, bug_type: value misuse)
def derivative(xs: list):
    return [(i * x) for i, x in enumerate(xs)]
