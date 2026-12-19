"""Type checker for MiniLang (Task 3).

type_of follows the attribute grammar:
  - env, the inherited attribute, maps each visible name to its type and is
    passed down to the subexpressions;
  - the returned type, the synthesised attribute, is passed back up.

env is never modified. A binding makes a new dictionary, so a name is visible
only in the expression it was declared for.
"""
from .ast_nodes import (BinOp, Bool, Call, FunDef, If, Let, Max, Node, Not,
                        Num, Var)
from .errors import TypeCheckError

INT, BOOL, FUN = "int", "bool", "int -> int"

# operator: (type of both operands, type of the result)
OPERATORS = {
    "+": (INT, INT), "-": (INT, INT), "*": (INT, INT), "/": (INT, INT),
    "%": (INT, INT), "^": (INT, INT),
    "<": (INT, BOOL), "==": (INT, BOOL),
    "and": (BOOL, BOOL), "or": (BOOL, BOOL),
}


def require(node: Node, env: dict[str, str], wanted: str, what: str) -> None:
    """Raise a type error unless node has the wanted type."""
    actual = type_of(node, env)
    if actual != wanted:
        raise TypeCheckError(f"{what} must be {wanted}, found {actual}")


def type_of(node: Node, env: dict[str, str]) -> str:
    match node:
        case Num():
            return INT

        case Bool():
            return BOOL

        case Var(name):
            if name not in env:
                raise TypeCheckError(f"undeclared variable '{name}'")
            if env[name] == FUN:
                raise TypeCheckError(f"function '{name}' used without an argument")
            return env[name]

        case BinOp(op, left, right):
            operand, result = OPERATORS[op]
            require(left, env, operand, f"left operand of '{op}'")
            require(right, env, operand, f"right operand of '{op}'")
            return result

        case Not(expr):
            require(expr, env, BOOL, "operand of 'not'")
            return BOOL

        case Max(left, right):
            require(left, env, INT, "first argument of 'max'")
            require(right, env, INT, "second argument of 'max'")
            return INT

        case If(cond, then_branch, else_branch):
            require(cond, env, BOOL, "condition of 'if'")
            then_type = type_of(then_branch, env)
            else_type = type_of(else_branch, env)
            if then_type != else_type:
                raise TypeCheckError("branches of 'if' have different types: "
                                     f"{then_type} and {else_type}")
            return then_type

        case Let(name, value, body):
            value_type = type_of(value, env)
            return type_of(body, {**env, name: value_type})

        case FunDef(name, param, body, rest):
            # The body sees the parameter but not the function itself,
            # because functions are not recursive.
            require(body, {**env, param: INT}, INT, f"body of function '{name}'")
            return type_of(rest, {**env, name: FUN})

        case Call(name, arg):
            if name not in env:
                raise TypeCheckError(f"undeclared function '{name}'")
            if env[name] != FUN:
                raise TypeCheckError(f"'{name}' is not a function")
            require(arg, env, INT, f"argument of '{name}'")
            return INT

    raise TypeError(f"unknown AST node: {node!r}")


def check(node: Node) -> str:
    return type_of(node, {})
