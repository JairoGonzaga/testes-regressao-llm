# DEFEITO HUMANO (HumanEvalFix Python/115, bug_type: function misuse)
def max_fill(grid, capacity):
    import math
    return sum([math.floor(sum(arr)/capacity) for arr in grid])
