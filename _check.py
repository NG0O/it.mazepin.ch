"""Prüft, ob jeder Link auf eine Datei zeigt und jedes Dokument verlinkt ist: python3 _check.py"""
import html, re, subprocess, sys
from unicodedata import normalize

nfc = lambda s: normalize("NFC", s)
tracked = subprocess.check_output(["git", "ls-files", "-z"], text=True).split("\0")
files = {nfc(f) for f in tracked if f.startswith(("Modul/", "ABU/", "WIR/")) or nfc(f).startswith("ÜK/")}
page = open("index.html", encoding="utf-8").read()
links = {nfc(html.unescape(u))[1:] for u in re.findall(r'href="(/[^"]+/[^"]+)"', page)}

for f in sorted(links - files): print("Kaputter Link:", f)
for f in sorted(files - links): print("Nicht verlinkt:", f)
if links != files: sys.exit(1)
print(f"OK: {len(files)} Dokumente, alle verlinkt")
