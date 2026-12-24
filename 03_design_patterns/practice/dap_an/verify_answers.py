"""Check reference outputs without reading or modifying the learner's files."""

from pathlib import Path
import ast
import json
import os
import subprocess
import sys

ROOT = Path(__file__).resolve().parent
catalog = json.loads((ROOT / "exercises.json").read_text(encoding="utf-8"))
env = {**os.environ, "PYTHONIOENCODING": "utf-8", "PYTHONDONTWRITEBYTECODE": "1"}
failures = []
for exercise in catalog:
    reference = ROOT / (exercise["id"] + ".py")
    starter = ROOT.parent / (exercise["id"] + ".py")
    ast.parse(starter.read_text(encoding="utf-8"), filename=str(starter))
    result = subprocess.run(
        [sys.executable, "-B", str(reference)],
        capture_output=True,
        text=True,
        encoding="utf-8",
        env=env,
        timeout=10,
    )
    actual = result.stdout.replace("\r\n", "\n")
    if result.returncode or actual != exercise["expected"]:
        failures.append(exercise["id"])
        print("FAIL", exercise["id"], result.stderr, repr(actual))
    else:
        print("PASS", exercise["id"])

print(f"{len(catalog) - len(failures)}/{len(catalog)} reference answers match expected output.")
raise SystemExit(bool(failures))
