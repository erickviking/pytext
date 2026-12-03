#!/usr/bin/env python3
"""upd.py JSON  -> atualiza estado.md. chaves: janela, bloco, registros, costuras, chaves(+), acoes(+), textos(+), reservas(+), progresso"""
import re, sys, json
d = json.loads(open(sys.argv[1]).read())
p = 'estado.md'; s = open(p).read()
def sec(name, new):
    global s
    s = re.sub(r'(## ' + re.escape(name) + r'[^\n]*\n)(.*?)(?=\n## |\Z)', lambda m: m.group(1) + new + '\n', s, flags=re.S)
def add(name, extra):
    global s
    s = re.sub(r'(## ' + re.escape(name) + r'[^\n]*\n)(.*?)(?=\n## |\Z)', lambda m: m.group(1) + m.group(2).rstrip('\n') + '\n' + extra + '\n', s, flags=re.S)
if 'janela' in d: sec('Janela de movimentos', d['janela'])
if 'bloco' in d: sec('Contagem de movimentos no bloco corrente', d['bloco'])
if 'registros' in d: sec('Registros', d['registros'])
if 'costuras' in d: sec('Retomada nomeada', d['costuras'])
for k, n in [('chaves', 'Chaves já usadas'), ('acoes', 'Ações já pedidas'), ('textos', 'Textos já usados'), ('reservas', 'Reservas GUARDADAS')]:
    if k in d: add(n, d[k])
if 'progresso' in d: sec('Progresso', d['progresso'])
open(p, 'w').write(s)
