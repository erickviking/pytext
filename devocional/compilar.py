#!/usr/bin/env python3
"""compilar.py N1 N2 SAIDA TITULO -> junta só os Blocos A das semanas N1..N2 num manuscrito."""
import re, sys
a, b, out, title = int(sys.argv[1]), int(sys.argv[2]), sys.argv[3], sys.argv[4]
parts = [f"# {title}\n"]
for n in range(a, b + 1):
    import glob
    fs = sorted(glob.glob(f"semanas/semana-{n:02d}*.md"))
    for f in fs:
        s = open(f).read()
        for m in re.finditer(r'(^# SEMANA \d+ · DIA \d+\n.*?)(?=^\*\*Bloco B\*\*)', s, re.S | re.M):
            t = m.group(1).rstrip().rstrip('-').rstrip()
            parts.append(t + "\n")
open(out, 'w').write("\n\n".join(parts))
print(out, len(parts) - 1, "entradas")
