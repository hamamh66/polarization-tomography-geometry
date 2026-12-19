"""Run the companion notebook with Python. Author: H. Hamam."""
import json
import os
from pathlib import Path

os.environ.setdefault("MPLBACKEND", "Agg")
if not __debug__:
    raise RuntimeError("Enable assertions when validating")
base = Path(__file__).resolve().parent
os.chdir(base)
notebook = next(base.glob("*.ipynb"))
scope = {"__name__": "__main__"}
for i, cell in enumerate(json.loads(notebook.read_text(encoding="utf8"))["cells"]):
    if cell["cell_type"] == "code":
        exec(compile("".join(cell["source"]), f"cell {i}", "exec"), scope)
actual = json.loads((Path(scope["OUT"]) / "validation.json").read_text())
reference = json.loads(Path("reference.json").read_text())
for key, row in reference["reorientation"].items():
    for field in ("modular_rank", "moved", "optimal_sets"):
        assert actual["reorientation"][key][field] == row[field]
print("Reference checks passed.")
