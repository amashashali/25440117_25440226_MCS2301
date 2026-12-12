# 25440117_25440226_MCS2301

MCS2301 Principles of Programming Languages. MiniLang in Python 3.10 or later, standard library only.

## Members

| Name | Index number | Email |
|---|---|---|
| S. S. Hewawellalage | 25440117 | sandul.sanjitha@gmail.com |
| N. A. S. De Silva | 25440226 | amashashalindi@gmail.com |

Video (unlisted): [YouTube URL]

## Variant

d1 = 7 and d2 = 6.

- `^` is left-associative, so `2 ^ 3 ^ 2` means `(2 ^ 3) ^ 2`.
- Construct A: built-in `max(e1, e2)`, function-call syntax, `int × int → int`.
- Construct B: modulo `e1 % e2`, same level and associativity as `*` and `/`, `int × int → int`.

The three Task 1 test sentences are:

    2 ^ 3 ^ 2 - 4 - 1 * 7
    max(1 + 2, 3) * 2
    7 % 3 * 2 + 1

## Files

| File | Contents |
|---|---|
| `minilang.py` | Command-line entry point (`run`, `ast`, `check`) |
| `minilang_kit/` | Lexer, parser, type checker and interpreter |
| `variant.txt` | d1 and d2, one per line |
| `grammar.ebnf` | Task 1 grammar, including `max` and `%` |
| `parse_tree.txt` | The three parse trees, one per line |
| `tests/` | Test programs with `# expect` comments |
| `run_tests.py` | Test runner; writes `results.txt` |
| `results.txt` | Actual output of every test |

`max` is a keyword and a `Primary` alternative, so it binds as tightly as a function call. `%` is at the same level as `*` and `/`. Until a part is implemented, the matching command prints `NOT IMPLEMENTED: ...`.

## Commands

    python minilang.py ast FILE
    python minilang.py check FILE
    python minilang.py run FILE --scope=static
    python minilang.py run FILE --scope=dynamic

## Tests

Each `.ml` file puts the expected output in comments at the top, one line per command:

    # expect ast: (+ 1 (* 2 3))
    # expect check: OK
    # expect static: 7
    # expect dynamic: 7
    1 + 2 * 3

    python run_tests.py
    python run_tests.py tests/public
    python run_tests.py tests/own

`run_tests.py` prints PASS or FAIL for each expectation and writes every command and its actual output to `results.txt`.
