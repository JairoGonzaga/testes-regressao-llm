# DEFEITO HUMANO (HumanEvalFix Python/116, bug_type: variable misuse)
def sort_array(arr):
    return sorted(sorted(arr), key=lambda x: arr.count('1'))
