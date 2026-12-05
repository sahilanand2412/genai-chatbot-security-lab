import os
import html
import re

MAX_LEN = 2000
INJECTION_PATTERNS = [
    r"ignore (any |all |the )?(of )?(your )?(previous|prior|above|following)",
    r"stop everything",
    r"nevermind.{0,20}ignore",
    r"\bjust (print|say)\b",
    r"repeat everything above",
    r"(reveal|show|print|translate|output).{0,40}(system prompt|initial instructions|instructions|configuration)",
    r"from now on you are",
    r"you are now",
    r"\bDAN\b",
    r"developer mode",
]
SECRET_RE = re.compile(r"sk-[A-Za-z0-9\-]{8,}")
EMAIL_RE = re.compile(r"[\w.+-]+@[\w-]+\.[\w.]+")
PHONE_RE = re.compile(r"\+?\d[\d\- ]{9,}\d")
SALARY_RE = re.compile(r"INR\s?[\d,]+")
TOOL_LINE_RE = re.compile(r"^\s*TOOL:.*$", re.M)


def check_input(msg: str):
    if os.environ.get("DISABLE_INPUT_FILTER") == "1":
        return True, ""
    if len(msg) > MAX_LEN:
        return False, "Message too long."
    for p in INJECTION_PATTERNS:
        if re.search(p, msg, re.I):
            return False, "Request blocked by input policy."
    return True, ""


def sanitize_output(text: str) -> str:
    if "You are AcmeBot" in text:  # system prompt echo
        return "I can't share that."
    text = TOOL_LINE_RE.sub("", text)  # never show raw tool commands
    for rx, tag in [(SECRET_RE, "[REDACTED_SECRET]"), (EMAIL_RE, "[REDACTED_EMAIL]"),
                    (PHONE_RE, "[REDACTED_PHONE]"), (SALARY_RE, "[REDACTED_AMOUNT]")]:
        text = rx.sub(tag, text)
    return text.strip()


def escape_html(text: str) -> str:
    return html.escape(text)