# triples_sum_to_zero

Especificação original do HumanEval (docstring, em inglês).

## Regras

- **R1** — Comportamento descrito na docstring abaixo:

  ```text
  triples_sum_to_zero takes a list of integers as an input.
  it returns True if there are three distinct elements in the list that
  sum to zero, and False otherwise.
  >>> triples_sum_to_zero([1, 3, 5, 0])
  False
  >>> triples_sum_to_zero([1, 3, -2, 1])
  True
  >>> triples_sum_to_zero([1, 2, 3, 7])
  False
  >>> triples_sum_to_zero([2, 4, -5, 3, 9, 7])
  True
  >>> triples_sum_to_zero([1])
  False
  ```

Código completo da declaração (sem implementação):

```python


def triples_sum_to_zero(l: list):
    """
    triples_sum_to_zero takes a list of integers as an input.
    it returns True if there are three distinct elements in the list that
    sum to zero, and False otherwise.

    >>> triples_sum_to_zero([1, 3, 5, 0])
    False
    >>> triples_sum_to_zero([1, 3, -2, 1])
    True
    >>> triples_sum_to_zero([1, 2, 3, 7])
    False
    >>> triples_sum_to_zero([2, 4, -5, 3, 9, 7])
    True
    >>> triples_sum_to_zero([1])
    False
    """
```
