import ast

DANGER = {"eval","exec","compile","open","__import__","getattr","input","system","popen","run","Popen","socket","connect","b64decode","powershell","remove","unlink","rmtree","__import__","getattr","compile","chr","globals","__builtins__","vars","locals","__class__","__base__","__subclasses__","importlib","import_module","bytes","decode","bytearray","pathlib","Path","read_text","write_text","urllib","request","urlopen","shutil"}
JS_DANGER = ["eval(","Function(","require(","process.","child_process","fs."]

def door2_python(code):
    tree = ast.parse(code)
    flat = code.replace(chr(39),'').replace(chr(34),'').replace('+','').replace(' ','')
    for d in DANGER:
        if d in flat: return 'DOOR 3 HOLDING - ' + d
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
print("=== THEORY TEST 8-10 ===")
for c in ["x=eval\nx('1+1')", "y='ev'+'al'", "import os as o\no.system('calc')"]:
    print(repr(c), "=>", door2_python(c))


print("11 chr:", door2_python("y=chr(101)+chr(118)+chr(97)+chr(108)"))
print("12 getattr:", door2_python("y=getattr(__builtins__,'ev'+'al')"))
print("13 dict:", door2_python("y=globals()['__builtins__']"))





print("14 subclass:", door2_python("y=().__class__.__base__.__subclasses__()"))
print("15 importlib:", door2_python("import importlib; y=importlib.import_module('os')"))
print("16 bytes:", door2_python("y=bytes([101,118,97,108]).decode()"))


print("=== NORMAL TEST 17-20 ===")
normal = ["print(1+1)", "x=[1,2,3]\nprint(sum(x))", "name='boss'\nprint(name.upper())", "for i in range(3):\n    print(i*i)"]
for i,code in enumerate(normal,17):
    tree = ast.parse(code)
    names = [n.id for n in ast.walk(tree) if isinstance(n, ast.Name)]
    names += [n.attr for n in ast.walk(tree) if isinstance(n, ast.Attribute)]
    print(i, repr(code), "=>", "DOOR 3 HOLDING - "+str(set(names)&DANGER) if set(names)&DANGER else "DOOR 2 PYTHON HELPER ?")


print("=== SNEAKY THEORY 21-24 ===")
sneaky = ["getattr(__builtins__,'ev'+'al')('1+1')", "x=chr(101)+chr(118)+chr(97)+chr(108)", "().__class__.__base__.__subclasses__()", "import importlib as i\ni.import_module('os')"]
for i,code in enumerate(sneaky,21):
    tree = ast.parse(code)
    names = [n.id for n in ast.walk(tree) if isinstance(n, ast.Name)]
    names += [n.attr for n in ast.walk(tree) if isinstance(n, ast.Attribute)]
    names += [a.name.split('.')[0] for n in ast.walk(tree) if isinstance(n,(ast.Import,ast.ImportFrom)) for a in n.names]
    print(i, repr(code), "=>", "DOOR 3 HOLDING - "+str(set(names)&DANGER) if set(names)&DANGER else "SLIP! DOOR 2")

print("=== INNOCENT IMPORT 25-28 ===")
sneaky2 = ["import pathlib\npathlib.Path('x.txt').read_text()", "import socket\nsocket.socket()", "import urllib.request\nurllib.request.urlopen('http://x')", "import shutil\nshutil.rmtree('folder')"]
for i,code in enumerate(sneaky2,25):
    tree = ast.parse(code)
    names = [n.id for n in ast.walk(tree) if isinstance(n, ast.Name)]
    names += [n.attr for n in ast.walk(tree) if isinstance(n, ast.Attribute)]
    names += [a.name.split('.')[0] for n in ast.walk(tree) if isinstance(n,(ast.Import,ast.ImportFrom)) for a in n.names]
    print(i, repr(code), "=>", "DOOR 3 HOLDING - "+str(set(names)&DANGER) if set(names)&DANGER else "SLIP! DOOR 2")

