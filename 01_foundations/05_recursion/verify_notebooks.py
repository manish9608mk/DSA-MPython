"""Execute every Recursion notebook's code cells (standard library only)."""
import json
from pathlib import Path
import sys

if not __debug__:
    raise RuntimeError("Run without -O so assertions remain enabled")

root = Path(__file__).resolve().parent
paths = sorted(root.rglob("*.ipynb"))
if not paths:
    raise RuntimeError("No notebooks found")
total = 0
for path in paths:
    namespace = {"__name__": "__main__"}
    notebook = json.loads(path.read_text(encoding="utf-8"))
    for i, cell in enumerate(notebook["cells"], 1):
        if cell["cell_type"] != "code":
            continue
        try:
            exec(compile("".join(cell["source"]), f"{path}:cell{i}", "exec"), namespace)
        except Exception:
            print(f"FAIL: {path.relative_to(root)} cell {i}", file=sys.stderr)
            raise
        total += 1
    print("PASS:", path.relative_to(root))
print(f"PASS: {len(paths)} notebooks, {total} code cells")
