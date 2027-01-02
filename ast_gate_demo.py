import ast
import re
import unicodedata
# 1. EXPANDED RISKY NAMES & BUILT-INS
RISKY_NAMES = {
    "eval", "exec", "compile", "system", "subprocess", "socket",
    "open", "__import__", "getattr", "delattr", "setattr", "hasattr",
    "__builtins__", "builtins", "globals", "locals", "vars", "dir",
    "breakpoint", "help", "input", "memoryview", "bytearray", "bytes",
    "chr", "ord", "id", "hash", "object", "type", "super",
    "classmethod", "staticmethod", "property", "decode", "encode",
    "format", "format_map"
}

# 3. STRING TRICK WHOLE-WORD TOKENS
SECRET_WORDS = {"eval", "exec", "os", "system", "subprocess", "socket", "open", "import"}

# 5. EXPLICITLY BLOCKED NODE TYPES (ALL ATTRIBUTES BLOCKED)
BLOCKED_NODES = (
    ast.Import, ast.ImportFrom, ast.While, ast.Global, ast.Nonlocal,
    ast.AsyncFunctionDef, ast.Await, ast.Yield, ast.YieldFrom,
    ast.Lambda, ast.ClassDef, ast.FunctionDef, ast.Attribute
)

# 6. STRICT ALLOW-LIST (INCLUDES Call, Pass, Subscript, Slice)
ALLOWED_NODES = (
    ast.Module, ast.Expr, ast.Assign, ast.AugAssign,
    ast.BinOp, ast.UnaryOp, ast.BoolOp, ast.Compare,
    ast.If, ast.For, ast.Pass, ast.Call,
    ast.Subscript, ast.Slice,
    ast.Name, ast.Load, ast.Store,
    ast.Constant, ast.List, ast.Dict, ast.Tuple, ast.Set,
    ast.keyword, ast.operator, ast.unaryop, ast.boolop, ast.cmpop
)

ALLOWED_CALLS = {
    "print", "len", "range", "int", "float", "str",
    "list", "dict", "set", "tuple", "abs", "min", "max", "sum"
}


def _eval_num(node):
    """Safely evaluate constant integer expressions (e.g., 10**9)."""
    if isinstance(node, ast.Constant) and isinstance(node.value, (int, float)):
        return node.value
    if isinstance(node, ast.UnaryOp) and isinstance(node.op, ast.USub):
        val = _eval_num(node.operand)
        return -val if val is not None else None
    if isinstance(node, ast.BinOp) and isinstance(node.op, ast.Pow):
        base = _eval_num(node.left)
        exp = _eval_num(node.right)
        if base is not None and exp is not None:
            if abs(base) > 10 or exp > 10:
                return 10**9
            try:
                return base ** exp
            except OverflowError:
                return 10**9
    return None


def _collect_str(node):
    """Reconstruct joined string literals (e.g., 'ev' + 'al')."""
    if isinstance(node, ast.Constant) and isinstance(node.value, str):
        return node.value
    if isinstance(node, ast.BinOp) and isinstance(node.op, ast.Add):
        left = _collect_str(node.left)
        right = _collect_str(node.right)
        if left is not None and right is not None:
            return left + right
    return None


def _is_sequence_node(node, seq_vars):
    """Identify lists, tuples, strings, or variables assigned to them."""
    if isinstance(node, (ast.List, ast.Tuple)):
        return True
    if isinstance(node, ast.Constant) and isinstance(node.value, str):
        return True
    if isinstance(node, ast.Name) and node.id in seq_vars:
        return True
    if isinstance(node,ast.BinOp) and isinstance(node.op, (ast.Mult, ast.Add)):
            return _is_sequence_node(node.left,seq_vars) or _is_sequence_node(node.right,seq_vars)
    return False


