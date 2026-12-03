#!/usr/bin/env python3
"""Uso: bib.py LIVRO CAP [V1 [V2]]  -> imprime versiculos da BLIVRE (ebible.org/porbr2018)."""
import sys, os, re, html, subprocess
C = os.path.join(os.path.dirname(os.path.abspath(__file__)), '.cache')
def chap(book, ch):
    pad = 3 if book == 'PSA' else 2
    name = f"{book}{int(ch):0{pad}d}"
    p = os.path.join(C, name + '.txt')
    if not os.path.exists(p):
        raw = subprocess.run(['curl','-sSf',f"https://ebible.org/porbr2018/{name}.htm"],capture_output=True,check=True).stdout.decode('utf-8')
        t = re.sub(r'<a[^>]*class="notemark".*?</a>', '', raw, flags=re.S)
        t = re.sub(r'<div class="footnote".*', '', t, flags=re.S)
        t = re.sub(r'<span class="popup".*?</span>', '', t, flags=re.S)
        t = re.sub(r'<span class="verse"[^>]*>(\d+)&#160;</span>', r'\n\1 ', t)
        t = re.sub(r'<[^>]+>', '', t); t = html.unescape(t); t = re.sub(r'[ \t]+', ' ', t)
        t = re.sub(r'\n\s*\n+', '\n', t)
        open(p, 'w').write(t)
    vs = {}
    for line in open(p):
        m = re.match(r'(\d+) (.*)', line.strip())
        if m and len(m.group(2)) > 15 and int(m.group(1)) not in vs: vs[int(m.group(1))] = m.group(2).strip()
    return vs
b, ch = sys.argv[1], sys.argv[2]
vs = chap(b, ch)
a = int(sys.argv[3]) if len(sys.argv) > 3 else min(vs)
z = int(sys.argv[4]) if len(sys.argv) > 4 else (a if len(sys.argv) > 3 else max(vs))
for i in range(a, z + 1):
    if i in vs: print(f"{i} {vs[i]}")
