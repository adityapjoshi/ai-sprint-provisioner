import json
from pathlib import Path

data=json.loads(Path("data/sprint01.json").read_text(encoding="utf-8"))
assert len(data["stories"])==10
assert all(len(s["tasks"])==5 for s in data["stories"])
print("Sprint file validation passed.")