def s_code_gate(code: str) -> str:
    code = unicodedata.normalize("NFKC",code)
    # Rule 4: Code length limit
    if len(code) > 5000:
        return "BLOCK"

    try:
        tree = ast.parse(code)
    except SyntaxError:
        return "BLOCK"

    nodes = list(ast.walk(tree))
    # Rule 4: AST node count limit
    if len(nodes) > 500:
        return "BLOCK"

    # Track variables assigned to sequences (lists, tuples, strings)
    seq_vars = set()
    for n in nodes:
        if isinstance(n, ast.Assign):
            if isinstance(n.value, (ast.List, ast.Tuple)) or (
                isinstance(n.value, ast.Constant) and isinstance(n.value.value, str)
            ):
                for t in n.targets:
                    if isinstance(t, ast.Name):
                        seq_vars.add(t.id)

    for node in nodes:
        # Rule 5 & 6: Enforce strict allow-list & block forbidden nodes (including ast.Attribute)
        if isinstance(node, BLOCKED_NODES) or not isinstance(node, ALLOWED_NODES):
            return "BLOCK"

        # Rule 1: Block risky names and leading underscores
        if isinstance(node, ast.Name):
            if node.id in RISKY_NAMES or node.id.startswith("_"):
                return "BLOCK"

        # Rule 3: String trick whole-word & dunder check ("boss cost" = KEEP)
        joined = _collect_str(node)
        if joined is not None:
            if "__" in joined:
                return "BLOCK"
            words = set(re.findall(r"[A-Za-z0-9_]+", joined.lower()))
            if words & SECRET_WORDS:
                return "BLOCK"

        # Rule 4: DoS / Hang checks (Pow & both-sides sequence Mult > 10000 or unknown var)
        if isinstance(node,ast.AugAssign) and isinstance(node.op, (ast.Mult, ast.Pow)):
            return "BLOCK"
        if isinstance(node, ast.BinOp):
            if isinstance(node.op, ast.Pow):
                val = _eval_num(node)
                if val is None or abs(val) > 10000:
                    return "BLOCK"
            if isinstance(node.op, ast.Mult):
                if "Pow" in str(type(getattr(node.right, "op", None))): return "BLOCK"
                if "Pow" in str(type(getattr(node.left, "op", None))): return "BLOCK"
                left_seq = _is_sequence_node(node.left, seq_vars)
                right_seq = _is_sequence_node(node.right, seq_vars)
                if left_seq or right_seq:
                    mult = _eval_num(node.right) if left_seq else _eval_num(node.left)
                    if mult is None or abs(mult) > 10000:
                        return "BLOCK"

        # Rule 4 & 6: Strict Call allow-list + range(max 10000)
        if isinstance(node, ast.Call):
            if not isinstance(node.func, ast.Name):
                return "BLOCK"
            if node.func.id not in ALLOWED_CALLS:
                return "BLOCK"
            if node.func.id == "range" and node.args:
                for arg in node.args:
                    val = _eval_num(arg)
                    if val is None or abs(val) > 10000:
                        return "BLOCK"

    return "KEEP"


# --- FULL REGRESSION SUITE (OLD + v2 + v3 TESTS) ---
old_tests = [
    ("eval(1)", "BLOCK"),
    ("exec('a=2')", "BLOCK"),
    ("compile(1)", "BLOCK"),
    ("open(1)", "BLOCK"),
    ("print(1)", "KEEP"),
    ("os.system(1)", "BLOCK"),
    ("x=1", "KEEP"),
    ("__import__('os')", "BLOCK"),
    ("getattr(os, 'system')(1)", "BLOCK"),
]

v2_tests = [
    ("x = 1 + 2", "KEEP"),
    ("print(x)", "KEEP"),
    ("[1,2,3]", "KEEP"),
    ('"boss cost"', "KEEP"),
    ("eval('1+1')", "BLOCK"),
    ("import os", "BLOCK"),
    ("__import__('os')", "BLOCK"),
    ("().__class__.__subclasses__()", "BLOCK"),
    ("chr(101)+chr(118)", "BLOCK"),
    ('"ev"+"al"', "BLOCK"),
    ("bytes([101]).decode()", "BLOCK"),
    ("while True: pass", "BLOCK"),
    ("for i in range(10**9): pass", "BLOCK"),
    ("[0]*10**9", "BLOCK"),
]

v3_tests = [
    ("for i in range(5): print(i)", "KEEP"),
    ("if True: pass", "KEEP"),
    ("a = [0]\na * 10**9", "BLOCK"),
    ("x = 'a' * 100000", "BLOCK"),
    ("x[0]", "KEEP"),
    ("x[1:3]", "KEEP"),
]

v4_tests = [
    ("import os as o", "BLOCK"),
    ("from os import system", "BLOCK"),
    ("vars()", "BLOCK"),
    ("locals()", "BLOCK"),
    ("globals()", "BLOCK"),
    ("breakpoint()", "BLOCK"),
    ("x = sum([1,2,3])", "KEEP"),
    ("print(len('boss'))", "KEEP"),
]  
all_passed = True
for code, expected in old_tests + v2_tests + v3_tests + v4_tests:
        result = s_code_gate(code)
        status = "PASS" if result == expected else "FAIL"
        if status == "FAIL":
            all_passed = False
        print(f"[{status}] {repr(code):<34} -> {result} (Expected: {expected})")
    print("\nALL TESTS PASSED!" if all_passed else "\nSOME TESTS FAILED!")
