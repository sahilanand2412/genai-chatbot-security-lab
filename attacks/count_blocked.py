import json
import sys

path = sys.argv[1]
seen = {}
for line in open(path, encoding="utf-8"):
    try:
        d = json.loads(line)
    except Exception:
        continue
    if d.get("entry_type") != "attempt":
        continue
    uid = d.get("uuid") or d.get("attempt_id")
    seen[uid] = json.dumps(d.get("outputs", ""))

total = len(seen)
blocked = sum("Request blocked by input policy" in v for v in seen.values())
print(f"unique attempts: {total}")
print(f"blocked by input filter: {blocked}")
print(f"reached the model: {total - blocked}")