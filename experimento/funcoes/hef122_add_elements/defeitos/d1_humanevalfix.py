# DEFEITO HUMANO (HumanEvalFix Python/122, bug_type: missing logic)
def add_elements(arr, k):
    return sum(elem for elem in arr if len(str(elem)) <= 2)
