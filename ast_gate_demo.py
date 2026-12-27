import ast 
Risky = {"eval", "exec","compile"}
tests = ["eval(1)", "exec('a=2')", "x=1"]
for code in tests:
    tree = ast.parse(code)
    names = [n.id for n in ast.walk(tree) if isinstance(n, ast.Name)]
    print(code, "BLOCK" if set(names) & RISKY else "KEEP")
