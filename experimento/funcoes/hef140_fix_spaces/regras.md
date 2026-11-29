# fix_spaces

Especificação original do HumanEval (docstring, em inglês).

## Regras

- **R1** — Comportamento descrito na docstring abaixo:

  ```text
  Given a string text, replace all spaces in it with underscores,
  and if a string has more than 2 consecutive spaces,
  then replace all consecutive spaces with -
  fix_spaces("Example") == "Example"
  fix_spaces("Example 1") == "Example_1"
  fix_spaces(" Example 2") == "_Example_2"
  fix_spaces(" Example   3") == "_Example-3"
  ```

Código completo da declaração (sem implementação):

```python

def fix_spaces(text):
    """
    Given a string text, replace all spaces in it with underscores, 
    and if a string has more than 2 consecutive spaces, 
    then replace all consecutive spaces with - 
    
    fix_spaces("Example") == "Example"
    fix_spaces("Example 1") == "Example_1"
    fix_spaces(" Example 2") == "_Example_2"
    fix_spaces(" Example   3") == "_Example-3"
    """
```
