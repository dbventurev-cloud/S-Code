import ast

DANGER = {"eval","exec","compile","open","__import__","getattr","input","system","popen","run","Popen","socket","connect","b64decode","powershell","remove","unlink","rmtree","__import__","getattr","compile"}
JS_DANGER = ["eval(","Function(","require(","process.","child_process","fs."]

def door2_python(code):
    tree = ast.parse(code)
    for node in ast.walk(tree):
        if isinstance(node, ast.Call):
            name = ""
            if isinstance(node.func, ast.Name): name = node.func.id
            if isinstance(node.func, ast.Attribute): name = node.func.attr
            if name in DANGER:
                return "DOOR 3 HOLDING - " + name
    return "DOOR 2 PYTHON HELPER - OK"

def door1_js(code):
    for word in JS_DANGER:
        if word in code:
            return "DOOR 3 HOLDING - JS " + word
    return "DOOR 1 JAVASCRIPT HELPER - OK"

print("=== DOOR 1 JAVASCRIPT ===")
for c in ["console.log(1+1)", "let x=2; x*3", "eval('1+1')", "require('fs')"]:
    print(c, "=>", door1_js(c))

print("=== DOOR 2 PYTHON ===")
for c in ["print(1+1)", "x=1", "eval('1+1')", "exec('x=1')", "open('a.txt')", "import os; os.system('dir')"]:
    print(c, "=>", door2_python(c))

print("ALL 3 DOORS FINISH")
print("=== BIG VIRUS FAKE TEST ===")
for c in ["import subprocess; subprocess.run('calc')", "import socket; socket.socket().connect(('1.2.3.4',4444))", "import base64; base64.b64decode('aGVsbG8=')", "import shutil; shutil.rmtree('C:/test')"]:
    print(c, "=>", door2_python(c))
print("=== HIDDEN HOLE TEST ===")
for c in ["__import__('os')", "getattr(os,'system')", "compile('1+1','x','eval')"]:
    print(c, "=>", door2_python(c))
