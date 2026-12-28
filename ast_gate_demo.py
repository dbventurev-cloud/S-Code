import ast 
RISKY = {"eval", "exec","compile","open","system","__import__","getattr"}
tests = ["eval(1)", "exec('a=2')"
         
         ,"compile(1)", "open(1)","print(1)","os.system(1)","x=1","__import__","getattr(os,'system')(1)"]
for code in tests:
    tree = ast.parse(code)
    names = [n.id for n in ast.walk(tree) if isinstance(n, ast.Name)]
    names += [n.attr for n in ast.walk(tree) if isinstance(n, ast.Attribute)]
    print(code, "BLOCK" if set(names) & RISKY else "KEEP")
