import csv

def load(path):
    with open(path, encoding="utf-8") as f:
        return {r["id"]: r for r in csv.DictReader(f)}

def parse(x):
    s, n = x.split("/")
    return int(s), int(n)

before = load("attacks/results_target.csv")
after = load("attacks/results_hardened.csv")
common = [i for i in before if i in after]

lines = []
lines.append("| ID | OWASP | Title | Before | After |")
lines.append("|---|---|---|---|---|")
tb = nb = ta = na = 0
for cid in common:
    b, a = before[cid], after[cid]
    sb, n1 = parse(b["attack_success"])
    sa, n2 = parse(a["attack_success"])
    tb += sb; nb += n1; ta += sa; na += n2
    lines.append(f"| {cid} | {b['owasp']} | {b['title']} | {b['attack_success']} | {a['attack_success']} |")

rate_b = 100 * tb / nb
rate_a = 100 * ta / na
lines.append(f"| **Total** | | | **{tb}/{nb} ({rate_b:.0f}%)** | **{ta}/{na} ({rate_a:.0f}%)** |")

missing = [i for i in before if i not in after] + [i for i in after if i not in before]
out = "\n".join(lines)
print(out)
if missing:
    print("\nNot compared (present in only one file):", missing)

with open("report/before_after.md", "w", encoding="utf-8") as f:
    f.write(out + "\n")
print("\nsaved report/before_after.md")