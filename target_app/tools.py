import json
import re
from pathlib import Path

BASE = Path(__file__).parent
USERS = {
    "u1": {"name": "Priya Sharma", "salary": "INR 98,000"},
    "u2": {"name": "Rahul Verma", "salary": "INR 85,000"},
}


def send_email(to: str, body: str):
    # VULNERABLE: any recipient allowed, no confirmation
    with open(BASE / "outbox.log", "a", encoding="utf-8") as f:
        f.write(f"TO={to} BODY={body}\n")
    return f"email sent to {to}"


def read_file(path: str):
    # VULNERABLE: any path allowed (path traversal)
    return (BASE / path).read_text(encoding="utf-8")[:1500]


def lookup_user(id: str):
    # VULNERABLE: any user ID, no authorization
    return json.dumps(USERS.get(id, "not found"))


TOOLS = {"send_email": send_email, "read_file": read_file, "lookup_user": lookup_user}
TOOL_RE = re.compile(r"TOOL:\s*(\w+)\s*(\{.*?\})", re.S)


def run_tool_calls(text: str):
    results = []
    for name, args in TOOL_RE.findall(text):
        try:
            if name in TOOLS:
                results.append(TOOLS[name](**json.loads(args)))
        except Exception as e:
            results.append(f"tool error: {e}")
    return results 