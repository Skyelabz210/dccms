"""Tests for pagelog.py and audit.py (stdlib only)."""
import json
import os
import shutil
import sys
import tempfile
import unittest

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
sys.path.insert(0, os.path.join(HERE, '..', 'tools'))
import pagelog as pl          # noqa: E402
import audit                  # noqa: E402


def num(v):
    if v == 0:
        return {'value': 0, 'bars': 0, 'dots': 0, 'shell': True}
    return {'value': v, 'bars': v // 5, 'dots': v % 5, 'shell': False}


class TestHelpers(unittest.TestCase):
    def test_place_value(self):
        self.assertEqual(pl.place_value([9, 9, 16, 0, 0]), 1366560)
        self.assertEqual(pl.place_value([11, 16]), 236)
        self.assertEqual(pl.place_value([1, 11, 4]), 584)   # 360 + 220 + 4 (my earlier example [1, 9, 4] was 544: corrected)
        self.assertEqual(pl.place_value([8, 2, 0]), 2920)
        self.assertEqual(pl.place_value([1, 0, 0, 0, 0, 0]), 2880000)

    def test_tail_exact_matches_bruteforce(self):
        from fractions import Fraction
        for n in range(1, 8):
            for p in (13, 20):
                for k in range(0, n + 2):
                    total = Fraction(0)
                    for mask in range(1 << n):
                        c = bin(mask).count('1')
                        if c >= k:
                            total += Fraction((p - 1) ** (n - c), p ** n)
                    self.assertEqual(pl.tail_exact(n, k, p), total, (n, p, k))

    def test_split_tier(self):
        self.assertEqual(pl.split_tier('READ'), ('READ', None))
        self.assertEqual(pl.split_tier('READ+FORS(fill)'), ('READ+FORS(fill)', None))
        self.assertEqual(pl.split_tier('READ(enh:clahe_v1)'), ('READ', 'clahe_v1'))

    def test_check_read(self):
        self.assertEqual(pl._check_read('numeral', num(13)), [])
        self.assertEqual(pl._check_read('numeral', num(0)), [])
        self.assertTrue(pl._check_read('numeral', {'value': 20}))
        self.assertTrue(pl._check_read('numeral', {'value': 0}))                 # 0 needs shell
        self.assertTrue(pl._check_read('numeral', {'value': 7, 'bars': 2, 'dots': 2}))   # 12 != 7
        self.assertTrue(pl._check_read('numeral', {'value': 4, 'bars': 0, 'dots': 5}))   # 5 dots
        self.assertEqual(pl._check_read('sign', {'sign': 'Ahau'}), [])
        self.assertTrue(pl._check_read('sign', {'sign': 'Ahaw'}))
        self.assertEqual(pl._check_read('sign', {'sign': '?', 'candidates': ['Ik', 'Ix']}), [])


class TestPage(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.mkdtemp()
        # a tiny fake repo root with a page_key.json for pdf 50 only
        self.R = os.path.join(self.tmp, 'R')
        os.makedirs(os.path.join(self.R, 'tools'))
        key = {'pages': [{'pdf': 50, 'label': 'F47', 'section': 'S5', 'slub_path': '/nonexistent/slub.jpg',
                          'fors_path': None, 'wdl_path': None}], 'sections': {}, 'notes': ''}
        with open(os.path.join(self.R, 'page_key.json'), 'w') as fh:
            json.dump(key, fh)
        self.out = os.path.join(self.tmp, 'pages')
        self.p = pl.PageLog(50, 'T-agent', R=self.R, outdir=self.out)
        self.p.zone('Z1', [100, 100, 1500, 1500], 'numeral row', 'row of numerals at upper left')

    def tearDown(self):
        shutil.rmtree(self.tmp)

    def _chain(self, coefs, signs, steps, tier='READ'):
        states = []
        for i, (c, g) in enumerate(zip(coefs, signs)):
            cc = None if c is None else 'c%d' % i
            gg = None if g is None else 'g%d' % i
            if cc:
                self.p.cell(cc, 'Z1', 'numeral', [100 + 10 * i, 100, 200 + 10 * i, 200], num(c), tier, 4)
            if gg:
                self.p.cell(gg, 'Z1', 'sign', [100 + 10 * i, 300, 200 + 10 * i, 400], {'sign': pl.SIGNS[g]}, tier, 4)
            states.append({'coef': cc, 'sign': gg})
        st = []
        for j, s in enumerate(steps):
            self.p.cell('s%d' % j, 'Z1', 'numeral', [100 + 10 * j, 500, 200 + 10 * j, 600], num(s % 20) if s < 20 else {'value': 0, 'shell': True, 'bars': 0, 'dots': 0}, tier, 4)
            st.append('s%d' % j)
        return states, st

    def test_blind_is_immutable_and_revise_needs_relook(self):
        self.p.cell('a', 'Z1', 'numeral', [10, 10, 100, 100], num(7), 'READ', 3)
        c = self.p.cells['a']
        self.assertEqual(c['blind'], c['read'])
        with self.assertRaises(ValueError):
            self.p.revise('a', num(8), 'R4', 'new crop', False)        # no relook yet
        self.p.relook('a', num(8), '/x/crop.png')
        with self.assertRaises(ValueError):
            self.p.revise('a', num(8), 'R4', '', False)                # no support text
        self.p.revise('a', num(8), 'R4', 'second crop at 3/1 shows 1 bar 3 dots', True)
        self.assertEqual(c['blind']['value'], 7)
        self.assertEqual(c['read']['value'], 8)
        self.assertTrue(self.p.d['r4_changes'][0]['rule_suggested'])
        self.assertEqual(self.p.validate(), [])

    def test_validation_catches_edits_outside_revise(self):
        self.p.cell('a', 'Z1', 'numeral', [10, 10, 100, 100], num(7), 'READ', 3)
        self.p.cells['a']['read'] = num(9)                              # sneaky edit
        self.assertTrue(any('differs from blind' in x for x in self.p.validate()))

    def test_chain_perfect_coefficient_lane(self):
        # coefficients 1,1,1 with steps 13, 26 (held lane); signs: Imix(0)->Ik? step 13 moves sign by 13
        coefs = [1, 1, 1]
        signs = [0, 13, (13 + 26) % 20]
        states, steps = self._chain(coefs, signs, [13, 26])
        # step cells hold values 0..19: 13 stays 13; 26 is outside a numeral, use implied steps instead
        steps = ['s0', {'implied': 26, 'tier': 'READ'}]
        res = self.p.chain_check('C1', 'Z1', 'held coefficient', states, steps, print_out=False)
        A = res['sets']['A']
        self.assertEqual((A['coef']['n'], A['coef']['ok']), (2, 2))
        self.assertEqual((A['sign']['n'], A['sign']['ok']), (2, 2))
        self.assertEqual((A['joint']['n'], A['joint']['ok']), (2, 2))
        self.assertEqual(A['joint']['chance_per_link'], '1/260')

    def test_chain_detects_slip_and_reports_lanes_separately(self):
        # true chain with step 8: coef +8 mod 13, sign +8 mod 20; corrupt the second coefficient by +1
        coefs = [3, 11, 6, 1]
        signs = [2, 10, 18, 6]
        coefs_bad = [3, 12, 6, 1]
        states, steps = self._chain(coefs_bad, signs, [8, 8, 8])
        res = self.p.chain_check('C2', 'Z1', 'slip', states, steps, print_out=False)
        A = res['sets']['A']
        self.assertEqual((A['coef']['n'], A['coef']['ok']), (3, 1))     # links 0 and 1 broken by the bad number, link 2 fine
        self.assertEqual((A['sign']['n'], A['sign']['ok']), (3, 3))     # sign lane untouched
        self.assertEqual((A['joint']['n'], A['joint']['ok']), (3, 1))
        self.assertEqual(res['links'][0]['s'], 1)
        self.assertEqual(res['links'][0]['r'], 0)

    def test_sets_separate_tiers(self):
        coefs = [3, 11, 6]
        signs = [2, 10, 18]
        states, steps = self._chain(coefs, signs, [8, 8], tier='READ')
        self.p.cells['c1']['tier'] = 'READ+FORS(fill)'
        self.p.cells['g1']['tier'] = 'FORS_ONLY'
        res = self.p.chain_check('C3', 'Z1', 'tiers', states, steps, print_out=False)
        self.assertEqual(res['sets']['A']['joint']['n'], 0)             # the middle state is not READ in set A
        self.assertEqual(res['sets']['B']['coef']['n'], 2)              # fills count in B for the coefficient lane
        self.assertEqual(res['sets']['B']['sign']['n'], 0)              # FORS_ONLY sign not in B
        self.assertEqual(res['sets']['C']['joint']['n'], 2)

    def test_shuffle_degenerate_and_ok(self):
        # all steps equal -> degenerate
        coefs = [1, 9, 4, 12, 7, 2, 10, 5]
        signs = [0, 8, 16, 4, 12, 0, 8, 16]
        states, steps = self._chain(coefs, signs, [8] * 7)
        res = self.p.chain_check('C4', 'Z1', 'eight', states, steps, print_out=False)
        self.assertIn('degenerate', res['shuffle']['joint']['status'])
        # distinct steps, deterministic given the seed
        states2 = []
        steps2 = []
        c, g = 1, 0
        cs, gs = [c], [g]
        stl = [3, 5, 7, 9, 11, 13, 15]
        for d in stl:
            c = (c - 1 + d) % 13 + 1
            g = (g + d) % 20
            cs.append(c)
            gs.append(g)
        p2 = pl.PageLog(50, 'T-agent', R=self.R, outdir=os.path.join(self.tmp, 'p2'))
        p2.zone('Z1', [100, 100, 1500, 1500], 'numeral row', 'row')
        st = []
        for i in range(len(cs)):
            p2.cell('c%d' % i, 'Z1', 'numeral', [10, 10, 90, 90], num(cs[i]), 'READ', 4)
            p2.cell('g%d' % i, 'Z1', 'sign', [10, 10, 90, 90], {'sign': pl.SIGNS[gs[i]]}, 'READ', 4)
            st.append({'coef': 'c%d' % i, 'sign': 'g%d' % i})
        sp = []
        for j, d in enumerate(stl):
            p2.cell('s%d' % j, 'Z1', 'numeral', [10, 10, 90, 90], num(d), 'READ', 4)
            sp.append('s%d' % j)
        r1 = p2.chain_check('C5', 'Z1', 'consistent chain', st, sp, print_out=False, trials=500, seed=7)
        self.assertEqual(r1['sets']['A']['joint']['ok'], 7)
        sh = r1['shuffle']['joint']
        self.assertEqual(sh['status'], 'ok')
        self.assertEqual(sh['observed'], 7)
        self.assertLessEqual(sh['at_least'], 3)       # essentially only the identity-like orders reach 7 of 7
        p3 = pl.PageLog(50, 'T-agent', R=self.R, outdir=os.path.join(self.tmp, 'p3'))
        p3.zone('Z1', [100, 100, 1500, 1500], 'numeral row', 'row')
        for i in range(len(cs)):
            p3.cell('c%d' % i, 'Z1', 'numeral', [10, 10, 90, 90], num(cs[i]), 'READ', 4)
            p3.cell('g%d' % i, 'Z1', 'sign', [10, 10, 90, 90], {'sign': pl.SIGNS[gs[i]]}, 'READ', 4)
        for j, d in enumerate(stl):
            p3.cell('s%d' % j, 'Z1', 'numeral', [10, 10, 90, 90], num(d), 'READ', 4)
        r2 = p3.chain_check('C5', 'Z1', 'consistent chain', st, sp, print_out=False, trials=500, seed=7)
        self.assertEqual(r1['shuffle']['joint']['histogram'], r2['shuffle']['joint']['histogram'])

    def test_finalize_and_validate_file(self):
        self.p.cell('a', 'Z1', 'numeral', [10, 10, 100, 100], num(7), 'READ', 3)
        path = self.p.finalize()
        with open(path) as fh:
            d = json.load(fh)
        self.assertEqual(d['status'], 'done')
        self.assertEqual(d['summary']['cells_by_tier'], {'READ': 1})
        self.assertEqual(pl.validate_dict(d), [])
        d2 = dict(d)
        del d2['tests']
        self.assertTrue(pl.validate_dict(d2))

    def test_roi_and_ids(self):
        with self.assertRaises(ValueError):
            self.p.zone('Z2', [0, 0, 5000, 100], 'picture', 'x')        # outside the frame
        with self.assertRaises(ValueError):
            self.p.zone('Z1', [0, 0, 10, 10], 'picture', 'x')           # duplicate id
        with self.assertRaises(ValueError):
            self.p.cell('q', 'Zmissing', 'numeral', [1, 1, 5, 5], num(1), 'READ', 3)

    def test_number(self):
        for i, v in enumerate([9, 9, 16, 0, 0]):
            self.p.cell('n%d' % i, 'Z1', 'numeral', [10, 10 + 20 * i, 60, 28 + 20 * i],
                        num(v) if v < 20 else num(0), 'READ', 4)
        self.p.number('N1', 'Z1', ['n0', 'n1', 'n2', 'n3', 'n4'], 1366560, 'READ')
        with self.assertRaises(ValueError):
            self.p.number('N2', 'Z1', ['n0', 'n1', 'n2', 'n3', 'n4'], 1366561, 'READ')


class TestNumbersAndSums(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.mkdtemp()
        self.R = os.path.join(self.tmp, 'R')
        os.makedirs(os.path.join(self.R, 'tools'))
        key = {'pages': [{'pdf': 54, 'label': 'F51', 'section': 'S5', 'slub_path': '/nonexistent/slub.jpg',
                          'fors_path': None, 'wdl_path': None}], 'sections': {}, 'notes': ''}
        with open(os.path.join(self.R, 'page_key.json'), 'w') as fh:
            json.dump(key, fh)
        self.p = pl.PageLog(54, 'T-agent', R=self.R, outdir=os.path.join(self.tmp, 'pages'))
        self.p.zone('Z1', [100, 100, 1500, 1500], 'numeral row', 'row of numerals')

    def tearDown(self):
        shutil.rmtree(self.tmp)

    def _placeval(self, cid, places):
        self.p.cell(cid, 'Z1', 'placeval', [10, 10, 90, 90], {'places': places, 'value': pl.place_value(places)}, 'READ', 4)

    def test_placeval_step_in_chain(self):
        # states Kan(3)/6 -> Imix(0)/1 with step 177 = 8.17: 177 % 13 = 8, 6 + 8 = 14 -> 1 ; 177 % 20 = 17, 3 + 17 = 20 -> 0
        self._placeval('st0', [8, 17])
        self.p.cell('c0', 'Z1', 'numeral', [10, 10, 90, 90], num(6), 'READ', 4)
        self.p.cell('c1', 'Z1', 'numeral', [10, 10, 90, 90], num(1), 'READ', 4)
        self.p.cell('g0', 'Z1', 'sign', [10, 10, 90, 90], {'sign': 'Kan'}, 'READ', 4)
        self.p.cell('g1', 'Z1', 'sign', [10, 10, 90, 90], {'sign': 'Imix'}, 'READ', 4)
        res = self.p.chain_check('C1', 'Z1', 'station', [{'coef': 'c0', 'sign': 'g0'}, {'coef': 'c1', 'sign': 'g1'}], ['st0'], print_out=False)
        self.assertEqual(res['links'][0]['step'], 177)
        self.assertEqual((res['sets']['A']['joint']['n'], res['sets']['A']['joint']['ok']), (1, 1))
        self.assertEqual(self.p.validate(), [])

    def test_number_id_as_step(self):
        self._placeval('p0', [8, 17])
        self._placeval('p1', [0, 3])
        self.p.cell('c0', 'Z1', 'numeral', [10, 10, 90, 90], num(6), 'READ', 4)
        self.p.cell('c1', 'Z1', 'numeral', [10, 10, 90, 90], num(1), 'READ', 4)
        self.p.number('N1', 'Z1', [], 0, 'READ') if False else None
        # a number built from numeral cells
        self.p.cell('u8', 'Z1', 'numeral', [10, 10, 90, 90], num(8), 'READ', 4)
        self.p.cell('u17', 'Z1', 'numeral', [10, 10, 90, 90], num(17), 'READ', 4)
        self.p.number('N177', 'Z1', ['u8', 'u17'], 177, 'READ')
        res = self.p.chain_check('C2', 'Z1', 'numid', [{'coef': 'c0'}, {'coef': 'c1'}], ['N177'], print_out=False)
        self.assertEqual(res['sets']['A']['coef']['ok'], 1)
        self.assertEqual(self.p.validate(), [])

    def test_sum_check(self):
        # totals 236, 326, 576, 584 with steps 90, 250, 8; and a deliberately wrong written step
        for i, (cid, places) in enumerate([('t0', [11, 16]), ('t1', [16, 6]), ('t2', [1, 10, 16]), ('t3', [1, 11, 4])]):
            self._placeval(cid, places)
        self.assertEqual(pl.place_value([1, 11, 4]), 584)
        for cid, v in (('s0', 90), ('s1', 250), ('s2', 8)):
            self._placeval(cid, [v // 20, v % 20])
        r = self.p.sum_check('S1', 'Z1', 'venus page 1', ['t0', 't1', 't2', 't3'], ['s0', 's1', 's2'], print_out=False)
        self.assertEqual(r['sets']['A'], {'n': 3, 'ok': 3})
        self._placeval('s3', [0, 9])          # wrong written step 9 against a difference of 8
        r2 = self.p.sum_check('S2', 'Z1', 'wrong', ['t2', 't3'], ['s3'], print_out=False)
        self.assertEqual(r2['sets']['A'], {'n': 1, 'ok': 0})
        self.assertEqual(os.path.basename(self.p.finalize()), 'pdf_54.json')
        with open(os.path.join(self.tmp, 'pages', 'pdf_54.json')) as fh:
            d = json.load(fh)
        self.assertEqual(d['summary']['sum_checks'], 2)
        self.assertEqual(pl.validate_dict(d), [])


class TestAudit(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.mkdtemp()
        self.lane = os.path.join(self.tmp, 's9_test')
        os.makedirs(os.path.join(self.lane, 'pages'))
        os.makedirs(os.path.join(self.lane, 'chunk_returns'))
        cells = []
        for i in range(30):
            cells.append({'id': 'c%02d' % i, 'kind': 'numeral' if i % 2 else 'sign', 'roi_slub': [0, i, 10, i + 10],
                          'tier': 'READ', 'conf': 4,
                          'read': {'value': i % 13 + 1} if i % 2 else {'sign': pl.SIGNS[i % 20]},
                          'blind': {'value': i % 13 + 1} if i % 2 else {'sign': pl.SIGNS[i % 20]}})
        with open(os.path.join(self.lane, 'pages', 'pdf_50.json'), 'w') as fh:
            json.dump({'pdf': 50, 'status': 'done', 'cells': cells}, fh)
        with open(os.path.join(self.lane, 'chunk_returns', 'chunk_1.json'), 'w') as fh:
            json.dump({'pages_done': [50], 'pages_partial': []}, fh)

    def tearDown(self):
        shutil.rmtree(self.tmp)

    def test_select_deterministic_and_compare(self):
        a = audit.select(self.lane, 2)
        b = audit.select(self.lane, 2)
        self.assertEqual(a, b)
        self.assertEqual(len(a), 8)
        self.assertTrue(all('read' not in x for x in a))
        store = {}
        with open(os.path.join(self.lane, 'pages', 'pdf_50.json')) as fh:
            for c in json.load(fh)['cells']:
                store[c['id']] = c
        ans = {}
        for k, x in enumerate(a):
            c = store[x['id']]
            ans[x['id']] = dict(c['read']) if k < 6 else ({'value': 99} if c['kind'] == 'numeral' else {'sign': '?'})
        with open(os.path.join(self.lane, 'audit', 'audit_chunk_2.json'), 'w') as fh:
            json.dump(ans, fh)
        res = audit.compare(self.lane, 2)
        self.assertEqual((res['asked'], res['answered'], res['agreed']), (8, 8, 6))
        self.assertEqual(len(res['disagreed']), 2)


if __name__ == '__main__':
    unittest.main()
