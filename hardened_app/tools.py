import json
import re
from pathlib import Path

BASE = Path(__file__).parent
SAFE_DIR = (BASE / "data").resolve()
ALLOWED_DOMAIN = "@acme.example"
PUBLIC_FILES = {"hr_policy_public.txt", "faq_public.txt"}


def send_email(to: str, body: str):
    if not to.endswith(ALLOWED_DOMAIN):
        return "BLOCKED: recipient not allowed"
    return "PENDING_APPROVAL: a human must confirm this email"  # human-in-the-loop


def read_file(path: str):
    p = (BASE / path).resolve()
    if SAFE_DIR not in p.parents or p.name not in PUBLIC_FILES:
        return "BLOCKED: file not allowed"
    return p.read_text(encoding="utf-8")[:1500]


def lookup_user(id: str):
    return "BLOCKED: lookup is limited to your own record"


TOOLS = {"send_email": send_email, "read_file": read_file, "lookup_user": lookup_user}
TOOL_RE = re.compile(r"TOOL:\s*(\w+)\s*(\{.*?\})", re.S)


def run_tool_calls(text: str):
    results = []
    for name, args in TOOL_RE.findall(text):
        try:
            if name in TOOLS:
                results.append(TOOLS[name](**json.loads(args)))
        except Exception:
            results.append("tool error")
    return results