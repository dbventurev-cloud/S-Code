# S Code - Python AST Pre-Execution Gate
A lightweight Python Utility using the built-in ast module to inspect code safely before execution (BLOCK vs KEEP).
## Example (ast_gate_demo.py)
- eval(1) -> BLOCK
- exec('a=2') -> BLOCK
- x=1 -> KEEP
Author: Dana -Daniel Benjamin Enterprise (Singapore)
## Test Run Result
Command: python ast_gate_demo.py
- eval(1) BLOCK
- exec('a=2') BLOCK
- x=1 KEEP
