"""Best One Line of Python (make.fun entry).

Writes a single line of Python to /output/entry.txt. The line itself is a
complete, runnable program: it computes pi from scratch with the
Bailey-Borwein-Plouffe spigot formula -- no imports, no math module, just
one sum that converges to 3.14159265358979...

Before writing, main.py verifies the line it ships: it must compile, be
exactly one line, stay inside the gate (1-500 chars), and when executed it
must print a value within 1e-12 of math.pi.
"""

import io
import math
import os
from contextlib import redirect_stdout

ENTRY = "print(sum(1/16**k*(4/(8*k+1)-2/(8*k+4)-1/(8*k+5)-1/(8*k+6)) for k in range(10)))"

# --- validate the one-liner before shipping it ---
assert "\n" not in ENTRY, "entry must be a single line"
assert 1 <= len(ENTRY) <= 500, "entry length outside the 1-500 char gate"
compile(ENTRY, "<entry>", "exec")  # must be legal Python as written
buf = io.StringIO()
with redirect_stdout(buf):
    exec(ENTRY, {})
assert abs(float(buf.getvalue().strip()) - math.pi) < 1e-12, "entry does not compute pi"

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(ENTRY + "\n")
os.chmod("/output/entry.txt", 0o644)
