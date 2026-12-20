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

## Parse trees

`parse_tree.txt` has one bracketed tree per line, in the same order as the sentences above.

1. `2 ^ 3 ^ 2 - 4 - 1 * 7`
2. `max(1 + 2, 3) * 2`
3. `7 % 3 * 2 + 1`

Line 2 is the tree for `max(1 + 2, 3) * 2`. `max` is a keyword and a `Primary` alternative, so it binds as tightly as a function call.

## Files in the repository

| File | Contents |
|---|---|
| `.gitignore` | Python bytecode, virtual environments, `.env`, and OS files |
| `README.md` | This file |
| `minilang.py` | Command-line entry point (`run`, `ast`, `check`) |
| `minilang_kit/lexer.py` | Lexer; `max` is a keyword |
| `minilang_kit/parser.py` | Recursive-descent parser, including `max`, `%` and left-associative `^` |
| `minilang_kit/ast_nodes.py` | AST node classes; `sexp()` prints the required S-expression |
| `minilang_kit/errors.py` | `ParseError`, `TypeCheckError`, `RuntimeErrorML` |
| `minilang_kit/typechecker.py` | Stub; `check` still prints `NOT IMPLEMENTED` |
| `minilang_kit/interpreter.py` | Stub; `run` still prints `NOT IMPLEMENTED` |
| `variant.txt` | d1 and d2, one per line: `7` then `6` |
| `grammar.ebnf` | Task 1 grammar, including `max` and `%` |
| `parse_tree.txt` | The three parse trees, one per line |
| `run_tests.py` | Test runner; writes `results.txt` |
| `tests/public/` | The five public test programs |
| `tests/own/01_parse_error_chained_comparison.ml` | Parse error: chained comparison |
| `tests/own/02_parse_error_missing_paren.ml` | Parse error: missing `)` in `let fun` |

Left-recursive rules (`or`, `and`, `+` `-`, `*` `/` `%`, `^`) are loops, so each operator stays left-associative. `ast` prints the S-expression. Because `max` is a keyword, `max(...)` always means the built-in. No variable or function can be called `max`.

## Commands

    python minilang.py ast FILE
    python minilang.py check FILE
    python minilang.py run FILE --scope=static
    python minilang.py run FILE --scope=dynamic

For `max(1 + 2, 3) * 2`:

    python minilang.py ast try.ml

this prints `(* (max (+ 1 2) 3) 2)`.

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
