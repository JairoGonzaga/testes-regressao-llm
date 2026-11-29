# filter_by_prefix

Especificação original do HumanEval (docstring, em inglês).

## Regras

- **R1** — Comportamento descrito na docstring abaixo:

  ```text
  Filter an input list of strings only for ones that start with a given prefix.
  >>> filter_by_prefix([], 'a')
  []
  >>> filter_by_prefix(['abc', 'bcd', 'cde', 'array'], 'a')
  ['abc', 'array']
  ```

Código completo da declaração (sem implementação):

```python
from typing import List


def filter_by_prefix(strings: List[str], prefix: str) -> List[str]:
    """ Filter an input list of strings only for ones that start with a given prefix.
    >>> filter_by_prefix([], 'a')
    []
    >>> filter_by_prefix(['abc', 'bcd', 'cde', 'array'], 'a')
    ['abc', 'array']
    """
```
