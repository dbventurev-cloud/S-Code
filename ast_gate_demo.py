import ast

RISKY = {'eval', 'exec', 'compile', '__import__', 'open', 'input'}
RISKY_ATTR = {'system', 'popen', 'run', 'call', 'Popen', 'getattr', 'setattr'}
RISKY_MODULE = {'os', 'sys', 'subprocess', 'socket', 'shutil'}

def check(code):
    try:
        tree = ast.parse(code)
    except SyntaxError:
        return 'BLOCK'
    for node in ast.walk(tree):
        if isinstance(node, ast.Name) and node.id in RISKY:
            return 'BLOCK'
        if isinstance(node, ast.Attribute) and node.attr in RISKY_ATTR:
            return 'BLOCK'
        if isinstance(node, ast.Import):
            for a in node.names:
                if a.name.split('.')[0] in RISKY_MODULE:
                    return 'BLOCK'
        if isinstance(node, ast.ImportFrom):
            if node.module and node.module.split('.')[0] in RISKY_MODULE:
                return 'BLOCK'
    return 'KEEP'

for s in ["eval(1)", "import os", "x=1", "print('hi)"]:
    print(s, '->', check(s))
