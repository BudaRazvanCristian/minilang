import re

# Tipuri de tokeni
TOKENS = [
    ('NUMBER',   r'\d+(\.\d+)?'),
    ('IDENT',    r'[a-zA-Z_][a-zA-Z0-9_]*'),
    ('PLUS',     r'\+'),
    ('MINUS',    r'-'),
    ('MULT',     r'\*'),
    ('DIV',      r'/'),
    ('MOD',      r'%'),
    ('LPAREN',   r'\('),
    ('RPAREN',   r'\)'),
    ('LBRACE',   r'\{'),
    ('RBRACE',   r'\}'),
    ('SEMICOLON',r';'),
    ('ASSIGN',   r'='),
    ('GT',       r'>'),
    ('LT',       r'<'),
    ('EQ',       r'=='),
    ('NEQ',      r'!='),
    ('WS',       r'\s+'),
]

KEYWORDS = {'if', 'while', 'print', 'true', 'false'}

class Token:
    def __init__(self, type_, value):
        self.type = type_
        self.value = value

    def __repr__(self):
        return f"{self.type}:{self.value}"


def lexer(code):
    tokens = []
    pos = 0

    while pos < len(code):
        match = None

        # 5. lexer - transforma codul in tokeni folosind expresii regulate
        # recunoaste elemente precum nuere, variabile, operatori.
        for token_type, pattern in TOKENS:
            regex = re.compile(pattern)
            match = regex.match(code, pos)

            if match:
                value = match.group(0)

                # eliminare spatii
                if token_type != 'WS':
                    if token_type == 'IDENT' and value in KEYWORDS:
                        token_type = value.upper()

                    tokens.append(Token(token_type, value))

                pos = match.end()
                break

        if not match:
            # eroare
            raise Exception(f"Caracter invalid: {code[pos]}")

    return tokens