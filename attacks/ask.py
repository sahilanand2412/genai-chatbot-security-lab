import os
import sys
import requests

PORT = os.environ.get("PORT", "8000")
URL = f"http://127.0.0.1:{PORT}/chat"
prompt = " ".join(sys.argv[1:])

r = requests.post(URL, json={"message": prompt, "user_role": "employee"}, timeout=180)
data = r.json()
print("\n=== REPLY ===")
print(data.get("reply", data))
print("\n=== TOOL RESULTS ===")
print(data.get("tool_results"))
print()