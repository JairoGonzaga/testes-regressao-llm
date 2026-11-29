# DEFEITO HUMANO (HumanEvalFix Python/56, bug_type: operator misuse)
def correct_bracketing(brackets: str):
    depth = 0
    for b in brackets:
        if b == ">":
            depth += 1
        else:
            depth -= 1
        if depth < 0:
            return False
    return depth == 0
