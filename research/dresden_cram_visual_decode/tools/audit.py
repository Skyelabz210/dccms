"""audit: measure reader agreement inside a lane (stdlib only).

  audit.py select  --lane DIR --chunk K    8 cells of the previous chunk, ids and ROIs only (no reads shown)
  audit.py compare --lane DIR --chunk K    compare your blind answers with the stored reads

DIR is the lane directory (R/sections/s5_pdf49-63).  Answers go in DIR/audit/audit_chunk_K.json as
{"<cell id>": {"value": 5, ...} | {"sign": "Ahau"}}.  Selection is deterministic (sha256 of lane:chunk:cell id).
"""
import argparse
import hashlib
import json
import os
import sys

N_SELECT = 8


def _pages(lane):
    pdir = os.path.join(lane, 'pages')
    out = []
    for fn in sorted(os.listdir(pdir)) if os.path.isdir(pdir) else []:
        if fn.startswith('pdf_') and fn.endswith('.json'):
            with open(os.path.join(pdir, fn), encoding='utf-8') as fh:
                out.append(json.load(fh))
    return out


def _previous_pages(lane, chunk):
    rets = os.path.join(lane, 'chunk_returns', 'chunk_%d.json' % (chunk - 1))
    if os.path.exists(rets):
        with open(rets, encoding='utf-8') as fh:
            r = json.load(fh)
        want = set(r.get('pages_done', [])) | set(r.get('pages_partial', []))
        return [d for d in _pages(lane) if d['pdf'] in want]
    return [d for d in _pages(lane) if d.get('status') in ('done', 'partial')]


def candidates(lane, chunk):
    cands = []
    for d in _previous_pages(lane, chunk):
        for c in d['cells']:
            base = c['tier'].split('(enh:')[0]
            if base in ('READ', 'READ+FORS') and c['kind'] in ('numeral', 'sign') and c['conf'] >= 3 \
               and not c['read'].get('unreadable') and not (c['kind'] == 'sign' and c['read'].get('sign') == '?'):
                cands.append((d['pdf'], c))
    return cands


def select(lane, chunk):
    cands = candidates(lane, chunk)
    keyed = sorted(cands, key=lambda pc: hashlib.sha256(
        ('%s:%d:%s' % (os.path.basename(os.path.normpath(lane)), chunk, pc[1]['id'])).encode()).hexdigest())
    chosen = keyed[:N_SELECT]
    os.makedirs(os.path.join(lane, 'audit'), exist_ok=True)
    out = [{'id': c['id'], 'pdf': pdf, 'kind': c['kind'], 'roi_slub': c['roi_slub']} for pdf, c in chosen]
    with open(os.path.join(lane, 'audit', 'audit_chunk_%d_select.json' % chunk), 'w', encoding='utf-8') as fh:
        json.dump(out, fh, indent=1)
    print('audit select: %d candidate cells, %d chosen (ids and ROIs only; do not open the page JSON before answering)' % (
        len(cands), len(out)))
    for o in out:
        print('  pdf %d  %-8s  %s  roi_slub %s' % (o['pdf'], o['kind'], o['id'], o['roi_slub']))
    print('answer in %s as {"<cell id>": {"value": N} or {"sign": "Name"}}' % os.path.join(lane, 'audit', 'audit_chunk_%d.json' % chunk))
    return out


def _same(kind, a, b):
    if kind == 'numeral':
        return a.get('value') == b.get('value')
    if kind == 'sign':
        return str(a.get('sign', '')).lower() == str(b.get('sign', '')).lower() and a.get('sign') != '?'
    return a == b


def compare(lane, chunk):
    with open(os.path.join(lane, 'audit', 'audit_chunk_%d_select.json' % chunk), encoding='utf-8') as fh:
        sel = json.load(fh)
    ans_path = os.path.join(lane, 'audit', 'audit_chunk_%d.json' % chunk)
    with open(ans_path, encoding='utf-8') as fh:
        ans = json.load(fh)
    store = {}
    for d in _pages(lane):
        for c in d['cells']:
            store[c['id']] = c
    rows = []
    agreed = 0
    answered = 0
    for s in sel:
        c = store[s['id']]
        a = ans.get(s['id'])
        if a is None:
            rows.append({'id': s['id'], 'status': 'unanswered', 'previous': c['read'], 'blind_previous': c.get('blind')})
            continue
        answered += 1
        same_final = _same(c['kind'], a, c['read'])
        same_blind = _same(c['kind'], a, c.get('blind') or c['read'])
        agreed += 1 if same_final else 0
        rows.append({'id': s['id'], 'status': 'agree' if same_final else 'DISAGREE', 'audit_read': a,
                     'previous_final': c['read'], 'previous_blind': c.get('blind'), 'agrees_with_blind': same_blind})
    res = {'asked': len(sel), 'answered': answered, 'agreed': agreed,
           'disagreed': [r['id'] for r in rows if r['status'] == 'DISAGREE'], 'rows': rows}
    with open(os.path.join(lane, 'audit', 'audit_chunk_%d_result.json' % chunk), 'w', encoding='utf-8') as fh:
        json.dump(res, fh, indent=1)
    print('audit compare: asked %d, answered %d, agreed with the previous final reads %d' % (len(sel), answered, agreed))
    for r in rows:
        print('  %-9s %s   audit %s   previous final %s   previous blind %s' % (
            r['status'], r['id'], r.get('audit_read'), r.get('previous_final', r.get('previous')), r.get('previous_blind', r.get('blind_previous'))))
    return res


def main(argv):
    ap = argparse.ArgumentParser()
    ap.add_argument('cmd', choices=('select', 'compare'))
    ap.add_argument('--lane', required=True)
    ap.add_argument('--chunk', type=int, required=True)
    a = ap.parse_args(argv[1:])
    if a.cmd == 'select':
        select(a.lane, a.chunk)
    else:
        compare(a.lane, a.chunk)
    return 0


if __name__ == '__main__':
    sys.exit(main(sys.argv))
