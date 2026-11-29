# how_many_times

Especificação original do HumanEval (docstring, em inglês).

## Regras

- **R1** — Comportamento descrito na docstring abaixo:

  ```text
  Find how many times a given substring can be found in the original string. Count overlaping cases.
  >>> how_many_times('', 'a')
  0
  >>> how_many_times('aaa', 'a')
  3
  >>> how_many_times('aaaa', 'aa')
  3
  ```

Código completo da declaração (sem implementação):

```python


def how_many_times(string: str, substring: str) -> int:
    """ Find how many times a given substring can be found in the original string. Count overlaping cases.
    >>> how_many_times('', 'a')
    0
    >>> how_many_times('aaa', 'a')
    3
    >>> how_many_times('aaaa', 'aa')
    3
    """
```
