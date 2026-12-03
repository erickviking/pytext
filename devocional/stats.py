#!/usr/bin/env python3
"""stats.py N1 N2 -> contagens dos Blocos B/D das semanas N1..N2"""
import sys, re, collections as C
a, b = int(sys.argv[1]), int(sys.argv[2])
reg, mov, dom, lab = C.Counter(), C.Counter(), C.Counter(), C.Counter()
seq = []
for n in range(a, b + 1):
    import glob
    for f in glob.glob(f'semanas/semana-{n:02d}*.md'):
        s = open(f).read()
        for m in re.finditer(r'\*\*Bloco B\*\*\s*\n\s*\n(.+)', s):
            c = [x.strip() for x in m.group(1).split(' | ')]
            if len(c) < 18: print('CAMPOS?', f, len(c)); continue
            reg[c[6]] += 1; seq.append((int(c[0]), c[6]))
            if c[16] != 'não se aplica': mov[c[16]] += 1
            if c[17] != 'não se aplica': dom[c[17]] += 1
        for m in re.finditer(r'^([A-Z]+):', s, flags=re.M): lab[m.group(1)] += 1
seq.sort()
cc = sum(1 for i in range(1, len(seq)) if seq[i][1] == seq[i-1][1] == 'confronto')
print('REGISTROS', len(seq), dict(reg.most_common())); print('confronto seguidos:', cc)
print('MOVIMENTOS', dict(mov.most_common())); print('DOMINIOS', dict(dom.most_common())); print('ROTULOS', dict(lab))
