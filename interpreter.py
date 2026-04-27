from ast_nodes import Number, Variable, BinOp, Assign, Print, If, WhileNode

class Interpreter:
    def __init__(self):
        self.variables = {}

    def visit(self, node):

        #  VALORI
        if isinstance(node, Number):
            return node.value

        elif isinstance(node, Variable):
            if node.name in self.variables:
                return self.variables[node.name]
            else:
                raise Exception(f"Variabila nedefinita: {node.name}")

        #  EXPRESII
        elif isinstance(node, BinOp):
            left = self.visit(node.left)
            right = self.visit(node.right)

            # aritmetice
            # analiza semantica
            if node.op == 'PLUS':
                return left + right
            elif node.op == 'MINUS':
                return left - right
            elif node.op == 'MULT':
                return left * right
            elif node.op == 'DIV':
                if right == 0:
                    raise Exception("Impartire la zero!")
                return left / right

            # comparații
            elif node.op == 'GT':
                return left > right
            elif node.op == 'LT':
                return left < right
            elif node.op == 'EQ':
                return left == right
            elif node.op == 'NEQ':
                return left != right

        elif isinstance(node, WhileNode):
            while self.visit(node.condition):
                for stmt in node.body:
                    self.visit(stmt)
            return None

        #  INSTRUCȚIUNI
        elif isinstance(node, Assign):
            value = self.visit(node.value)
            self.variables[node.name] = value
            return value

        elif isinstance(node, Print):
            value = self.visit(node.value)
            print(value)
            return value

        elif isinstance(node, If):
            condition = self.visit(node.condition)

            if condition:
                for stmt in node.body:
                    self.visit(stmt)

            return None

        else:
            raise Exception(f"Nod necunoscut: {node}")

    # interpreterul le executa secvential
    # adica citeste fiecare linie si o executa pe rand
    def run(self, statements):
        for stmt in statements:
            self.visit(stmt)

        return self.variables