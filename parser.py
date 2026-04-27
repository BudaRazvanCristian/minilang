from ast_nodes import Number, Variable, BinOp, Assign, Print, If, WhileNode


class Parser:
    def __init__(self, tokens):
        self.tokens = tokens
        self.pos = 0

    def current(self):
        if self.pos < len(self.tokens):
            return self.tokens[self.pos]
        return None

    def eat(self, token_type):
        token = self.current()
        if token and token.type == token_type:
            self.pos += 1
            return token
        raise Exception(f"Expected {token_type}, got {token}")

    # PROGRAM = multiple statements
    # lista de instructiun unde parserul le construieste intr-un ast.
    # 2. structura programului
    # fiecare instructiune este transformata intr-un nod.
    def parse(self):
        statements = []
        while self.current():
            statements.append(self.statement())
        return statements

    # STATEMENT
    def statement(self):
        token = self.current()

        if not token:
            return None

        # instructiuni if while print
        # IF
        if token.type == 'IF':
            self.eat('IF')
            self.eat('LPAREN')
            condition = self.expr()
            self.eat('RPAREN')

            self.eat('LBRACE')
            body = []

            while self.current() and self.current().type != 'RBRACE':
                body.append(self.statement())

            self.eat('RBRACE')

            return If(condition, body)

        # WHILE
        if token.type == 'WHILE':
            return self.parse_while()

        # PRINT
        if token.type == 'PRINT':
            self.eat('PRINT')
            self.eat('LPAREN')
            value = self.expr()
            self.eat('RPAREN')
            self.eat('SEMICOLON')
            return Print(value)

        # ASSIGN atribuire
        if token.type == 'IDENT':
            name = self.eat('IDENT').value
            self.eat('ASSIGN')
            value = self.expr()
            self.eat('SEMICOLON')
            return Assign(name, value)

        raise Exception(f"Invalid statement starting with {token.type}")

    # WHILE
    def parse_while(self):
        self.eat("WHILE")
        self.eat("LPAREN")
        condition = self.expr()
        self.eat("RPAREN")

        self.eat("LBRACE")
        body = []

        while self.current() and self.current().type != "RBRACE":
            body.append(self.statement())

        self.eat("RBRACE")

        return WhileNode(condition, body)

    # EXPR (arithmetic + comparisons)
    def expr(self):
        node = self.term()

        # + / -
        while self.current() and self.current().type in ('PLUS', 'MINUS'):
            op = self.eat(self.current().type).type
            right = self.term()
            node = BinOp(node, op, right)

        # comparisons
        if self.current() and self.current().type in ('GT', 'LT', 'EQ', 'NEQ'):
            op = self.eat(self.current().type).type
            right = self.expr()
            node = BinOp(node, op, right)

        return node

    # TERM (* /)
    def term(self):
        node = self.factor()

        while self.current() and self.current().type in ('MULT', 'DIV'):
            op = self.eat(self.current().type).type
            right = self.factor()
            node = BinOp(node, op, right)

        return node

    # FACTOR
    def factor(self):
        token = self.current()

        if token.type == 'NUMBER':
            self.eat('NUMBER')
            return Number(float(token.value))

        elif token.type == 'IDENT':
            self.eat('IDENT')
            return Variable(token.value)

        elif token.type == 'LPAREN':
            self.eat('LPAREN')
            node = self.expr()
            self.eat('RPAREN')
            return node

        raise Exception(f"Invalid syntax at {token}")