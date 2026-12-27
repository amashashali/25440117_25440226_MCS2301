# 25440117_25440226_MCS2301

MCS2301 Principles of Programming Languages, group assignment. MiniLang is a small expression language with a hand-written parser, a type checker and an interpreter that supports static and dynamic scoping.

| Member | Index number | Email |
|---|---|---|
| S. S. Hewawellalage | 25440117 | sandul.sanjitha@gmail.com |
| N. A. S. De Silva | 25440226 | amashashalindi@gmail.com |

**Video (unlisted):** TODO: add the unlisted YouTube URL

## Variant

d1 = 7 and d2 = 6, so:

- `^` is left-associative: `2 ^ 3 ^ 2` means `(2 ^ 3) ^ 2`, and `2 ^ 3 ^ 2` is 64
- construct A is the built-in `max(e1, e2)`, with function-call syntax, `int × int → int`
- construct B is modulo, `e1 % e2`, at the same level and associativity as `*` and `/`, `int × int → int`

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

## Requirements

Python 3.10 or later, standard library only. There is nothing to build or install. On systems where `python` is not available, use `python3` in the commands below.

## Usage

Run these from the top folder of the repository:

```bash
python minilang.py ast FILE                    # print the AST
python minilang.py check FILE                  # print OK or the type error
python minilang.py run FILE --scope=static     # print the result under static scoping
python minilang.py run FILE --scope=dynamic    # print the result under dynamic scoping
```

`run` type-checks the program first. Parse errors print as `PARSE ERROR at <line>:<col>: expected <token>`. Type errors print as `TYPE ERROR: <message>`. Run-time errors print as `RUNTIME ERROR: <message>`.

For `max(1 + 2, 3) * 2`:

    python minilang.py ast try.ml

this prints `(* (max (+ 1 2) 3) 2)`.

## Files

| File | Contents |
|---|---|
| `.gitignore` | Python bytecode, virtual environments, `.env`, and OS files |
| `README.md` | This file |
| `minilang.py` | Command-line entry point (`run`, `ast`, `check`) |
| `minilang_kit/lexer.py` | Lexer; `max` is a keyword |
| `minilang_kit/parser.py` | Recursive-descent parser, including `max`, `%` and left-associative `^` |
| `minilang_kit/ast_nodes.py` | AST node classes; `sexp()` prints the required S-expression |
| `minilang_kit/typechecker.py` | Type checker; `env` is the inherited attribute and the type is synthesised |
| `minilang_kit/interpreter.py` | Interpreter with static and dynamic scoping |
| `minilang_kit/errors.py` | `ParseError`, `TypeCheckError`, `RuntimeErrorML` |
| `variant.txt` | d1 and d2, one per line: `7` then `6` |
| `grammar.ebnf` | Task 1 grammar, including `max` and `%` |
| `parse_tree.txt` | Parse trees of the three test sentences: `^`, `max`, `%` |
| `tests/public/` | The five public tests |
| `tests/own/` | Our tests |
| `run_tests.py` | Test runner; writes `results.txt` |
| `results.txt` | Actual output of every test |

The lexer, AST classes, error classes, entry point and test runner come from the starter kit. In the lexer we reserved the word `max`. Because `max` is a keyword, `max(...)` always means the built-in. No variable or function can be called `max`.

Left-recursive rules (`or`, `and`, `+` `-`, `*` `/` `%`, `^`) are loops, so each operator stays left-associative. The type checker follows static scoping. Under dynamic scoping a name can have a different type at the call, so the interpreter checks operand types again.

## Running all tests

```bash
python run_tests.py
python run_tests.py tests/public
python run_tests.py tests/own
```

`run_tests.py` runs every program in `tests/` by default, compares the output with its `# expect` comments and writes every command and its actual output to `results.txt`. All 55 checks should pass.

Each `.ml` file puts the expected output in comments at the top, one line per command:

    # expect ast: (+ 1 (* 2 3))
    # expect check: OK
    # expect static: 7
    # expect dynamic: 7
    1 + 2 * 3

## Our tests

