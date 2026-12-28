"""pagelog: structured per-page records for the Dresden visual decode (stdlib only; integers only).

One PageLog per page.  It keeps the blind read of every cell immutable, records every change with its
independent support, and runs the rule tests (chain_check) with exact chance figures.  Arithmetic is integer
(// and %, math.comb for exact binomial counts); no floats, no inverse, no reconstruction.

Used as:   import sys; sys.path.insert(0, R + '/tools'); from pagelog import PageLog
Validate:  python3 -I pagelog.py validate FILE.json [FILE.json ...]
"""
import hashlib
import json
import os
import sys
import random
from fractions import Fraction
from math import comb

R_DEFAULT = '/home/user/dccms/research/dresden_cram_visual_decode'
PAGE_W, PAGE_H = 3874, 7649          # SLUB frame, pixels

SIGNS = ('Imix', 'Ik', 'Akbal', 'Kan', 'Chicchan', 'Cimi', 'Manik', 'Lamat', 'Muluc', 'Oc',
         'Chuen', 'Eb', 'Ben', 'Ix', 'Men', 'Cib', 'Caban', 'Etznab', 'Cauac', 'Ahau')
MONTHS = ('Pop', 'Uo', 'Zip', 'Zotz', 'Tzec', 'Xul', 'Yaxkin', 'Mol', 'Chen', 'Yax', 'Zac', 'Ceh',
          'Mac', 'Kankin', 'Muan', 'Pax', 'Kayab', 'Cumku', 'Uayeb')

TIERS = ('READ', 'READ+FORS', 'READ+FORS(fill)', 'FORS_ONLY', 'INFERRED', 'UNREADABLE', 'NO_READ(pale)')
READ_TIERS = ('READ', 'READ+FORS', 'READ+FORS(fill)')
KINDS = ('numeral', 'sign', 'month', 'placeval', 'glyph-block', 'picture', 'count', 'other')
ZONE_TYPES = ('sign-numeral table', 'numeral row', 'place-value column', 'glyph text block', 'picture',
              'frame', 'ornament', 'pale field', 'edge', 'other')
STATUSES = ('survey', 'read', 'done', 'partial')
NODE_STATUS = ('PENDING', 'PASS', 'FAIL', 'BLOCKED')
SET_TIERS = {
    'A': ('READ', 'READ+FORS'),
    'B': ('READ', 'READ+FORS', 'READ+FORS(fill)'),
    'C': ('READ', 'READ+FORS', 'READ+FORS(fill)', 'FORS_ONLY', 'INFERRED'),
}
TOP_KEYS = ('pdf', 'label', 'section', 'agent', 'status', 'source', 'edge', 'zones', 'cells', 'chains',
            'numbers', 'pictures', 'fills', 'fors_notes', 'reference_comparisons', 'r4_changes', 'tests',
            'tensions', 'open', 'summary', 'not_done')
PLACE_WEIGHTS = (1, 20, 360, 7200, 144000)


def place_weight(i):
    """Weight of place i (0 = lowest): 1, 20, 360, 7200, 144000, then x20 each."""
    if i < len(PLACE_WEIGHTS):
        return PLACE_WEIGHTS[i]
    w = PLACE_WEIGHTS[-1]
    for _ in range(i - len(PLACE_WEIGHTS) + 1):
        w = w * 20
    return w


def place_value(places):
    """places: highest place first, e.g. [9, 9, 16, 0, 0] -> 1366560 (integers only)."""
    total = 0
    n = len(places)
    for idx, p in enumerate(places):
        total += p * place_weight(n - 1 - idx)
    return total


def split_tier(tier):
    """'READ(enh:clahe_v1)' -> ('READ', 'clahe_v1'); 'READ+FORS(fill)' -> ('READ+FORS(fill)', None)."""
    if '(enh:' in tier:
        base, rest = tier.split('(enh:', 1)
        return base, rest.rstrip(')')
    return tier, None


