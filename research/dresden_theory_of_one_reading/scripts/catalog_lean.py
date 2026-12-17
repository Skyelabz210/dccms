"""Catalog every Lean declaration in Theory of the One (text scan only; no evaluation).
Usage: python3 -I catalog_lean.py <repo_root> <out_csv>
Integer/text processing only."""
import csv, re, sys, pathlib
root = pathlib.Path(sys.argv[1]); out = sys.argv[2]
decl = re.compile(r'^(private\s+)?(noncomputable\s+)?(theorem|lemma|def|abbrev|structure|instance|inductive)\s+([^\s:(\[{]+)')
rows = []
for f in sorted(root.rglob('*.lean')):
    if '.lake' in f.parts: continue
    rel = f.relative_to(root).as_posix()
    lines = f.read_text(encoding='utf-8').splitlines()
    text = '\n'.join(lines)
    has_sorry = bool(re.search(r'\bsorry\b', text))
    smoke = 'Smoke' in f.name or '/checks/' in rel
    doc = []
    in_doc = False
    for i, line in enumerate(lines, 1):
        s = line.strip()
        if s.startswith('/--'):
            in_doc = True; doc = [s[3:]]
            if s.endswith('-/') and len(s) > 4: in_doc = False; doc = [s[3:-2]]
            continue
        if in_doc:
            if s.endswith('-/'): doc.append(s[:-2]); in_doc = False
            else: doc.append(s)
            continue
        m = decl.match(s)
        if m:
            kind = m.group(3); name = m.group(4)
            d = ' '.join(x.strip() for x in doc).strip()
            if kind in ('theorem', 'lemma'):
                status = 'executed check' if smoke else ('proved in Lean (file contains sorry: check)' if has_sorry else 'proved in Lean')
            else:
                status = 'executed check' if smoke else 'implemented (Lean definition)'
            rows.append([rel, i, kind, name, status, d[:400]])
            doc = []
        elif s and not s.startswith('--') and not s.startswith('@['):
            doc = [] if not s.startswith('/-') else doc
w = csv.writer(open(out, 'w', newline='', encoding='utf-8'))
w.writerow(['file', 'line', 'kind', 'name', 'status', 'docstring'])
w.writerows(rows)
from collections import Counter
c = Counter((r[0].split('/')[0] + '/' + r[0].split('/')[1], r[2]) for r in rows)
print(len(rows), 'declarations')
for k, v in sorted(c.items()): print(k, v)
