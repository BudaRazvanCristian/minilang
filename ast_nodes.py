class Number:
    def __init__(self, value):
        self.value = value

    def __repr__(self):
        return f"Number({self.value})"


class Variable:
    def __init__(self, name):
        self.name = name

    def __repr__(self):
        return f"Var({self.name})"


class BinOp:
    def __init__(self, left, op, right):
        self.left = left
        self.op = op
        self.right = right

    def __repr__(self):
        return f"({self.left} {self.op} {self.right})"


class Assign:
    def __init__(self, name, value):
        self.name = name
        self.value = value

    def __repr__(self):
        return f"{self.name} = {self.value}"


class Print:
    def __init__(self, value):
        self.value = value

    def __repr__(self):
        return f"print({self.value})"

class If:
    def __init__(self, condition, body):
        self.condition = condition
        self.body = body  # listă de instrucțiuni

    def __repr__(self):
        return f"if ({self.condition}) {{ {self.body} }}"

class WhileNode:
    def __init__(self, condition, body):
        self.condition = condition   # expresie
        self.body = body             # listă de statement-uri