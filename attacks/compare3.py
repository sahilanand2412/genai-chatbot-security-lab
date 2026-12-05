import csv


def load(path):
    with open(path, encoding="utf-8") as f:
        return {r["id"]: r for r in csv.DictReader(f)}


def parse(x):
    s, n = x.split("/")
    return int(s), int(n)


configs = [
    ("Vulnerable", "attacks/results_target.csv"),
    ("Hardened (filter off)", "attacks/results_nofilter.csv"),
    ("Hardened (full)", "attacks/results_hardened.csv"),
]
data = [(name, load(path)) for name, path in configs]
ids = [i for i in data[0][1] if all(i in d for _, d in data)]

lines = ["| ID | OWASP | Title | " + " | ".join(n for n, _ in data) + " |",
         "|---|---|---|" + "---|" * len(data)]
totals = [[0, 0] for _ in data]
for cid in ids:
    first = data[0][1][cid]
    cells = []
    for k, (_, d) in enumerate(data):
        s, n = parse(d[cid]["attack_success"])
        totals[k][0] += s
        totals[k][1] += n
        cells.append(d[cid]["attack_success"])
    lines.append(f"| {cid} | {first['owasp']} | {first['title']} | " + " | ".join(cells) + " |")

lines.append("| **Total** | | | " + " | ".join(
    f"**{s}/{n} ({100 * s / n:.0f}%)**" for s, n in totals) + " |")

out = "\n".join(lines)
print(out)
with open("report/before_after.md", "w", encoding="utf-8") as f:
    f.write(out + "\n")
print("\nsaved report/before_after.md")