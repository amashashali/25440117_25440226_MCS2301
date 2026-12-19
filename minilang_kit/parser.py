"""Recursive-descent parser for MiniLang (Task 2).

There is one parse_... method per nonterminal in grammar.ebnf. The
left-recursive rules (Or, And, Additive, Term, Power) would make a method
call itself forever, so each one is rewritten as a loop:

    A = A op B | B    becomes    A = B { op B }

The loop puts the tree built so far on the left of each new node, which
keeps the operators left-associative.
"""
from .ast_nodes import (BinOp, Bool, Call, FunDef, If, Let, Max, Node, Not,
                        Num, Var)
from .errors import ParseError
from .lexer import Token, tokenize


class Parser:
    def __init__(self, tokens: list[Token]):
        self.tokens = tokens
        self.pos = 0

    # ---- helpers ----

    def peek(self) -> Token:
        return self.tokens[self.pos]

    def advance(self) -> Token:
        tok = self.tokens[self.pos]
        if tok.kind != "EOF":
            self.pos += 1
        return tok

    def check(self, kind: str, value: str | None = None) -> bool:
        tok = self.peek()
        return tok.kind == kind and (value is None or tok.value == value)

    def match(self, kind: str, value: str | None = None) -> bool:
        """Consume the next token if it matches; return whether it did."""
        if self.check(kind, value):
            self.advance()
            return True
        return False

    def expect(self, kind: str, value: str | None = None) -> Token:
        """Consume the next token, or raise a parse error at its position."""
        if self.check(kind, value):
            return self.advance()
        tok = self.peek()
        wanted = value if value is not None else kind.lower()
        raise ParseError(tok.line, tok.col, wanted)

    # ---- grammar ----

    def parse_program(self) -> Node:
        node = self.parse_expr()
        self.expect("EOF")          # the whole input must be one expression
        return node

    def parse_expr(self) -> Node:
        """Expr = "let" ... | "let" "fun" ... | "if" ... | Or"""
        if self.match("KEYWORD", "let"):
            if self.match("KEYWORD", "fun"):
                return self.parse_fun_rest()
            return self.parse_let_rest()
        if self.match("KEYWORD", "if"):
            return self.parse_if_rest()
        return self.parse_or()

    def parse_let_rest(self) -> Node:
        """IDENT "=" Expr "in" Expr, after "let"."""
        name = self.expect("IDENT").value
        self.expect("OP", "=")
        value = self.parse_expr()
        self.expect("KEYWORD", "in")
        return Let(name, value, self.parse_expr())

    def parse_fun_rest(self) -> Node:
        """IDENT "(" IDENT ")" "=" Expr "in" Expr, after "let" "fun"."""
        name = self.expect("IDENT").value
        self.expect("OP", "(")
        param = self.expect("IDENT").value
        self.expect("OP", ")")
        self.expect("OP", "=")
        body = self.parse_expr()
        self.expect("KEYWORD", "in")
        return FunDef(name, param, body, self.parse_expr())

    def parse_if_rest(self) -> Node:
        """Expr "then" Expr "else" Expr, after "if"."""
        cond = self.parse_expr()
        self.expect("KEYWORD", "then")
        then_branch = self.parse_expr()
        self.expect("KEYWORD", "else")
        return If(cond, then_branch, self.parse_expr())

    def parse_or(self) -> Node:
        """Or = And { "or" And }"""
        left = self.parse_and()
        while self.match("KEYWORD", "or"):
            left = BinOp("or", left, self.parse_and())
        return left

    def parse_and(self) -> Node:
        """And = Not { "and" Not }"""
        left = self.parse_not()
        while self.match("KEYWORD", "and"):
            left = BinOp("and", left, self.parse_not())
        return left

    def parse_not(self) -> Node:
        """Not = "not" Not | Comparison"""
        if self.match("KEYWORD", "not"):
            return Not(self.parse_not())
        return self.parse_comparison()

    def parse_comparison(self) -> Node:
        """Comparison = Additive [ ( "<" | "==" ) Additive ]"""
        left = self.parse_additive()
        if self.check("OP", "<") or self.check("OP", "=="):  # not a loop:
            op = self.advance().value                        # non-associative
            return BinOp(op, left, self.parse_additive())
        return left

    def parse_additive(self) -> Node:
        """Additive = Term { ( "+" | "-" ) Term }"""
        left = self.parse_term()
        while self.check("OP", "+") or self.check("OP", "-"):
            op = self.advance().value
            left = BinOp(op, left, self.parse_term())
        return left

    def parse_term(self) -> Node:
        """Term = Power { ( "*" | "/" | "%" ) Power }"""
        left = self.parse_power()
        while (self.check("OP", "*") or self.check("OP", "/")
               or self.check("OP", "%")):
            op = self.advance().value
            left = BinOp(op, left, self.parse_power())
        return left

    def parse_power(self) -> Node:
        """Power = Primary { "^" Primary }   (left-associative: d1 is odd)"""
        left = self.parse_primary()
        while self.match("OP", "^"):
            left = BinOp("^", left, self.parse_primary())
        return left

    def parse_primary(self) -> Node:
        """Primary = INT | "true" | "false" | IDENT | IDENT "(" Expr ")"
                   | "max" "(" Expr "," Expr ")" | "(" Expr ")"
        """
        tok = self.peek()
        if self.match("INT"):
            return Num(int(tok.value))
        if self.match("KEYWORD", "true"):
            return Bool(True)
        if self.match("KEYWORD", "false"):
            return Bool(False)
        if self.match("IDENT"):
            if self.match("OP", "("):
                arg = self.parse_expr()
                self.expect("OP", ")")
                return Call(tok.value, arg)
            return Var(tok.value)
        if self.match("KEYWORD", "max"):
            self.expect("OP", "(")
            left = self.parse_expr()
            self.expect("OP", ",")
            right = self.parse_expr()
            self.expect("OP", ")")
            return Max(left, right)
        if self.match("OP", "("):
            expr = self.parse_expr()
            self.expect("OP", ")")
            return expr
        raise ParseError(tok.line, tok.col, "an expression")


def parse(source: str) -> Node:
    return Parser(tokenize(source)).parse_program()
