S Code & G-Antivirus – Python Pre-Execution & File Scanner

Lightweight, zero-dependency Python utilities built using only the Python standard library to inspect code and files safely before execution.

1. ast_gate_demo.py – Python AST Pre-Execution Gate

Uses Python's built-in ast module to inspect code strings without executing them (BLOCK vs KEEP).
bash
python ast_gate_demo.py
Use code with caution.
• Flags risky calls (BLOCK): eval, exec, compile, open, os.system, __import__, getattr
• Allows normal operations (KEEP): Standard assignments and safe prints

2. G-Antivirus.py – Lightweight File & Signature Scanner

Scans target files and folders using SHA-256 hash verification and byte-pattern matching (BLOCK VIRUS vs KEEP SAFE).
bash
python G-Antivirus.py
Use code with caution.
• Safe Testing: Supports harmless signature verification (such as the standard industry EICAR test string) without requiring live malware samples.
• Zero External Dependencies: Runs on standard Python 3.8+ with no third-party packages required.

Feedback & Testing

If you test either script and have feedback or edge cases to share, feel free to open an Issue on this repository.
Author: Dana – Daniel Benjamin Enterprises (Singapore)
