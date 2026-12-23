"""Interpreter for MiniLang (Task 4).

evaluate(node, env, scope) returns the value of node: a Python int or bool.
env maps each visible name to its value. It is never modified: a binding makes
a new dictionary.

scope decides which environment a function body is evaluated in:
  - static:  the environment where the function was defined;
  - dynamic: the environment at the call.

The type checker follows static scoping. Under dynamic scoping a name can have
a different type at the call, so operand types are checked again here.
"""
from dataclasses import dataclass

from .ast_nodes import (BinOp, Bool, Call, FunDef, If, Let, Max, Node, Not,
                        Num, Var)
from .errors import RuntimeErrorML


@dataclass
class Closure:
    """The value of a function, with the environment it was defined in."""
    param: str
    body: Node
    env: dict


def evaluate(node: Node, env: dict, scope: str):
    match node:
        case Num(value) | Bool(value):
            return value

        case Var(name):
            if isinstance(env[name], Closure):
                raise RuntimeErrorML(f"function '{name}' used without an argument")
            return env[name]

        case BinOp("and", left, right):        # right only if left is true
            return (eval_bool(left, env, scope, "'and'")
                    and eval_bool(right, env, scope, "'and'"))

        case BinOp("or", left, right):         # right only if left is false
            return (eval_bool(left, env, scope, "'or'")
                    or eval_bool(right, env, scope, "'or'"))

        case BinOp(op, left, right):
            a = eval_int(left, env, scope, f"'{op}'")
            b = eval_int(right, env, scope, f"'{op}'")
            return apply_operator(op, a, b)

        case Not(expr):
            return not eval_bool(expr, env, scope, "'not'")

        case Max(left, right):
            a = eval_int(left, env, scope, "'max'")
            b = eval_int(right, env, scope, "'max'")
            return a if a > b else b

        case If(cond, then_branch, else_branch):
            if eval_bool(cond, env, scope, "'if'"):
                return evaluate(then_branch, env, scope)
            return evaluate(else_branch, env, scope)

        case Let(name, value, body):
            bound = evaluate(value, env, scope)
            return evaluate(body, {**env, name: bound}, scope)

        case FunDef(name, param, body, rest):
            return evaluate(rest, {**env, name: Closure(param, body, env)}, scope)

        case Call(name, arg):
            function = env[name]
            if not isinstance(function, Closure):
                raise RuntimeErrorML(f"'{name}' is not a function")
            value = eval_int(arg, env, scope, f"'{name}'")
            base = function.env if scope == "static" else env
            try:
                return evaluate(function.body, {**base, function.param: value},
                                scope)
            except RecursionError:
                raise RuntimeErrorML("too many nested calls") from None

    raise TypeError(f"unknown AST node: {node!r}")


def eval_int(node: Node, env: dict, scope: str, user: str) -> int:
    value = evaluate(node, env, scope)
    if isinstance(value, bool):                # bool is a subclass of int
        raise RuntimeErrorML(f"{user} needs an int, found a bool")
    return value


def eval_bool(node: Node, env: dict, scope: str, user: str) -> bool:
    value = evaluate(node, env, scope)
    if not isinstance(value, bool):
        raise RuntimeErrorML(f"{user} needs a bool, found an int")
    return value


def apply_operator(op: str, a: int, b: int):
    match op:
        case "+":
            return a + b
        case "-":
            return a - b
        case "*":
            return a * b
        case "/":
            return divide(a, b)
        case "%":
            if b == 0:
                raise RuntimeErrorML("modulo by zero")
            return a - b * divide(a, b)        # takes the sign of a
        case "^":
            if b < 0:
                raise RuntimeErrorML("negative exponent")
            return a ** b
        case "<":
            return a < b
        case "==":
            return a == b
    raise ValueError(f"unknown operator: {op}")


def divide(a: int, b: int) -> int:
    """Integer division rounding toward zero (Python's // rounds down)."""
    if b == 0:
        raise RuntimeErrorML("division by zero")
    quotient = abs(a) // abs(b)
    return quotient if (a < 0) == (b < 0) else -quotient


def format_value(value) -> str:
    """Print values as required: 7, true or false."""
    if isinstance(value, bool):
        return "true" if value else "false"
    return str(value)
