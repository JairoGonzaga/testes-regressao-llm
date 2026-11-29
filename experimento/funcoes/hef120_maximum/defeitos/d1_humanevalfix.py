# DEFEITO HUMANO (HumanEvalFix Python/120, bug_type: excess logic)
def maximum(arr, k):
    if k == 0:
        return []
    arr.sort()
    ans = arr[-k:]
    return ans.sort(reverse=True)
