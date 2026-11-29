# cycpattern_check

Especificação original do HumanEval (docstring, em inglês).

## Regras

- **R1** — Comportamento descrito na docstring abaixo:

  ```text
  You are given 2 words. You need to return True if the second word or any of its rotations is a substring in the first word
  cycpattern_check("abcd","abd") => False
  cycpattern_check("hello","ell") => True
  cycpattern_check("whassup","psus") => False
  cycpattern_check("abab","baa") => True
  cycpattern_check("efef","eeff") => False
  cycpattern_check("himenss","simen") => True
  ```

Código completo da declaração (sem implementação):

```python

def cycpattern_check(a , b):
    """You are given 2 words. You need to return True if the second word or any of its rotations is a substring in the first word
    cycpattern_check("abcd","abd") => False
    cycpattern_check("hello","ell") => True
    cycpattern_check("whassup","psus") => False
    cycpattern_check("abab","baa") => True
    cycpattern_check("efef","eeff") => False
    cycpattern_check("himenss","simen") => True

    """
```
