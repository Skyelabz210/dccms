#!/usr/bin/env python3
"""lane_state.py - what is done and what remains in the decode relays (orchestration helper; stdlib only).

Reads R/briefs/plan.json and the lane directories under R/sections.  A page is 'done' when
sections/<lane dir>/pages/pdf_NN.json has status 'done' AND pdf_NN.md exists; otherwise its state is one of
none, survey, read, partial, done_no_md.  A chunk is done when all its pages are done.

  python3 -I lane_state.py plan   [--only S1,S2] [--root R]   JSON for the workflow: lanes -> chunks with pages,
                                                              todo (pages not done), page_states, audit_done
  python3 -I lane_state.py status [--only S1,S2] [--root R]   one line per lane and chunk
"""
import argparse
import json
import os
import sys

DEFAULT_R = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))


def load_plan(root):
    with open(os.path.join(root, 'briefs', 'plan.json'), encoding='utf-8') as fh:
        return json.load(fh)['lanes']


def page_state(lane_dir, pdf):
    jpath = os.path.join(lane_dir, 'pages', 'pdf_%02d.json' % pdf)
    mpath = os.path.join(lane_dir, 'pages', 'pdf_%02d.md' % pdf)
    if not os.path.exists(jpath):
        return 'none'
    try:
        with open(jpath, encoding='utf-8') as fh:
            st = json.load(fh).get('status')
    except (OSError, ValueError):
        return 'survey'
    if st == 'done':
        return 'done' if os.path.exists(mpath) else 'done_no_md'
    return st if st in ('survey', 'read', 'partial') else 'survey'


def lane_state(root, lane):
    lane_dir = os.path.join(root, 'sections', lane['dir'])
    chunks = []
    for k, pages in enumerate(lane['chunks'], 1):
        states = {str(p): page_state(lane_dir, p) for p in pages}
        todo = [p for p in pages if states[str(p)] != 'done']
        audit_done = k == 1 or os.path.exists(os.path.join(lane_dir, 'audit', 'audit_chunk_%d_result.json' % k))
        returned = sorted(f for f in (os.listdir(os.path.join(lane_dir, 'chunk_returns'))
                                      if os.path.isdir(os.path.join(lane_dir, 'chunk_returns')) else [])
                          if f.startswith('chunk_%d' % k + '.') or f.startswith('chunk_%d_' % k))
        chunks.append({'k': k, 'pages': pages, 'todo': todo, 'page_states': states, 'audit_done': audit_done,
                       'done': not todo, 'chunk_returns': returned})
    return {'id': lane['id'], 'dir': lane['dir'], 'chunks': chunks}


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument('cmd', choices=['plan', 'status'])
    ap.add_argument('--only', default='', help='comma-separated lane ids')
    ap.add_argument('--root', default=DEFAULT_R)
    a = ap.parse_args(argv)
    only = [s for s in a.only.split(',') if s]
    lanes = [l for l in load_plan(a.root) if not only or l['id'] in only]
    out = [lane_state(a.root, l) for l in lanes]
    if a.cmd == 'plan':
        print(json.dumps({'lanes': out}, separators=(',', ':')))
        return 0
    total = done = 0
    for l in out:
        n_pages = sum(len(c['pages']) for c in l['chunks'])
        d_pages = sum(len(c['pages']) - len(c['todo']) for c in l['chunks'])
        total += n_pages
        done += d_pages
        print('%-4s pages done %2d of %2d   chunks done %d of %d' % (l['id'], d_pages, n_pages,
                                                                   sum(1 for c in l['chunks'] if c['done']), len(l['chunks'])))
        for c in l['chunks']:
            flag = 'done' if c['done'] else 'todo %s' % c['todo']
            ps = ' '.join('%s:%s' % (p, s) for p, s in c['page_states'].items())
            print('       c%d pdf %-12s %-18s audit %-5s %s' % (c['k'], ','.join(map(str, c['pages'])), flag,
                                                              'ok' if c['audit_done'] else 'todo', ps))
    print('TOTAL pages done %d of %d' % (done, total))
    return 0


if __name__ == '__main__':
    sys.exit(main())