def tail_exact(n, k, p_den):
    """Exact P(X >= k) for X ~ Binomial(n, 1/p_den) as a reduced Fraction."""
    if k <= 0:
        return Fraction(1, 1)
    if k > n:
        return Fraction(0, 1)
    num = 0
    for j in range(k, n + 1):
        num += comb(n, j) * (p_den - 1) ** (n - j)
    return Fraction(num, p_den ** n)


def frac_text(fr):
    """Fraction -> 'a/b (about 1 in N)'; integers only."""
    if fr.numerator == 0:
        return '0'
    if fr == 1:
        return '1'
    return '%d/%d (about 1 in %d)' % (fr.numerator, fr.denominator, fr.denominator // fr.numerator)


def _roi_ok(roi):
    return (isinstance(roi, (list, tuple)) and len(roi) == 4 and all(isinstance(v, int) for v in roi)
            and 0 <= roi[0] < roi[2] <= PAGE_W and 0 <= roi[1] < roi[3] <= PAGE_H)


def _sha256_file(path):
    if not path or not os.path.exists(path):
        return None
    h = hashlib.sha256()
    with open(path, 'rb') as fh:
        for blk in iter(lambda: fh.read(1 << 20), b''):
            h.update(blk)
    return h.hexdigest()


def _load_page_key(R):
    path = os.path.join(R, 'page_key.json')
    with open(path, encoding='utf-8') as fh:
        return json.load(fh)


class PageLog(object):
    def __init__(self, pdf, agent, R=None, outdir=None, section=None):
        self.R = R or os.environ.get('DRESDEN_R', R_DEFAULT)
        self.pdf = int(pdf)
        self.agent = agent
        pk = _load_page_key(self.R)
        row = [p for p in pk['pages'] if p['pdf'] == self.pdf]
        if not row:
            raise ValueError('pdf %r is not in page_key.json' % (pdf,))
        row = row[0]
        self.outdir = outdir
        self.path = None
        if outdir:
            os.makedirs(outdir, exist_ok=True)
            self.path = os.path.join(outdir, 'pdf_%02d.json' % self.pdf)
        if self.path and os.path.exists(self.path):
            with open(self.path, encoding='utf-8') as fh:
                self.d = json.load(fh)
            cur = str(self.d.get('agent', ''))
            if agent not in cur:
                self.d['agent'] = (cur + ' + ' + agent) if cur else agent
        else:
            self.d = {
                'pdf': self.pdf, 'label': row['label'], 'section': section or row['section'], 'agent': agent,
                'status': 'survey',
                'source': {'slub_path': row['slub_path'], 'slub_sha256': _sha256_file(row['slub_path']),
                           'fors_path': row.get('fors_path'), 'fors_sha256': _sha256_file(row.get('fors_path')),
                           'wdl_path': row.get('wdl_path'), 'wdl_sha256': _sha256_file(row.get('wdl_path'))},
                'edge': {}, 'zones': [], 'cells': [], 'chains': [], 'numbers': [], 'pictures': [],
                'fills': [], 'fors_notes': [], 'reference_comparisons': [], 'r4_changes': [], 'tests': [],
                'tensions': [], 'open': [], 'summary': {}, 'not_done': [],
            }
        self._reindex()

    # ---- bookkeeping -------------------------------------------------
    def _reindex(self):
        self.cells = {c['id']: c for c in self.d['cells']}
        self.zone_ids = {z['id'] for z in self.d['zones']}

    def _all_ids(self):
        ids = []
        for key in ('zones', 'cells', 'chains', 'numbers', 'pictures', 'fills', 'tests', 'sum_checks'):
            ids.extend(x['id'] for x in self.d.get(key, []))
        return ids

    def _unique(self, new_id):
        if new_id in self._all_ids():
            raise ValueError('id %r already used on pdf %d' % (new_id, self.pdf))

    def save(self):
        if not self.path:
            raise ValueError('no outdir given')
        tmp = self.path + '.tmp'
        with open(tmp, 'w', encoding='utf-8') as fh:
            json.dump(self.d, fh, indent=1, ensure_ascii=False)
            fh.write('\n')
        os.replace(tmp, self.path)
        return self.path

    # ---- survey ------------------------------------------------------
    def set_edge(self, info):
        self.d['edge'] = info

    def zone(self, zid, roi, ztype, describe, ground=None, expected=None):
        self._unique(zid)
        if ztype not in ZONE_TYPES:
            raise ValueError('zone type %r not in %r' % (ztype, ZONE_TYPES))
        if not _roi_ok(roi):
            raise ValueError('roi %r is not integer [x0,y0,x1,y1] inside %dx%d' % (roi, PAGE_W, PAGE_H))
        self.d['zones'].append({'id': zid, 'roi_slub': list(roi), 'type': ztype, 'describe': describe,
                                'ground': ground, 'expected': expected})
        self.zone_ids.add(zid)

    # ---- cells -------------------------------------------------------
    def cell(self, cid, zone, kind, roi, read, tier, conf, colour=None, alt=None, evidence=None, note=''):
        """Log one read.  `read` is the blind read for READ* tiers and cannot change afterwards."""
        self._unique(cid)
        if zone not in self.zone_ids:
            raise ValueError('zone %r not surveyed yet' % (zone,))
        if kind not in KINDS:
            raise ValueError('kind %r not in %r' % (kind, KINDS))
        base, enh = split_tier(tier)
        if base not in TIERS:
            raise ValueError('tier %r not in %r' % (tier, TIERS))
        if not _roi_ok(roi):
            raise ValueError('roi %r is not integer [x0,y0,x1,y1] inside %dx%d' % (roi, PAGE_W, PAGE_H))
        if not isinstance(conf, int) or not 1 <= conf <= 5:
            raise ValueError('conf must be an integer 1..5')
        problems = _check_read(kind, read)
        if problems:
            raise ValueError('bad read for %s: %s' % (cid, '; '.join(problems)))
        rec = {'id': cid, 'zone': zone, 'kind': kind, 'roi_slub': list(roi), 'colour': colour,
               'blind': read if base in READ_TIERS or base == 'FORS_ONLY' else None,
               'read': read, 'tier': tier, 'conf': conf, 'alt': alt or [], 'evidence': evidence or [],
               'relooks': [], 'changed': None, 'note': note}
        self.d['cells'].append(rec)
        self.cells[cid] = rec
        return rec

    def relook(self, cid, read2, crop_ref, note=''):
        """Write the independent second read BEFORE comparing it with anything."""
        c = self.cells[cid]
        problems = _check_read(c['kind'], read2)
        if problems:
            raise ValueError('bad re-look read: %s' % '; '.join(problems))
        c['relooks'].append({'read': read2, 'crop_ref': crop_ref, 'note': note})
        return len(c['relooks'])

    def revise(self, cid, new_read, phase, support, rule_suggested, new_tier=None, new_conf=None):
        """Change a read.  `support` must name the independent evidence (crop path, plate pair, ...)."""
        c = self.cells[cid]
        if not support or not str(support).strip():
            raise ValueError('revise needs support text naming independent evidence')
        if not c['relooks']:
            raise ValueError('revise needs a prior relook() on %s (write the second read first)' % cid)
        problems = _check_read(c['kind'], new_read)
        if problems:
            raise ValueError('bad revised read: %s' % '; '.join(problems))
        rec = {'cell': cid, 'phase': phase, 'from': c['read'], 'to': new_read, 'support': support,
               'rule_suggested': bool(rule_suggested)}
        self.d['r4_changes'].append(rec)
        c['changed'] = rec
        c['read'] = new_read
        if new_tier:
            c['tier'] = new_tier
        if new_conf:
            c['conf'] = new_conf
        return rec

    # ---- other records -----------------------------------------------
    def number(self, nid, zone, place_cells, value, tier, note=''):
        """A number in place notation: place_cells highest place first (cell ids of numerals)."""
        self._unique(nid)
        places = [self.cells[c]['read'].get('value') for c in place_cells]
        if any(p is None for p in places):
            raise ValueError('every place cell needs a numeric value')
        got = place_value(places)
        if got != value:
            raise ValueError('value %d does not match places %r (= %d)' % (value, places, got))
        self.d['numbers'].append({'id': nid, 'zone': zone, 'place_cells': list(place_cells), 'places': places,
                                  'value': value, 'tier': tier, 'note': note})

    def picture(self, pid, zone, roi, describe, counts=None, count_alt=None, adjacent=None, ground=None, note=''):
        self._unique(pid)
        if not _roi_ok(roi):
            raise ValueError('bad roi')
        self.d['pictures'].append({'id': pid, 'zone': zone, 'roi_slub': list(roi), 'describe': describe,
                                   'counts': counts or {}, 'count_alt': count_alt or {},
                                   'adjacent': adjacent or [], 'ground': ground, 'note': note})

    def fill(self, fid, edge, roi, cells, source='edge_loss_table'):
        self._unique(fid)
        if not _roi_ok(roi):
            raise ValueError('bad roi')
        self.d['fills'].append({'id': fid, 'edge': edge, 'roi_slub': list(roi), 'cells': list(cells),
                                'source': source})

    def fors_note(self, roi, text):
        if not _roi_ok(roi):
            raise ValueError('bad roi')
        self.d['fors_notes'].append({'roi_slub': list(roi), 'text': text})

    def reference_comparison(self, ref, cell_or_item, ref_says, photo_says, evidence, resolution):
        self.d['reference_comparisons'].append({'reference': ref, 'item': cell_or_item, 'ref_says': ref_says,
                                                'photo_says': photo_says, 'evidence': evidence,
                                                'resolution': resolution})

    def test(self, tid, claim, test, gate, status='PENDING', inputs=None, next_action=''):
        self._unique(tid)
        if status not in NODE_STATUS:
            raise ValueError('status %r not in %r' % (status, NODE_STATUS))
        self.d['tests'].append({'id': tid, 'claim': claim, 'test': test, 'inputs': inputs or [], 'gate': gate,
                                'status': status, 'next': next_action})

    def tension(self, text, node=None):
        self.d['tensions'].append({'text': text, 'node': node})

    def open_item(self, text):
        self.d['open'].append(text)

    def not_done(self, text):
        self.d['not_done'].append(text)

    # ---- the rule test -----------------------------------------------
    def _value(self, cid, allowed, lane):
        """Usable integer or sign index for a cell under a tier set, else None."""
        if cid is None:
            return None
        c = self.cells.get(cid)
        if c is None:
            raise KeyError('unknown cell %r' % (cid,))
        base, _ = split_tier(c['tier'])
        if base not in allowed:
            return None
        rd = c['read']
        if lane == 'coef':
            v = rd.get('value')
            return v if isinstance(v, int) and 1 <= v <= 13 else None
        if lane == 'sign':
            nm = rd.get('sign')
            return SIGNS.index(nm) if nm in SIGNS else None
        if lane == 'step':
            if isinstance(rd.get('places'), list) and rd['places']:
                return place_value(rd['places'])
            v = rd.get('value')
            return v if isinstance(v, int) and v >= 0 else None
        raise ValueError(lane)

    def _number_value(self, nid, allowed):
        """Value of a recorded number (PageLog.number) under a tier set, else None."""
        for n in self.d['numbers']:
            if n['id'] == nid:
                return n['value'] if split_tier(n['tier'])[0] in allowed else None
        raise KeyError('unknown number %r' % (nid,))

    def _step(self, st, allowed):
        if isinstance(st, dict):          # implied step
            if split_tier(st.get('tier', 'INFERRED'))[0] not in allowed:
                return None
            return st['implied']
        if isinstance(st, str) and st not in self.cells:      # a recorded number, e.g. a step written in two places
            return self._number_value(st, allowed)
        return self._value(st, allowed, 'step')

    def chain_check(self, cid, zone, label, states, steps, kind='row-chain', trials=2000, seed=26122026,
                    print_out=True):
        """states: [{'coef': cell id|None, 'sign': cell id|None}, ...]; steps: cell id | {'implied': int, 'tier': ..}.
        len(steps) == len(states) - 1.  Reports sets A, B, C separately with exact chance figures."""
        self._unique(cid)
        if len(steps) != len(states) - 1:
            raise ValueError('need len(states) - 1 steps')
        result = {'id': cid, 'zone': zone, 'kind': kind, 'label': label,
                  'states': states, 'steps': steps, 'sets': {}, 'links': [], 'shuffle': {}}
        lines = ['chain %s on pdf %d [%s]: %d states, %d steps' % (cid, self.pdf, label, len(states), len(steps))]
        for name in ('A', 'B', 'C'):
            allowed = SET_TIERS[name]
            counts = {'coef': [0, 0], 'sign': [0, 0], 'joint': [0, 0]}
            links = []
            for i, st in enumerate(steps):
                d = self._step(st, allowed)
                c0 = self._value(states[i].get('coef'), allowed, 'coef')
                c1 = self._value(states[i + 1].get('coef'), allowed, 'coef')
                g0 = self._value(states[i].get('sign'), allowed, 'sign')
                g1 = self._value(states[i + 1].get('sign'), allowed, 'sign')
                rec = {'i': i, 'step': d, 'coef': [c0, c1], 'sign': [g0, g1], 's': None, 'r': None}
                if d is not None and c0 is not None and c1 is not None:
                    rec['s'] = (c1 - c0 - d) % 13
                    counts['coef'][0] += 1
                    counts['coef'][1] += 1 if rec['s'] == 0 else 0
                if d is not None and g0 is not None and g1 is not None:
                    rec['r'] = (g1 - g0 - d) % 20
                    counts['sign'][0] += 1
                    counts['sign'][1] += 1 if rec['r'] == 0 else 0
                if rec['s'] is not None and rec['r'] is not None:
                    counts['joint'][0] += 1
                    counts['joint'][1] += 1 if (rec['s'] == 0 and rec['r'] == 0) else 0
                links.append(rec)
            tails = {}
            for lane, den in (('coef', 13), ('sign', 20), ('joint', 260)):
                n, ok = counts[lane]
                tails[lane] = {'n': n, 'ok': ok, 'chance_per_link': '1/%d' % den,
                               'tail': frac_text(tail_exact(n, ok, den)) if n else 'n/a'}
            result['sets'][name] = tails
            if name == 'A':
                result['links'] = links
            lines.append('  set %s  coef %d/%d (chance 1/13)  sign %d/%d (chance 1/20)  joint %d/%d (chance 1/260)' % (
                name, counts['coef'][1], counts['coef'][0], counts['sign'][1], counts['sign'][0],
                counts['joint'][1], counts['joint'][0]))
            for lane in ('coef', 'sign', 'joint'):
                if tails[lane]['n']:
                    lines.append('        %-5s exact tail P(>= %d of %d | chance) = %s' % (
                        lane, tails[lane]['ok'], tails[lane]['n'], tails[lane]['tail']))
        # per-link residuals for set A (where both ends and the step are read)
        for rec in result['links']:
            if rec['s'] is None and rec['r'] is None:
                lines.append('  link %d: not testable in set A (a cell is missing or not READ)' % rec['i'])
            else:
                lines.append('  link %d: step %s  coef %s->%s s=%s   sign %s->%s r=%s' % (
                    rec['i'], rec['step'], rec['coef'][0], rec['coef'][1], rec['s'], rec['sign'][0], rec['sign'][1],
                    rec['r']))
        # diagnosis by the kit where both lanes exist and the link fails
        kit = _try_kit(self.R)
        if kit is not None:
            for rec in result['links']:
                if rec['s'] is not None and rec['r'] is not None and (rec['s'] or rec['r']):
                    prev = (rec['coef'][0], rec['sign'][0])
                    nxt = (rec['coef'][1], rec['sign'][1])
                    try:
                        rec['diagnosis'] = _jsonable(kit.diagnose_step(prev, rec['step'], nxt))
                        lines.append('  link %d diagnosis: %s' % (rec['i'], json.dumps(rec['diagnosis'], sort_keys=True)))
                    except Exception as exc:        # a tool problem is reported, never hidden
                        rec['diagnosis'] = {'error': repr(exc)}
        # shuffle controls on set A (steps permuted among testable positions, states fixed)
        for lane in ('coef', 'sign', 'joint'):
            sh = self._shuffle(result['links'], lane, trials, seed)
            result['shuffle'][lane] = sh
            if sh['status'] == 'ok':
                lines.append('  shuffle (%s lane, set A, %d trials, seed %d): observed %d of %d; trials with >= observed: %d; histogram %s' % (
                    lane, sh['trials'], seed, sh['observed'], sh['n'], sh['at_least'], json.dumps(sh['histogram'], sort_keys=True)))
            else:
                lines.append('  shuffle (%s lane): %s' % (lane, sh['status']))
        result['text'] = '\n'.join(lines)
        self.d['chains'].append(result)
        if print_out:
            print(result['text'])
        return result

    @staticmethod
    def _shuffle(links, lane, trials, seed):
        use = [lk for lk in links if (lk['s'] is not None if lane == 'coef' else
                                      lk['r'] is not None if lane == 'sign' else
                                      (lk['s'] is not None and lk['r'] is not None))]
        n = len(use)
        steps = [lk['step'] for lk in use]
        if n < 6:
            return {'status': 'too few testable links (%d < 6)' % n, 'n': n}
        if len(set(steps)) < 2:
            return {'status': 'degenerate: all testable steps equal, a shuffle changes nothing; use the exact tail', 'n': n}

        def ok_count(order):
            tot = 0
            for lk, d in zip(use, order):
                good = True
                if lane in ('coef', 'joint'):
                    good = good and (lk['coef'][1] - lk['coef'][0] - d) % 13 == 0
                if lane in ('sign', 'joint'):
                    good = good and (lk['sign'][1] - lk['sign'][0] - d) % 20 == 0
                tot += 1 if good else 0
            return tot
        observed = ok_count(steps)
        rng = random.Random(seed)
        hist = {}
        at_least = 0
        order = list(steps)
        for _ in range(trials):
            rng.shuffle(order)
            c = ok_count(order)
            hist[str(c)] = hist.get(str(c), 0) + 1
            if c >= observed:
                at_least += 1
        return {'status': 'ok', 'n': n, 'observed': observed, 'trials': trials, 'at_least': at_least,
                'histogram': hist}

    def sum_check(self, cid, zone, label, totals, steps, print_out=True):
        """Written totals against written steps: total[i+1] - total[i] == step[i].  This compares written integers
        (it is not a state update).  totals and steps: cell ids, number ids or {'implied': int, 'tier': ...}.
        Reported per set A, B, C.  Also prints the differences modulo 20 and 13 for a failing link."""
        self._unique(cid)
        if len(steps) != len(totals) - 1:
            raise ValueError('need len(totals) - 1 steps')

        def val(x, allowed):
            if isinstance(x, dict):
                return x['implied'] if split_tier(x.get('tier', 'INFERRED'))[0] in allowed else None
            if x in self.cells:
                return self._value(x, allowed, 'step')
            return self._number_value(x, allowed)
        rec = {'id': cid, 'zone': zone, 'label': label, 'totals': totals, 'steps': steps, 'sets': {}, 'links': []}
        lines = ['sum_check %s on pdf %d [%s]: %d totals, %d steps' % (cid, self.pdf, label, len(totals), len(steps))]
        for name in ('A', 'B', 'C'):
            allowed = SET_TIERS[name]
            n = ok = 0
            for i, st in enumerate(steps):
                t0, t1, d = val(totals[i], allowed), val(totals[i + 1], allowed), val(st, allowed)
                lk = {'i': i, 't0': t0, 't1': t1, 'step': d, 'diff': None, 'ok': None}
                if t0 is not None and t1 is not None and d is not None:
                    lk['diff'] = t1 - t0
                    lk['ok'] = (t1 - t0 == d)
                    n += 1
                    ok += 1 if lk['ok'] else 0
                if name == 'A':
                    rec['links'].append(lk)
            rec['sets'][name] = {'n': n, 'ok': ok}
            lines.append('  set %s  total - total == step in %d of %d testable links' % (name, ok, n))
        for lk in rec['links']:
            if lk['ok'] is None:
                lines.append('  link %d: not testable in set A' % lk['i'])
            else:
                extra = '' if lk['ok'] else '   (diff - step) mod 20 = %d, mod 13 = %d' % ((lk['diff'] - lk['step']) % 20, (lk['diff'] - lk['step']) % 13)
                lines.append('  link %d: %d -> %d  diff %d  written step %d  %s%s' % (
                    lk['i'], lk['t0'], lk['t1'], lk['diff'], lk['step'], 'MATCH' if lk['ok'] else 'DIFFERS', extra))
        rec['text'] = '\n'.join(lines)
        self.d.setdefault('sum_checks', []).append(rec)
        if print_out:
            print(rec['text'])
        return rec

    # ---- finish ------------------------------------------------------
    def finalize(self, status='done'):
        if status not in STATUSES:
            raise ValueError(status)
        tiers = {}
        for c in self.d['cells']:
            b = split_tier(c['tier'])[0]
            tiers[b] = tiers.get(b, 0) + 1
        chains = {}
        for ch in self.d['chains']:
            for name in ('A', 'B', 'C'):
                for lane in ('coef', 'sign', 'joint'):
                    cur = chains.setdefault(name, {}).setdefault(lane, [0, 0])
                    cur[0] += ch['sets'][name][lane]['n']
                    cur[1] += ch['sets'][name][lane]['ok']
        self.d['summary'] = {
            'cells': len(self.d['cells']), 'cells_by_tier': tiers, 'chains': len(self.d['chains']),
            'links_by_set': chains, 'pictures': len(self.d['pictures']), 'fills': len(self.d['fills']),
            'numbers': len(self.d['numbers']), 'sum_checks': len(self.d.get('sum_checks', [])), 'r4_changes': len(self.d['r4_changes']),
            'r4_rule_suggested': sum(1 for r in self.d['r4_changes'] if r['rule_suggested']),
            'fors_notes': len(self.d['fors_notes']), 'tests': len(self.d['tests']),
            'tests_by_status': {s: sum(1 for t in self.d['tests'] if t['status'] == s) for s in NODE_STATUS},
        }
        self.d['status'] = status
        problems = self.validate()
        if problems:
            self.d['summary']['validation_problems'] = problems
        return self.save() if self.path else None

    def validate(self):
        return validate_dict(self.d, self.R)


def _jsonable(x):
    if isinstance(x, tuple):
        return [_jsonable(v) for v in x]
    if isinstance(x, list):
        return [_jsonable(v) for v in x]
    if isinstance(x, dict):
        return {str(k): _jsonable(v) for k, v in x.items()}
    return x


def _check_read(kind, read):
    p = []
    if read is None:
        return ['read is None']
    if not isinstance(read, dict):
        return ['read must be a dict']
    if read.get('unreadable'):
        return p
    if kind == 'numeral':
        v = read.get('value')
        if not isinstance(v, int) or not 0 <= v <= 19:
            p.append('numeral value must be an int 0..19 (place-value numbers use kind placeval)')
            return p
        shell = bool(read.get('shell'))
        bars, dots = read.get('bars'), read.get('dots')
        if shell and v != 0:
            p.append('shell glyph means value 0')
        if v == 0 and not shell:
            p.append('value 0 needs shell=True')
        if bars is not None and dots is not None and not shell and 5 * bars + dots != v:
            p.append('5*bars+dots != value')
        if bars is not None and not 0 <= bars <= 3:
            p.append('bars must be 0..3')
        if dots is not None and not 0 <= dots <= 4:
            p.append('dots must be 0..4')
    elif kind == 'sign':
        nm = read.get('sign')
        if nm != '?' and nm not in SIGNS:
            p.append('sign %r not in SIGNS (use "?" with candidates)' % (nm,))
    elif kind == 'month':
        nm = read.get('month')
        if nm != '?' and nm not in MONTHS:
            p.append('month %r not in MONTHS' % (nm,))
    elif kind == 'placeval':
        pl = read.get('places')
        if not isinstance(pl, list) or not pl or any((not isinstance(v, int)) or v < 0 or v > 19 for v in pl):
            p.append('places must be a list of ints 0..19, highest first')
        elif 'value' in read and read['value'] != place_value(pl):
            p.append('value != place_value(places)')
    return p


def validate_dict(d, R=None):
    probs = []
    for k in TOP_KEYS:
        if k not in d:
            probs.append('missing key %s' % k)
    if probs:
        return probs
    if d['status'] not in STATUSES:
        probs.append('bad status')
    ids = []
    zone_ids = set()
    for z in d['zones']:
        ids.append(z['id'])
        zone_ids.add(z['id'])
        if z['type'] not in ZONE_TYPES:
            probs.append('zone %s bad type' % z['id'])
        if not _roi_ok(z['roi_slub']):
            probs.append('zone %s roi out of frame' % z['id'])
    cells = {}
    for c in d['cells']:
        ids.append(c['id'])
        cells[c['id']] = c
        base, _ = split_tier(c['tier'])
        if base not in TIERS:
            probs.append('cell %s bad tier' % c['id'])
        if c['kind'] not in KINDS:
            probs.append('cell %s bad kind' % c['id'])
        if c['zone'] not in zone_ids:
            probs.append('cell %s unknown zone' % c['id'])
        if not _roi_ok(c['roi_slub']):
            probs.append('cell %s roi out of frame' % c['id'])
        if base in READ_TIERS and c.get('blind') is None:
            probs.append('cell %s lacks blind read' % c['id'])
        if c['read'] != c.get('blind') and c['changed'] is None and c.get('blind') is not None:
            probs.append('cell %s read differs from blind without a recorded change' % c['id'])
        if c['changed'] is not None and not c['changed'].get('support'):
            probs.append('cell %s change lacks support' % c['id'])
        pr = _check_read(c['kind'], c['read'])
        if pr:
            probs.append('cell %s: %s' % (c['id'], '; '.join(pr)))
    for key in ('chains', 'numbers', 'pictures', 'fills', 'tests'):
        for x in d[key]:
            ids.append(x['id'])
    if len(ids) != len(set(ids)):
        probs.append('duplicate ids')
    for ch in d['chains']:
        for st in ch['states']:
            for lane in ('coef', 'sign'):
                if st.get(lane) is not None and st[lane] not in cells:
                    probs.append('chain %s references unknown cell %s' % (ch['id'], st[lane]))
        number_ids = {n['id'] for n in d['numbers']}
        for st in ch['steps']:
            if not isinstance(st, dict) and st not in cells and st not in number_ids:
                probs.append('chain %s references unknown step cell or number %s' % (ch['id'], st))
    for t in d['tests']:
        if t['status'] not in NODE_STATUS:
            probs.append('test %s bad status' % t['id'])
    return probs


def _try_kit(R):
    tools = os.path.join(R, 'tools')
    if tools not in sys.path:
        sys.path.insert(0, tools)
    try:
        import dresden_kit
        return dresden_kit
    except Exception:
        return None


def main(argv):
    if len(argv) >= 3 and argv[1] == 'validate':
        bad = 0
        for f in argv[2:]:
            with open(f, encoding='utf-8') as fh:
                d = json.load(fh)
            probs = validate_dict(d)
            print('%s: %s' % (f, 'OK' if not probs else '%d problem(s)' % len(probs)))
            for p in probs:
                print('   - ' + p)
            bad += 1 if probs else 0
        return 1 if bad else 0
    print(__doc__)
    return 2


if __name__ == '__main__':
    sys.exit(main(sys.argv))
