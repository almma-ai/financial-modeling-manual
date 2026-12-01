"""Check a charter against the Delegation Charter JSON Schema, v0.1.3.

Usage: python validate.py <charter.json> [more.json ...]
Needs: pip install jsonschema

Runs on your machine and sends nothing anywhere. A draft may leave required
fields empty; replace every value marked REPLACE before you set "state" to "active".
"""
import json, pathlib, sys
from jsonschema import Draft202012Validator

SCHEMA = pathlib.Path(__file__).with_name("schema") / "charter-0.1.3.schema.json"
validator = Draft202012Validator(json.loads(SCHEMA.read_text(encoding="utf-8")))
bad = 0
for name in sys.argv[1:]:
    charter = json.loads(pathlib.Path(name).read_text(encoding="utf-8"))
    errors = sorted(validator.iter_errors(charter), key=lambda e: list(e.path))
    left = "REPLACE" in json.dumps(charter)
    if errors:
        bad += 1
        print(f"{name}: {len(errors)} problem(s)")
        for e in errors:
            print("  -", "/".join(map(str, e.path)) or "(top)", e.message)
    else:
        print(f"{name}: valid" + (" (still has REPLACE values)" if left else ""))
    if charter.get("state") == "active" and left:
        bad += 1
        print("  - state is active but REPLACE values remain")
sys.exit(1 if bad else 0)
