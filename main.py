from lexer import lexer
from parser import Parser
from interpreter import Interpreter


code = """
x = 10;
y = x * 2 + 5;

if (y > 20) {
    print(y);
}

while (x < 15) {
    x = x + 1;
    print(x);
}
"""

# 1. LEXER
tokens = lexer(code)

# 2. PARSER
parser = Parser(tokens)
ast = parser.parse()

# 3. INTERPRETER
interpreter = Interpreter()

# rulează fiecare statement din AST
for stmt in ast:
    interpreter.visit(stmt)

print("Program finished.")