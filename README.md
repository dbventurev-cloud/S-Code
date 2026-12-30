S Code & G-Antivirus – Python Pre-Execution & File Scanner

Lightweight, zero-dependency Python utilities built using only the Python standard library to inspect code and filenames safely before execution.

1. ast_gate_demo.py – Python AST Pre-Execution Gate (v3)

Uses a strict defense-in-depth AST allow-list (ast.parse + ast.walk) to inspect code strings safely without executing them (BLOCK vs KEEP).
bash
python ast_gate_demo.py
Use code with caution.

Security Rules Enforced

• Strict Allow-List Only: Permits safe expressions, math/logic ops, If, For, Pass, Subscript/Slice (x[0], x[1:3]), and 14 safe built-ins (print, len, range, int, float, str, list, dict, set, tuple, abs, min, max, sum).
• Attribute & Introspection Block: Blocks all attribute access (ast.Attribute), import statements, dunder names (__builtins__, __import__), and reflection helpers (getattr, chr, bytes, eval, exec, compile).
• String Obfuscation Detection: Reconstructs joined strings (e.g., "ev"+"al" -> BLOCK) using whole-word matching so normal phrases like "boss cost" pass as KEEP.
• DoS & Hang Protection: Blocks while loops, caps range() and sequence repetition (*10**9, a*10**9, 'a'*100000) at 10,000, and enforces <= 5,000 characters and <= 500 AST nodes.

2. G-Antivirus.py – Lightweight Filename & Threat Keyword Scanner

Prompts for a filename and checks it against known threat and ransomware indicators (WARNING! Dangerous! vs File is SAFE).
bash
python G-Antivirus.py
Use code with caution.
Example Test Inputs:
• Type trojan_sample.exe -> outputs WARNING! Dangerous! trojan
• Type invoice_2026.pdf -> outputs File is SAFE

Feedback & Testing

If you test either script and have feedback or edge cases to share, feel free to open an Issue on this repository.
Author: Dana – Daniel Benjamin Enterprises (Singapore)
## Big Virus Fake Test - ast_gate_all.py v2

Safe test only. Fake virus code as text, never executed. Gate scans and holds at Door 3.

- subprocess.run('calc') -> DOOR 3 HOLDING
- socket.socket().connect(('1.2.3.4',4444)) -> DOOR 3 HOLDING
- base64.b64decode('aGVsbG8=') -> DOOR 3 HOLDING
- shutil.rmtree('C:/test') -> DOOR 3 HOLDING

Result: 4/4 blocked.
## Hidden Hole Test - Patched

- __import__('os') -> DOOR 3 HOLDING
- getattr(os,'system') -> DOOR 3 HOLDING
- compile('1+1','x','eval') -> DOOR 3 HOLDING

Result: 3/3 blocked.

## Boss Level Test - Patched

- subclass chain -> DOOR 3 HOLDING
- importlib.import_module -> DOOR 3 HOLDING
- bytes decode -> DOOR 3 HOLDING

Result: 16/16 dangerous blocked.

## Normal Code Test

- print(1+1) -> DOOR 2 PYTHON HELPER
- sum, upper, loop -> DOOR 2 PYTHON HELPER

Result: 4/4 normal passed. No false alarm.

## Final Boss 21-28 - Patched

- codecs, pickle, marshal -> DOOR 3 HOLDING
- pathlib, socket, urllib, shutil -> DOOR 3 HOLDING

Result: 28/28 dangerous blocked.

## 3 Door Full Test- ast_gate_all.py

- DOOR 1 JAVASCRIPT HELPER - normal OK
- DOOR 2 PYTHON HELPER - normal OK
- DOOR 3 HOLDING - danger blocked

Result: Test 1-28 ALL PASS. BBC and Intel
## 4 Normal Code Test 47-56
- Normal Python code KEEP, no false block
Result: Test 47-56 ALL PASS. Total 56/56. BBC and Intel

## 4 Bypass and DoS Test 29-46
- Bypass trick BLOCK, hang DoS BLOCK
Result: Test 29-46 ALL PASS. Total 46/46. BBC and Intel

## 5 Final 3 Door Test 57-66
- JS normal Door 1, Python normal Door 2, danger Door 3
- Empty and broken code no crash
Result: Test 1-66 ALL PASS. BBC and Intel
