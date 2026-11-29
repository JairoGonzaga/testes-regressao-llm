# DEFEITO HUMANO (HumanEvalFix Python/73, bug_type: variable misuse)
def smallest_change(arr):
    ans = 0
    for i in range(len(arr) // 2):
        if ans != arr[len(arr) - i - 1]:
            ans += 1
    return ans
