# DEFEITO HUMANO (HumanEvalFix Python/149, bug_type: missing logic)
def sorted_list_sum(lst):
    lst.sort()
    new_lst = []
    for i in lst:
        if len(i)%2 == 0:
            new_lst.append(i)
    return new_lst
