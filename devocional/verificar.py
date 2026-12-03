#!/usr/bin/env python3
"""verificar.py ARQ... -> confere cada versículo das LEITURAS e VERSÍCULOS RETOMADOS contra a BLIVRE (bib.py)."""
import sys, re, subprocess, os
B = {'Gênesis':'GEN','Êxodo':'EXO','Levítico':'LEV','Números':'NUM','Deuteronômio':'DEU','Josué':'JOS','Juízes':'JDG','Rute':'RUT','1 Samuel':'1SA','2 Samuel':'2SA','1 Reis':'1KI','2 Reis':'2KI','Neemias':'NEH','Ester':'EST','Jó':'JOB','Salmo':'PSA','Salmos':'PSA','Provérbios':'PRO','Eclesiastes':'ECC','Isaías':'ISA','Jeremias':'JER','Lamentações':'LAM','Ezequiel':'EZK','Daniel':'DAN','Oseias':'HOS','Jonas':'JON','Miqueias':'MIC','Miquéias':'MIC','Habacuque':'HAB','Ageu':'HAG','Zacarias':'ZEC','Mateus':'MAT','Marcos':'MRK','Lucas':'LUK','João':'JHN','Atos':'ACT','Romanos':'ROM','1 Coríntios':'1CO','2 Coríntios':'2CO','Gálatas':'GAL','Efésios':'EPH','Filipenses':'PHP','Colossenses':'COL','1 Tessalonicenses':'1TH','2 Timóteo':'2TI','Hebreus':'HEB','Tiago':'JAS','1 Pedro':'1PE','1 João':'1JN','Apocalipse':'REV','Cântico dos Cânticos':'SNG'}
names = sorted(B, key=len, reverse=True)
D = os.path.dirname(os.path.abspath(__file__)); cache = {}
def verse(code, ch, v):
    k = (code, ch)
    if k not in cache:
        out = subprocess.run(['python3', os.path.join(D, 'bib.py'), code, str(ch)], capture_output=True, text=True).stdout
        cache[k] = {int(m.group(1)): m.group(2) for m in (re.match(r'(\d+) (.*)', l) for l in out.splitlines()) if m}
    return cache[k].get(v)
def norm(t): return re.sub(r'\s+', ' ', t.replace('“','"').replace('”','"').replace('‘',"'").replace('’',"'")).strip()
def book_of(line):
    for n in names:
        m = re.search(re.escape(n) + r' (\d+)(?::|\b)', line)
        if m: return B[n], int(m.group(1))
    return None
bad = 0
for f in sys.argv[1:]:
    cur = None; on = False; day = '?'
    for line in open(f):
        line = line.rstrip('\n')
        m = re.match(r'\*\*Semana \d+ · Dia (\d+)', line)
        if m: day = m.group(1)
        if line.startswith('LEITURA ·') or line.startswith('VERSÍCULO RETOMADO ·'):
            on = True; cur = book_of(line); continue
        if line.startswith('ÂNCORA') or line.startswith('**Bloco') or line.startswith('TRÊS PERGUNTAS') or (on and line and not re.match(r'(\d+:)?\d+ ', line) and not book_of(line)):
            if on and line and not line.startswith(('ÂNCORA','**Bloco','TRÊS')) and not re.match(r'^\d', line):
                on = False
            if line.startswith(('ÂNCORA','**Bloco','TRÊS')): on = False
            continue
        if not on or not line: continue
        bl = book_of(line)
        if bl and re.fullmatch(r'(\d )?[^\d]+ \d+', line): cur = bl; continue
        m = re.match(r'(?:(\d+):)?(\d+) (.*)', line)
        if m and cur:
            ch = int(m.group(1)) if m.group(1) else cur[1]
            ref = verse(cur[0], ch, int(m.group(2)))
            if ref is None or norm(ref) != norm(m.group(3)):
                bad += 1
                print(f'{os.path.basename(f)} D{day} {cur[0]} {ch}:{m.group(2)}\n  LIVRO: {m.group(3)[:150]}\n  BLIVRE: {(ref or "AUSENTE")[:150]}')
print('divergências:', bad)
