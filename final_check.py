"""Final check before a commit: build, check, and landmark/40464 sanity per language."""
import glob, json, os, subprocess, sys

os.chdir(os.path.dirname(os.path.abspath(__file__)))
bad = []

for cmd in (["build.py"], ["check.py"]):
    r = subprocess.run([sys.executable, "-X", "utf8"] + cmd, capture_output=True, text=True, encoding="utf-8")
    last = (r.stdout.strip().splitlines() or [""])[-1]
    print(cmd[0], "->", last)
    if r.returncode or (cmd[0] == "check.py" and not last.startswith("0 problem")):
        bad.append(cmd[0] + " failed")

for f in sorted(glob.glob("content/*/landmarks.md")):
    lang = f.replace("\\", "/").split("/")[-2]
    L = open(f, encoding="utf-8").read().split("\n")
    for i in (24, 27, 28):
        if "60 %" not in L[i] or "20 %" not in L[i]:
            bad.append(f"{lang} landmarks line {i + 1}: -60 % / -20 % missing")
        if "))" in L[i] or "ï¼‰ï¼‰" in L[i]:
            bad.append(f"{lang} landmarks line {i + 1}: double parenthesis")
    if "60 %" not in L[9] or "60 %" not in L[91]:
        bad.append(f"{lang} landmarks summary: -60 % missing")

for f in sorted(glob.glob("content/*/*.md")):
    s = open(f, encoding="utf-8").read()
    if "game: 40444" in s:
        bad.append(f"{f}: still game: 40444")
    if "\ufffd" in s:
        bad.append(f"{f}: broken character")

d = json.load(open("data/builds.json", encoding="utf-8"))
left = [i for i, x in enumerate(d["notes"]) if x["triage"]["status"] in ("new", "todo")]
if left:
    bad.append(f"builds.json: notes not done {left}")
ingame = [i for i, x in enumerate(d["notes"]) if x["triage"]["status"] != "done" and "in game" in x["triage"].get("why", "")]
if ingame:
    bad.append(f"builds.json: 'in game' wording in notes {ingame}")

print("\n".join(bad) if bad else "ALL OK - ready to commit")
sys.exit(1 if bad else 0)
