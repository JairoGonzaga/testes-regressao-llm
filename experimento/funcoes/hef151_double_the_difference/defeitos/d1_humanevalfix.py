# DEFEITO HUMANO (HumanEvalFix Python/151, bug_type: missing logic)
def double_the_difference(lst):
    return sum([i**2 for i in lst if i > 0 and "." not in str(i)])
