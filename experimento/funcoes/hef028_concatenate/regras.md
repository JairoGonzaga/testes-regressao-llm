# concatenate

Especificação original do HumanEval (docstring, em inglês).

## Regras

- **R1** — Comportamento descrito na docstring abaixo:

  ```text
  Concatenate list of strings into a single string
  >>> concatenate([])
  ''
  >>> concatenate(['a', 'b', 'c'])
  'abc'
  ```

Código completo da declaração (sem implementação):

```python
from typing import List


def concatenate(strings: List[str]) -> str:
    """ Concatenate list of strings into a single string
    >>> concatenate([])
    ''
    >>> concatenate(['a', 'b', 'c'])
    'abc'
    """
```
