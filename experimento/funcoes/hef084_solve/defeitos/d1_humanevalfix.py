# DEFEITO HUMANO (HumanEvalFix Python/84, bug_type: operator misuse)
def solve(N):
    return bin([int(i) for i in str(N)][-1])[2:]