| Program in `tests/own/` | What it shows |
|---|---|
| `01_parse_error_chained_comparison.ml` | `1 < x < 3` is a syntax error |
| `02_parse_error_missing_paren.ml` | Missing `)` in a function definition |
| `03_type_error_bool_argument.ml` | Boolean argument to a function |
| `04_type_error_recursion.ml` | Functions are not recursive |
| `05_type_error_max_bool.ml` | Boolean argument to `max` |
| `06_test_sentence_power.ml` | Test sentence for `^` |
| `07_test_sentence_max.ml` | Test sentence for `max` |
| `08_test_sentence_modulo.ml` | Test sentence for `%` |
| `09_negative_division.ml` | `/` and `%` with a negative operand |
| `10_scoping_parameter.ml` | Static 210, dynamic 20 |
| `11_scoping_function.ml` | Static 5, dynamic 300 |
| `12_runtime_error_division.ml` | Division by zero |
| `13_dynamic_type_mismatch.ml` | Static 2, run-time error under dynamic scoping |

## Running each test

Public tests:

```bash
python minilang.py ast tests/public/01_arithmetic.ml
python minilang.py check tests/public/01_arithmetic.ml
python minilang.py run tests/public/01_arithmetic.ml --scope=static
python minilang.py run tests/public/01_arithmetic.ml --scope=dynamic

python minilang.py ast tests/public/02_let_if.ml
python minilang.py check tests/public/02_let_if.ml
python minilang.py run tests/public/02_let_if.ml --scope=static
python minilang.py run tests/public/02_let_if.ml --scope=dynamic

python minilang.py ast tests/public/03_scoping.ml
python minilang.py check tests/public/03_scoping.ml
python minilang.py run tests/public/03_scoping.ml --scope=static
python minilang.py run tests/public/03_scoping.ml --scope=dynamic

python minilang.py ast tests/public/04_type_error.ml
python minilang.py check tests/public/04_type_error.ml

python minilang.py ast tests/public/05_parse_error.ml
```

Our tests:

```bash
python minilang.py ast tests/own/01_parse_error_chained_comparison.ml

python minilang.py ast tests/own/02_parse_error_missing_paren.ml

python minilang.py ast tests/own/03_type_error_bool_argument.ml
python minilang.py check tests/own/03_type_error_bool_argument.ml

python minilang.py ast tests/own/04_type_error_recursion.ml
python minilang.py check tests/own/04_type_error_recursion.ml

python minilang.py ast tests/own/05_type_error_max_bool.ml
python minilang.py check tests/own/05_type_error_max_bool.ml

python minilang.py ast tests/own/06_test_sentence_power.ml
python minilang.py check tests/own/06_test_sentence_power.ml
python minilang.py run tests/own/06_test_sentence_power.ml --scope=static
python minilang.py run tests/own/06_test_sentence_power.ml --scope=dynamic

python minilang.py ast tests/own/07_test_sentence_max.ml
python minilang.py check tests/own/07_test_sentence_max.ml
python minilang.py run tests/own/07_test_sentence_max.ml --scope=static
python minilang.py run tests/own/07_test_sentence_max.ml --scope=dynamic

python minilang.py ast tests/own/08_test_sentence_modulo.ml
python minilang.py check tests/own/08_test_sentence_modulo.ml
python minilang.py run tests/own/08_test_sentence_modulo.ml --scope=static
python minilang.py run tests/own/08_test_sentence_modulo.ml --scope=dynamic

python minilang.py ast tests/own/09_negative_division.ml
python minilang.py check tests/own/09_negative_division.ml
python minilang.py run tests/own/09_negative_division.ml --scope=static
python minilang.py run tests/own/09_negative_division.ml --scope=dynamic

python minilang.py ast tests/own/10_scoping_parameter.ml
python minilang.py check tests/own/10_scoping_parameter.ml
python minilang.py run tests/own/10_scoping_parameter.ml --scope=static
python minilang.py run tests/own/10_scoping_parameter.ml --scope=dynamic

python minilang.py ast tests/own/11_scoping_function.ml
python minilang.py check tests/own/11_scoping_function.ml
python minilang.py run tests/own/11_scoping_function.ml --scope=static
python minilang.py run tests/own/11_scoping_function.ml --scope=dynamic

python minilang.py ast tests/own/12_runtime_error_division.ml
python minilang.py check tests/own/12_runtime_error_division.ml
python minilang.py run tests/own/12_runtime_error_division.ml --scope=static
python minilang.py run tests/own/12_runtime_error_division.ml --scope=dynamic

python minilang.py ast tests/own/13_dynamic_type_mismatch.ml
python minilang.py check tests/own/13_dynamic_type_mismatch.ml
python minilang.py run tests/own/13_dynamic_type_mismatch.ml --scope=static
python minilang.py run tests/own/13_dynamic_type_mismatch.ml --scope=dynamic
```
