# is_sorted

Especificação original do HumanEval (docstring, em inglês).

## Regras

- **R1** — Comportamento descrito na docstring abaixo:

  ```text
  Given a list of numbers, return whether or not they are sorted
  in ascending order. If list has more than 1 duplicate of the same
  number, return False. Assume no negative numbers and only integers.
  Examples
  is_sorted([5]) ➞ True
  is_sorted([1, 2, 3, 4, 5]) ➞ True
  is_sorted([1, 3, 2, 4, 5]) ➞ False
  is_sorted([1, 2, 3, 4, 5, 6]) ➞ True
  is_sorted([1, 2, 3, 4, 5, 6, 7]) ➞ True
  is_sorted([1, 3, 2, 4, 5, 6, 7]) ➞ False
  is_sorted([1, 2, 2, 3, 3, 4]) ➞ True
  is_sorted([1, 2, 2, 2, 3, 4]) ➞ False
  ```

Código completo da declaração (sem implementação):

```python

def is_sorted(lst):
    '''
    Given a list of numbers, return whether or not they are sorted
    in ascending order. If list has more than 1 duplicate of the same
    number, return False. Assume no negative numbers and only integers.

    Examples
    is_sorted([5]) ➞ True
    is_sorted([1, 2, 3, 4, 5]) ➞ True
    is_sorted([1, 3, 2, 4, 5]) ➞ False
    is_sorted([1, 2, 3, 4, 5, 6]) ➞ True
    is_sorted([1, 2, 3, 4, 5, 6, 7]) ➞ True
    is_sorted([1, 3, 2, 4, 5, 6, 7]) ➞ False
    is_sorted([1, 2, 2, 3, 3, 4]) ➞ True
    is_sorted([1, 2, 2, 2, 3, 4]) ➞ False
    '''
```
