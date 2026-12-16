"""Scan tracked files for things that look personal before you push.

Add your own words to WATCH (your name, city, employers, phone digits).
"""
import re, subprocess, sys

WATCH = []  # e.g. ["Your Name", "Your City", "your@email.com"]
PATTERNS = [r"[\w.+-]+@[\w-]+\.[\w.]+", r"\+?\d[\d\s-]{8,}\d", r"linkedin\.com/in/[\w-]+"]
ALLOWED = {"you@example.com"}

files = subprocess.run(["git", "ls-files"], capture_output=True, text=True).stdout.split()
bad = 0
for f in files:
    try:
        text = open(f, encoding="utf-8").read()
    except Exception:
        continue
    for w in WATCH:
        if w and w.lower() in text.lower():
            print(f"{f}: contains '{w}'"); bad += 1
    for pat in PATTERNS:
        for m in re.findall(pat, text):
            if m not in ALLOWED and "0000" not in m:
                print(f"{f}: looks personal: {m}"); bad += 1
print("OK, nothing found" if not bad else f"{bad} possible leaks, fix before pushing")
sys.exit(1 if bad else 0)
