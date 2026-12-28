"""Tests for R/tools/dresden_kit.py, written before the kit existed.

Run:  cd R && TOTO_REPO=<theory-of-the-one checkout> python3 -I -m unittest discover -s tests -v
(-I ignores PYTHONPATH and the current directory, so this file puts R/tools on sys.path itself.)

Integers only here too: this file has no decimal literal and no true division. The one decimal the
tests need (to prove the kit refuses one) arrives from outside, through json.loads.
Where a test uses a plain number-line reduction such as (t + d) % 260 it is an oracle for checking the
kit, never something the kit does.
"""
import ast
import io
import itertools
import json
import os
import random
import re
import sys
import tempfile
import tokenize
import unittest
from math import gcd
from unittest import mock

HERE = os.path.dirname(os.path.abspath(__file__))
R = os.path.dirname(HERE)
TOOLS = os.path.join(R, 'tools')
KIT_FILE = os.path.join(TOOLS, 'dresden_kit.py')
LOG_FILE = os.path.join(R, 'prior_session', 'follow_the_front_log.txt')
THIS_FILE = os.path.abspath(__file__)

sys.dont_write_bytecode = True          # python3 -I reads no PYTHON* variable, so say it here: keep the repo clean
if TOOLS not in sys.path:
    sys.path.insert(0, TOOLS)

import dresden_kit as K  # noqa: E402

SIGNS = ('Imix Ik Akbal Kan Chicchan Cimi Manik Lamat Muluc Oc Chuen Eb Ben Ix Men Cib Caban Etznab Cauac '
         'Ahau').split()
MONTHS = ('Pop Uo Zip Zotz Tzec Xul Yaxkin Mol Chen Yax Zac Ceh Mac Kankin Muan Pax Kayab Cumku Uayeb').split()
ALL_STATES = [(c, g) for c in range(1, 14) for g in range(20)]
DECIMAL = json.loads('1.5')             # a decimal can only arrive from outside; there is no decimal literal in this file
VERDICTS = ('consistent', 'sign_lane_only', 'coef_lane_only', 'single_numeral_slip', 'displacement')
GOOD_REPORT = {
    'distinct primary tuples': 30030,
    'T05 incompatible pair refused': True,
    'T08b single-tray step refused': True,
    'O8 foreign splice refused': True,
    'T03f off-by-one caught': '10/10',
    'oracle (transduction, boundary read)': 'agree',
}
PURE_TYPES = (int, str, bool, tuple, list, dict, type(None))


def chain_from(start, steps):
    states = [start]
    for d in steps:
        states.append(K.apply_step(states[-1], d))
    return states


def assert_pure(case, obj, where='result'):
    """No decimal anywhere in a returned structure."""
    case.assertIn(type(obj), PURE_TYPES, where)
    if type(obj) in (tuple, list):
        for item in obj:
            assert_pure(case, item, where)
    elif type(obj) is dict:
        for key, value in obj.items():
            assert_pure(case, key, where)
            assert_pure(case, value, where)


# ---------------------------------------------------------------- a stand-in for the contract module
class FakeContract:
    """The real contract's Config, State and exception, with a scripted run_controls."""

    def __init__(self, behaviour, state=None):
        real = K.load_contract()
        self.Config = real.Config
        self.State = state if state is not None else real.State
        self.ContractViolation = real.ContractViolation
        self.S6 = real.S6
        self.M = real.M
        self.calls = 0
        self.behaviour = behaviour

    def run_controls(self, cfg):
        self.calls += 1
        return self.behaviour(cfg)


# ================================================================== 1, 2: the 260 count and stepping
class TestConventions(unittest.TestCase):
    def test_sign_and_month_names_exact(self):
        self.assertEqual(list(K.SIGNS), SIGNS)
        self.assertEqual(len(K.SIGNS), 20)
        self.assertEqual(list(K.MONTHS), MONTHS)
        self.assertEqual(len(K.MONTHS), 19)

    def test_day_zero_is_4_ahau(self):
        self.assertEqual(K.name260(0), (4, 19))
        self.assertEqual(K.SIGNS[19], 'Ahau')

    def test_inspection_value_u_is_20_inverse_mod_13(self):
        self.assertEqual(K.U, 2)
        self.assertEqual(pow(20, -1, 13), 2)         # extended Euclid agrees with the inspection value
        self.assertEqual(20 * K.U % 13, 1)
        self.assertEqual(gcd(13, 20), 1)             # coprime: a state is a point of the 260 count

    def test_declared_dresden_configuration(self):
        self.assertEqual(K.DRESDEN_SISTERS, (34, 57, 115, 203, 341, 481, 584))
        self.assertEqual(K.DRESDEN_EXTENSION, (17, 19))

    def test_sign_helpers(self):
        for i, name in enumerate(SIGNS):
            self.assertEqual(K.sign_index(name), i)
            self.assertEqual(K.sign_index(name.lower()), i)
            self.assertEqual(K.sign_name(i), name)
        with self.assertRaises(ValueError):
            K.sign_index('Nosuch')
        with self.assertRaises(ValueError):
            K.sign_name(20)
        self.assertEqual(K.format_state((4, 19)), '4 Ahau')
        self.assertEqual(K.format_state((13, 0)), '13 Imix')


class TestPositions(unittest.TestCase):
    def test_name260_then_position260_for_all_260_positions(self):
        for t in range(260):
            coef, sign = K.name260(t)
            self.assertTrue(1 <= coef <= 13 and 0 <= sign <= 19)
            self.assertEqual(K.position260(coef, sign), t)

    def test_position260_then_name260_for_all_260_pairs(self):
        positions = set()
        for coef, sign in ALL_STATES:
            t = K.position260(coef, sign)
            self.assertTrue(0 <= t <= 259)
            self.assertEqual(K.name260(t), (coef, sign))
            positions.add(t)
        self.assertEqual(len(ALL_STATES), 260)
        self.assertEqual(positions, set(range(260)))

    def test_conventions_of_the_earlier_harness(self):
        for t in range(260):
            self.assertEqual(K.name260(t), ((t + 3) % 13 + 1, (t + 19) % 20))

    def test_k1_read_is_one_subtraction_and_one_multiplication(self):
        for coef, sign in ALL_STATES:
            r = (sign + 1) % 20
            s = (coef - 4) % 13
            k = ((s - r) * 2) % 13
            self.assertEqual(K.position260(coef, sign), r + 20 * k)

    def test_known_positions_by_hand(self):
        self.assertEqual(K.position260(4, 19), 0)       # 4 Ahau, day 0
        self.assertEqual(K.position260(5, 0), 1)        # 5 Imix follows
        self.assertEqual(K.position260(13, 19), 100)    # 13 Ahau
        self.assertEqual(K.position260(1, 0), 101)      # 1 Imix follows 13 Ahau
        self.assertEqual(K.position260(3, 18), 259)     # 3 Cauac, the day before 4 Ahau

    def test_positions260_of_a_written_chain(self):
        self.assertEqual(K.positions260([(4, 19), (5, 0), (13, 19)]), [0, 1, 100])

    def test_bad_inputs_raise_value_error(self):
        for bad in (-1, 260, 261, 10 ** 6):
            with self.assertRaises(ValueError):
                K.name260(bad)
        for coef, sign in ((0, 0), (14, 0), (-1, 5), (1, -1), (1, 20), (13, 99)):
            with self.assertRaises(ValueError):
                K.position260(coef, sign)
        for bad in (DECIMAL, '4', None, True, [4]):
            with self.assertRaises(ValueError):
                K.name260(bad)
            with self.assertRaises(ValueError):
                K.position260(bad, 19)
            with self.assertRaises(ValueError):
                K.position260(4, bad)


class TestStepping(unittest.TestCase):
    def test_apply_step_then_syndrome_is_zero_for_every_state_and_step_0_to_519(self):
        for state in ALL_STATES:
            for d in range(520):
                nxt = K.apply_step(state, d)
                self.assertEqual(K.step_syndrome(state, d, nxt), (0, 0))

    def test_apply_step_against_the_number_line_oracle(self):
        for t in range(260):
            for d in (-300, -1, 0, 1, 7, 259, 260, 519):
                self.assertEqual(K.apply_step(K.name260(t), d), K.name260((t + d) % 260))

    def test_apply_step_by_hand_and_stays_written(self):
        self.assertEqual(K.apply_step((4, 19), 1), (5, 0))      # 4 Ahau + 1 = 5 Imix
        self.assertEqual(K.apply_step((13, 3), 1), (1, 4))      # 13 Kan + 1 = 1 Chicchan
        self.assertEqual(K.apply_step((13, 19), 8), (8, 7))
        for state in ALL_STATES:
            c, g = K.apply_step(state, 12345)
            self.assertTrue(1 <= c <= 13 and 0 <= g <= 19)
            self.assertEqual(K.apply_step(state, 260), state)   # a full turn of the 260 count

    def test_syndrome_definition(self):
        rng = random.Random(7)
        for _ in range(3000):
            prev = (rng.randrange(1, 14), rng.randrange(20))
            nxt = (rng.randrange(1, 14), rng.randrange(20))
            step = rng.randrange(-50, 700)
            self.assertEqual(K.step_syndrome(prev, step, nxt),
                             ((nxt[1] - prev[1] - step) % 20, (nxt[0] - prev[0] - step) % 13))

    def test_bad_states_raise(self):
        with self.assertRaises(ValueError):
            K.apply_step((0, 5), 1)
        with self.assertRaises(ValueError):
            K.apply_step((4, 20), 1)
        with self.assertRaises(ValueError):
            K.apply_step((4, 19), DECIMAL)
        with self.assertRaises(ValueError):
            K.step_syndrome((4, 19), 1, (14, 0))
        with self.assertRaises(ValueError):
            K.step_syndrome((4, 19), None, (5, 0))
        with self.assertRaises(ValueError):
            K.apply_step((4,), 1)


class TestDisplacement(unittest.TestCase):
    def test_exhaustive_over_all_260_syndromes(self):
        seen = {}
        for r in range(20):
            for s in range(13):
                d = K.displacement(r, s)
                self.assertTrue(-130 < d <= 130)
                self.assertEqual(d % 20, r)
                self.assertEqual(d % 13, s)
                seen[d] = (r, s)
        self.assertEqual(sorted(seen), list(range(-129, 131)))      # one D per syndrome, all 260 of them

    def test_nearest_zero_and_the_half_turn(self):
        self.assertEqual(K.displacement(0, 0), 0)
        self.assertEqual(K.displacement(10, 0), 130)    # 130 maps to +130, never -130
        self.assertEqual(K.displacement(19, 12), -1)
        self.assertEqual(K.displacement(1, 1), 1)
        self.assertEqual(K.displacement(15, 8), -5)

    def test_inputs_are_congruences(self):
        self.assertEqual(K.displacement(21, 14), K.displacement(1, 1))
        self.assertEqual(K.displacement(-1, -1), -1)
        # r and s are residues, so any integers in the same classes must give the same D, however far out they lie
        for r in range(20):
            for s in range(13):
                for a in (-3, 0, 5, 77):
                    for b in (-4, 0, 9, 123):
                        self.assertEqual(K.displacement(r + 20 * a, s + 13 * b), K.displacement(r, s))


# ================================================================== 3, 4: syndrome decoding
class TestMutationSensitivity(unittest.TestCase):
    """A slip injected into a known-consistent chain must show up as exactly the right kind of syndrome."""

    def expected_verdict(self, delta):
        if delta % 13 == 0 and delta % 20 != 0:
            return 'sign_lane_only'
        if delta % 20 == 0 and delta % 13 != 0:
            return 'coef_lane_only'
        if abs(delta) <= 19:
            return 'single_numeral_slip'
        return 'displacement'

    def test_written_step_off_by_delta_for_every_delta_in_minus_129_to_129(self):
        checked = 0
        for prev in ALL_STATES:
            for true in (0, 236):
                nxt = K.apply_step(prev, true)
                c1, g1 = nxt
                for delta in range(-129, 130):
                    if delta == 0:
                        continue
                    diag = K.diagnose_step(prev, true + delta, nxt)
                    self.assertEqual(diag['D'], -delta)
                    self.assertEqual((diag['r'], diag['s']), ((-delta) % 20, (-delta) % 13))
                    verdict = self.expected_verdict(delta)
                    self.assertEqual(diag['verdict'], verdict)
                    if verdict == 'sign_lane_only':
                        want = [('sign', (g1 + delta) % 20), ('displacement', -delta)]
                    elif verdict == 'coef_lane_only':
                        want = [('coef', (c1 - 1 + delta) % 13 + 1), ('displacement', -delta)]
                    elif verdict == 'single_numeral_slip':
                        want = [('step', true)]                 # step + D is the true step again
                    else:
                        want = [('displacement', -delta)]
                    self.assertEqual(diag['suggestions'], want)
                    checked += 1
        self.assertEqual(checked, 260 * 2 * 258)

    def test_every_verdict_kind_occurs_in_the_sweep(self):
        kinds = {self.expected_verdict(delta) for delta in range(-129, 130) if delta}
        self.assertEqual(kinds, set(VERDICTS) - {'consistent'})

    def test_negative_written_step_is_still_diagnosed(self):
        prev = (4, 19)
        nxt = K.apply_step(prev, 8)
        diag = K.diagnose_step(prev, 8 - 129, nxt)        # written -121
        self.assertEqual(diag['D'], 129)
        self.assertEqual(diag['verdict'], 'displacement')

    def test_sign_glyph_misread_by_k_gives_k_0(self):
        for prev in ALL_STATES:
            for true in (0, 5, 236):
                c1, g1 = K.apply_step(prev, true)
                for amount in range(1, 20):
                    bad = (c1, (g1 + amount) % 20)
                    diag = K.diagnose_step(prev, true, bad)
                    self.assertEqual((diag['r'], diag['s']), (amount, 0))
                    self.assertEqual(diag['verdict'], 'sign_lane_only')
                    self.assertEqual(diag['suggestions'][0], ('sign', g1))      # the right sign comes back
                    kind, d = diag['suggestions'][1]
                    self.assertEqual(kind, 'displacement')
                    self.assertEqual(d, K.displacement(amount, 0))
                    self.assertEqual((d % 20, d % 13), (amount, 0))

    def test_coefficient_misread_by_k_gives_0_k(self):
        for prev in ALL_STATES:
            for true in (0, 5, 236):
                c1, g1 = K.apply_step(prev, true)
                for amount in range(1, 13):
                    bad = ((c1 - 1 + amount) % 13 + 1, g1)
                    diag = K.diagnose_step(prev, true, bad)
                    self.assertEqual((diag['r'], diag['s']), (0, amount))
                    self.assertEqual(diag['verdict'], 'coef_lane_only')
                    self.assertEqual(diag['suggestions'][0], ('coef', c1))      # the right coefficient comes back
                    kind, d = diag['suggestions'][1]
                    self.assertEqual(kind, 'displacement')
                    self.assertEqual((d % 20, d % 13), (0, amount))

    def test_half_turn_of_130_shows_on_the_sign_lane_only(self):
        self.assertEqual(130 % 13, 0)                      # the reason: 130 is a whole number of coefficient turns
        for prev in ALL_STATES:
            for true in (0, 77, 300):
                nxt = K.apply_step(prev, true)
                for delta in (130, -130):
                    diag = K.diagnose_step(prev, true + delta, nxt)
                    self.assertEqual(diag['D'], 130)
                    self.assertEqual((diag['r'], diag['s']), (10, 0))
                    self.assertEqual(diag['verdict'], 'sign_lane_only')
                    self.assertIn(('displacement', 130), diag['suggestions'])

    def test_consistent_link_and_verdict_order(self):
        for prev in ALL_STATES[::7]:
            nxt = K.apply_step(prev, 99)
            diag = K.diagnose_step(prev, 99, nxt)
            self.assertEqual(diag, {'r': 0, 's': 0, 'D': 0, 'verdict': 'consistent', 'suggestions': []})
        # delta 13: |D| is small but only the sign lane moves, so sign_lane_only wins over single_numeral_slip
        prev = (4, 19)
        diag = K.diagnose_step(prev, 99 + 13, K.apply_step(prev, 99))
        self.assertEqual(diag['verdict'], 'sign_lane_only')
        # delta 20: coefficient lane only
        diag = K.diagnose_step(prev, 99 + 20, K.apply_step(prev, 99))
        self.assertEqual(diag['verdict'], 'coef_lane_only')

    def test_no_step_suggestion_when_the_corrected_step_would_be_negative(self):
        prev = (4, 19)
        nxt = K.apply_step(prev, 258)               # consistent steps are 258, -2, 518, ...
        diag = K.diagnose_step(prev, 3, nxt)        # written 3: both lanes off, |D| = 5
        self.assertEqual(diag['D'], -5)
        self.assertEqual(diag['verdict'], 'single_numeral_slip')
        self.assertEqual(diag['suggestions'], [])   # step + D = -2 is not a written number
        diag = K.diagnose_step(prev, 12, nxt)       # written 12: D = -14, step + D = -2 again
        self.assertEqual(diag['suggestions'], [])
        diag = K.diagnose_step(prev, 250, nxt)      # written 250: D = 8, step + D = 258
        self.assertEqual((diag['D'], diag['suggestions']), (8, [('step', 258)]))

    def test_diagnosis_keys(self):
        diag = K.diagnose_step((4, 19), 3, (9, 4))
        self.assertEqual(sorted(diag), sorted(['r', 's', 'D', 'verdict', 'suggestions']))
        assert_pure(self, diag)


class TestDetectionPower(unittest.TestCase):
    def test_every_slip_not_a_multiple_of_260_is_detected(self):
        for prev in ALL_STATES:
            for true in (0, 99):
                nxt = K.apply_step(prev, true)
                for delta in range(-520, 521):
                    syndrome = K.step_syndrome(prev, true + delta, nxt)
                    if delta % 260 != 0:
                        self.assertNotEqual(syndrome, (0, 0), (prev, true, delta))

    def test_a_slip_of_exactly_260_is_invisible_to_both_lanes(self):
        # The one blind spot, stated: 260 = 20 x 13 turns both lanes a whole number of times, so a written step
        # that is off by 260 (or 520, -260, ...) has syndrome (0, 0) and is judged consistent. Nothing in the
        # two lanes can see it; only the page itself (the written total) can.
        for prev in ALL_STATES:
            nxt = K.apply_step(prev, 8)
            for delta in (-520, -260, 260, 520):
                self.assertEqual(K.step_syndrome(prev, 8 + delta, nxt), (0, 0))
                self.assertEqual(K.diagnose_step(prev, 8 + delta, nxt)['verdict'], 'consistent')

    def test_detection_is_exactly_the_non_multiples_of_260(self):
        prev = (4, 19)
        nxt = K.apply_step(prev, 0)
        undetected = [d for d in range(-1300, 1301) if K.step_syndrome(prev, d, nxt) == (0, 0)]
        self.assertEqual(undetected, [-1300 + 260 * i for i in range(11)])


# ================================================================== chain_report
class TestChainReport(unittest.TestCase):
    def prior_chain(self):
        """The earlier session's printed Venus chain, parsed from its log: start state, written readings, steps."""
        with open(LOG_FILE, encoding='utf-8') as fh:
            lines = fh.read().splitlines()
        start = next(ln for ln in lines if 'starting state' in ln)
        coef, sign = re.search(r'read (\d+) (\w+), ', start).groups()
        states = [(int(coef), SIGNS.index(sign))]
        steps = []
        row = re.compile(r'^   F(\d+)  (\d)\s+(\d+)\s+(\d+)\s+\|\s+(\d+) (\w+)\s+(\d+ \w+)\s+(\d+)$')
        for ln in lines:
            m = row.match(ln)
            if m:
                steps.append(int(m.group(3)))
                states.append((int(m.group(5)), SIGNS.index(m.group(6))))
        return states, steps

    def test_prior_session_chain_is_all_consistent(self):
        states, steps = self.prior_chain()
        self.assertEqual((len(states), len(steps)), (21, 20))
        self.assertEqual(states[0], (1, 19))
        rep = K.chain_report(states, steps)
        self.assertEqual(len(rep['per_step']), 20)
        self.assertEqual(rep['counts'], {'consistent': 20, 'sign_lane_only': 0, 'coef_lane_only': 0,
                                         'single_numeral_slip': 0, 'displacement': 0})
        for i, diag in enumerate(rep['per_step']):
            self.assertEqual(diag, K.diagnose_step(states[i], steps[i], states[i + 1]))
        assert_pure(self, rep)

    def test_a_misread_coefficient_in_the_middle_flags_the_two_links_around_it(self):
        states, steps = self.prior_chain()
        c, g = states[7]
        states[7] = (c % 13 + 1, g)                                  # coefficient read one too high
        rep = K.chain_report(states, steps)
        self.assertEqual(rep['counts']['consistent'], 18)
        self.assertEqual(rep['counts']['coef_lane_only'], 2)
        flagged = [i for i, d in enumerate(rep['per_step']) if d['verdict'] != 'consistent']
        self.assertEqual(flagged, [6, 7])                            # into state 7 and out of it
        into, out = rep['per_step'][6], rep['per_step'][7]
        self.assertEqual((into['r'], into['s']), (0, 1))
        self.assertEqual((out['r'], out['s']), (0, 12))              # equal and opposite: the signature of one bad state
        self.assertEqual(into['suggestions'][0], ('coef', c))        # the first suggestion restores the true reading

    def test_a_numeral_slip_in_a_written_step_flags_one_link(self):
        states, steps = self.prior_chain()
        steps[3] += 5                                               # 8 read as 13
        rep = K.chain_report(states, steps)
        self.assertEqual(rep['counts']['consistent'], 19)
        self.assertEqual(rep['counts']['single_numeral_slip'], 1)
        diag = rep['per_step'][3]
        self.assertEqual((diag['D'], diag['suggestions']), (-5, [('step', 8)]))

    def test_counts_always_list_every_verdict_and_add_up(self):
        states, steps = self.prior_chain()
        rep = K.chain_report(states, steps)
        self.assertEqual(sorted(rep['counts']), sorted(VERDICTS))
        self.assertEqual(sum(rep['counts'].values()), len(steps))
        self.assertEqual(K.chain_report([(4, 19)], []), {'per_step': [], 'counts': {v: 0 for v in VERDICTS}})

    def test_length_mismatch_raises(self):
        with self.assertRaises(ValueError):
            K.chain_report([(4, 19), (5, 0)], [1, 2])
        with self.assertRaises(ValueError):
            K.chain_report([(4, 19), (5, 0), (6, 1)], [1])
        with self.assertRaises(ValueError):
            K.chain_report([], [])


# ================================================================== 5: exact tail and shuffle control
def brute_tail(n, k, a, b):
    """P(at least k successes in n trials of a over b) by listing every outcome, as a reduced fraction."""
    num = 0
    for outcome in itertools.product((0, 1), repeat=n):
        if sum(outcome) >= k:
            weight = 1
            for o in outcome:
                weight *= a if o else b - a
            num += weight
    den = b ** n
    g = gcd(num, den)
    return (num // g, den // g)


class TestBinomTailExact(unittest.TestCase):
    def test_against_brute_force_sums(self):
        for a, b in ((1, 260), (1, 2), (3, 7), (0, 5), (5, 5), (2, 9), (6, 8), (13, 260)):
            for n in range(0, 10):
                for k in range(-1, n + 2):
                    self.assertEqual(K.binom_tail_exact(n, k, a, b), brute_tail(n, k, a, b), (n, k, a, b))

    def test_known_values(self):
        self.assertEqual(K.binom_tail_exact(1, 1, 1, 260), (1, 260))
        self.assertEqual(K.binom_tail_exact(2, 1, 1, 2), (3, 4))
        self.assertEqual(K.binom_tail_exact(20, 20, 1, 260), (1, 260 ** 20))
        self.assertEqual(K.binom_tail_exact(5, 0, 1, 3), (1, 1))
        self.assertEqual(K.binom_tail_exact(5, 6, 1, 3), (0, 1))
        self.assertEqual(K.binom_tail_exact(3, 2, 1, 2), (1, 2))

    def test_result_is_a_reduced_fraction_of_integers(self):
        for n, k, a, b in ((20, 3, 1, 260), (12, 2, 6, 260), (30, 1, 1, 260), (7, 4, 2, 4)):
            num, den = K.binom_tail_exact(n, k, a, b)
            self.assertEqual(gcd(num, den), 1)
            self.assertTrue(type(num) is int and type(den) is int and den >= 1)

    def test_the_tail_decreases_as_k_grows(self):
        previous = None
        for k in range(0, 14):
            num, den = K.binom_tail_exact(12, k, 1, 260)
            if previous is not None:
                self.assertTrue(num * previous[1] <= previous[0] * den)
            previous = (num, den)

    def test_bad_arguments_raise(self):
        for args in ((-1, 0, 1, 2), (3, 1, 1, 0), (3, 1, 3, 2), (3, 1, -1, 2), (3, 1, 1, -2)):
            with self.assertRaises(ValueError):
                K.binom_tail_exact(*args)
        with self.assertRaises(ValueError):
            K.binom_tail_exact(3, 1, DECIMAL, 2)


class TestShuffleControl(unittest.TestCase):
    STEPS12 = [3, 17, 29, 58, 101, 144, 201, 236, 250, 8, 90, 13]       # distinct residues mod 260

    def chain12(self):
        return chain_from((4, 19), self.STEPS12), list(self.STEPS12)

    def replicate(self, states, steps, trials, seed):
        """The documented algorithm, restated: a fresh copy of the steps shuffled by one Random(seed) per trial."""
        rng = random.Random(seed)
        histogram, identity = {}, 0
        for _ in range(trials):
            perm = list(steps)
            rng.shuffle(perm)
            hits = sum(1 for i in range(len(steps)) if K.step_syndrome(states[i], perm[i], states[i + 1]) == (0, 0))
            histogram[hits] = histogram.get(hits, 0) + 1
            identity += perm == steps
        return dict(sorted(histogram.items())), identity

    def test_consistent_chain_of_12_links_with_distinct_steps(self):
        states, steps = self.chain12()
        res = K.shuffle_control(states, steps, 3000, 20261226)
        self.assertEqual(sorted(res), sorted(['observed', 'trials', 'at_least', 'histogram', 'one_step_null',
                                              'exact_tail']))
        self.assertEqual(res['observed'], 12)
        self.assertEqual(res['trials'], 3000)
        self.assertEqual(res['one_step_null'], (1, 260))
        self.assertEqual(res['exact_tail'], K.binom_tail_exact(12, 12, 1, 260))
        self.assertEqual(res['exact_tail'], (1, 260 ** 12))
        histogram, identity = self.replicate(states, steps, 3000, 20261226)
        self.assertEqual(res['histogram'], histogram)
        # with distinct steps a position is consistent only when it holds its own step, so a count of 12 can
        # only be the identity arrangement (and 11 can never happen)
        self.assertEqual(res['at_least'], identity)
        self.assertEqual(res['at_least'], res['histogram'].get(12, 0))
        self.assertNotIn(11, res['histogram'])
        self.assertEqual(sum(res['histogram'].values()), 3000)
        assert_pure(self, res)

    def test_fixed_seed_is_deterministic_and_seed_matters(self):
        states, steps = self.chain12()
        first = K.shuffle_control(states, steps, 500, 5)
        second = K.shuffle_control(states, steps, 500, 5)
        self.assertEqual(first, second)
        self.assertEqual(first['histogram'], second['histogram'])
        other = K.shuffle_control(states, steps, 500, 6)
        self.assertNotEqual(first['histogram'], other['histogram'])

    def test_identity_is_found_when_it_is_likely(self):
        states = chain_from((1, 0), [4, 9, 15])
        steps = [4, 9, 15]
        res = K.shuffle_control(states, steps, 600, 11)
        histogram, identity = self.replicate(states, steps, 600, 11)
        self.assertGreater(identity, 0)                 # 1 in 6 arrangements, so the sample holds some
        self.assertEqual((res['observed'], res['at_least'], res['histogram']), (3, identity, histogram))
        self.assertEqual(res['exact_tail'], (1, 260 ** 3))

    def test_chain_with_repeated_steps_counts_every_arrangement_that_keeps_all_links(self):
        steps = [236, 90, 250, 8] * 5
        states = chain_from((1, 19), steps)
        res = K.shuffle_control(states, steps, 4000, 99)
        self.assertEqual(res['observed'], 20)
        rng = random.Random(99)
        keeping = 0
        for _ in range(4000):
            perm = list(steps)
            rng.shuffle(perm)
            keeping += all((perm[i] - steps[i]) % 260 == 0 for i in range(20))
        self.assertEqual(res['at_least'], keeping)

    def test_a_chain_with_a_slip_has_a_lower_observed_count(self):
        states, steps = self.chain12()
        bad = list(steps)
        bad[4] += 7
        res = K.shuffle_control(states, bad, 300, 3)
        self.assertEqual(res['observed'], 11)
        self.assertEqual(res['exact_tail'], K.binom_tail_exact(12, 11, 1, 260))
        self.assertEqual(res['at_least'], sum(n for hits, n in res['histogram'].items() if hits >= 11))

    def test_zero_trials(self):
        states, steps = self.chain12()
        res = K.shuffle_control(states, steps, 0, 1)
        self.assertEqual((res['trials'], res['at_least'], res['histogram']), (0, 0, {}))

    def test_bad_arguments_raise(self):
        states, steps = self.chain12()
        with self.assertRaises(ValueError):
            K.shuffle_control(states[:-1], steps, 10, 1)
        with self.assertRaises(ValueError):
            K.shuffle_control(states, steps, -1, 1)
        with self.assertRaises(ValueError):
            K.shuffle_control(states, steps, DECIMAL, 1)
        with self.assertRaises(ValueError):
            K.shuffle_control(states, steps, 10, DECIMAL)


# ================================================================== 6: numerals and places
class TestNumeralsAndPlaces(unittest.TestCase):
    def test_numeral_values(self):
        seen = set()
        for bars in range(4):
            for dots in range(5):
                if bars == 0 and dots == 0:
                    continue
                self.assertEqual(K.numeral(bars, dots), 5 * bars + dots)
                seen.add(K.numeral(bars, dots))
        self.assertEqual(seen, set(range(1, 20)))
        self.assertEqual(K.numeral(2, 3), 13)
        self.assertEqual(K.numeral(3, 4), 19)
        self.assertEqual(K.numeral(1, 3), 8)

    def test_the_shell_glyph_is_zero(self):
        self.assertEqual(K.numeral(0, 0, shell=True), 0)
        self.assertEqual(K.numeral(0, 0, True), 0)

    def test_blank_without_the_shell_raises(self):
        with self.assertRaises(ValueError):
            K.numeral(0, 0)
        with self.assertRaises(ValueError):
            K.numeral(0, 0, shell=False)

    def test_four_bars_and_five_dots_raise(self):
        for args in ((4, 0), (4, 4), (0, 5), (3, 5), (1, 5), (5, 0)):
            with self.assertRaises(ValueError):
                K.numeral(*args)

    def test_out_of_range_and_contradictory_raise(self):
        for args in ((-1, 0), (0, -1), (-1, -1), (10, 10)):
            with self.assertRaises(ValueError):
                K.numeral(*args)
        for args in ((1, 0, True), (0, 1, True), (3, 4, True)):
            with self.assertRaises(ValueError):
                K.numeral(*args)

    def test_non_integers_raise(self):
        for bad in (DECIMAL, '1', None, True, [1]):
            with self.assertRaises(ValueError):
                K.numeral(bad, 0)
            with self.assertRaises(ValueError):
                K.numeral(0, bad)
        with self.assertRaises(ValueError):
            K.numeral(0, 0, shell='yes')

    def test_place_value_examples(self):
        self.assertEqual(K.place_value([9, 9, 9, 16, 0]), 1364360)
        self.assertEqual(K.place_value([11, 16]), 236)
        self.assertEqual(K.place_value([1, 11, 4]), 584)
        self.assertEqual(K.place_value([8, 2, 0]), 2920)
        self.assertEqual(K.place_value([0]), 0)
        self.assertEqual(K.place_value([19]), 19)
        self.assertEqual(K.place_value((4, 10)), 90)
        self.assertEqual(K.place_value([12, 10]), 250)

    def test_instruction_example_1_9_4_is_544_not_584(self):
        # The task text lists [1, 9, 4] = 584. Under the stated weights 1, 20, 360 that list is 360 + 180 + 4 = 544;
        # 584 is [1, 11, 4] (360 + 220 + 4). The weights are right and one digit of the example was mis-copied, so the
        # kit follows the weights, and the example in the tests above is the corrected one.
        self.assertEqual(K.place_value([1, 9, 4]), 544)
        self.assertNotEqual(K.place_value([1, 9, 4]), 584)

    def test_place_weights(self):
        weights = [1, 20, 360, 7200, 144000, 2880000, 57600000, 1152000000]
        for i, w in enumerate(weights):
            self.assertEqual(K.place_value([1] + [0] * i), w)

    def test_place_value_refuses_bad_digits(self):
        for bad in ([], [20], [-1], [1, 20], ['1'], [DECIMAL], [True], 5, None):
            with self.assertRaises(ValueError):
                K.place_value(bad)

    def test_place_digits_examples(self):
        self.assertEqual(K.place_digits(1364360), [9, 9, 9, 16, 0])
        self.assertEqual(K.place_digits(236), [11, 16])
        self.assertEqual(K.place_digits(584), [1, 11, 4])
        self.assertEqual(K.place_digits(2920), [8, 2, 0])
        self.assertEqual(K.place_digits(0), [0])
        self.assertEqual(K.place_digits(19), [19])
        self.assertEqual(K.place_digits(20), [1, 0])
        self.assertEqual(K.place_digits(359), [17, 19])
        self.assertEqual(K.place_digits(360), [1, 0, 0])

    def test_place_digits_refuses_bad_values(self):
        for bad in (-1, DECIMAL, '5', None, True):
            with self.assertRaises(ValueError):
                K.place_digits(bad)

    def canonical_places(self, rng):
        """A digit list in canonical form: second place 0 to 17, other places 0 to 19, no leading zero."""
        count = rng.randrange(1, 9)
        top = count - 1
        base = 18 if top == 1 else 20
        digits = [rng.randrange(base) if top == 0 else 1 + rng.randrange(base - 1)]
        for pos in range(top - 1, -1, -1):
            digits.append(rng.randrange(18 if pos == 1 else 20))
        return digits

    def test_place_digits_of_place_value_is_the_identity_on_5000_digit_lists(self):
        rng = random.Random(584)
        for _ in range(5000):
            x = self.canonical_places(rng)
            self.assertEqual(K.place_digits(K.place_value(x)), x)

    def test_place_value_of_place_digits_is_the_identity_on_5000_integers(self):
        rng = random.Random(2920)
        values = list(range(3000)) + [rng.randrange(20 ** rng.randrange(1, 10)) for _ in range(2000)]
        self.assertEqual(len(values), 5000)
        for n in values:
            digits = K.place_digits(n)
            self.assertEqual(K.place_value(digits), n)
            self.assertTrue(all(0 <= d <= 19 for d in digits))
            self.assertTrue(digits[0] != 0 or digits == [0])


# ================================================================== 7: the contract
class TestContractLoading(unittest.TestCase):
    def test_default_path_and_overrides(self):
        with mock.patch.dict(os.environ):
            os.environ.pop('TOTO_REPO', None)
            self.assertEqual(K.DEFAULT_REPO, '/home/user/skyelabz210/theory-of-the-one')
            self.assertEqual(K.contract_path(), '/home/user/skyelabz210/theory-of-the-one/AGENTS.md')
            os.environ['TOTO_REPO'] = os.path.join(os.sep, 'somewhere', 'else')
            self.assertEqual(K.contract_path(), os.path.join(os.sep, 'somewhere', 'else', 'AGENTS.md'))
            explicit = os.path.join(os.sep, 'explicit')
            self.assertEqual(K.contract_path(explicit), os.path.join(explicit, 'AGENTS.md'))

    def test_module_is_the_contract_run_verbatim(self):
        ct = K.load_contract()
        self.assertEqual(ct.__name__, 'cram_instance_contract')
        self.assertEqual(ct.M, 30030)
        self.assertEqual(tuple(ct.S6), (2, 3, 5, 7, 11, 13))
        for name in ('Config', 'State', 'run_controls', 'ContractViolation'):
            self.assertTrue(hasattr(ct, name), name)
        with open(K.contract_path(), encoding='utf-8') as fh:
            text = fh.read()
        self.assertTrue(text.lstrip().startswith('"""CRAM INSTANCE CONTRACT'))
        self.assertIn(ct.__doc__.strip()[:60], text)     # the file's own docstring, so the file was executed as written
        self.assertIs(K.load_contract(), ct)             # same source, same module: the gate result stays valid

    def test_toto_repo_override_is_read_and_executed(self):
        with open(K.contract_path(), encoding='utf-8') as fh:
            source = fh.read()
        with tempfile.TemporaryDirectory() as folder:
            with open(os.path.join(folder, 'AGENTS.md'), 'w', encoding='utf-8') as fh:
                fh.write(source + '\nKIT_MARKER = 12345\n')
            with mock.patch.dict(os.environ, {'TOTO_REPO': folder}):
                from_env = K.load_contract()
            self.assertEqual(from_env.KIT_MARKER, 12345)
            self.assertEqual(K.load_contract(repo=folder).KIT_MARKER, 12345)
            self.assertFalse(hasattr(K.load_contract(), 'KIT_MARKER'))   # the default contract is untouched

    def test_missing_contract_raises(self):
        with tempfile.TemporaryDirectory() as folder:
            with self.assertRaises(FileNotFoundError):
                K.load_contract(repo=folder)


class TestDresdenConfig(unittest.TestCase):
    def test_declared_configuration(self):
        ct = K.load_contract()
        cfg = K.dresden_config(ct)
        self.assertEqual(tuple(cfg.sisters), (34, 57, 115, 203, 341, 481, 584))
        self.assertEqual(tuple(cfg.extension), (17, 19))
        self.assertEqual(cfg.covering(73), 584)          # the dependent register rides on sister 584
        for target in (260, 365, 584, 2920, 18980, 37960):
            self.assertEqual(cfg.covering(target), 584)
        self.assertEqual(584 // gcd(ct.M, 584), 292)
        self.assertEqual(292, 4 * 73)

    def test_other_configurations_are_refused_by_the_instruments(self):
        ct = K.load_contract()
        other = ct.Config(sisters=(34, 57, 115, 203, 341, 481), extension=())
        with self.assertRaises(ValueError):
            K.k_read_260(4, 19, cfg=other)
        with self.assertRaises(ValueError):
            K.venus_rows(cfg=other)
        with self.assertRaises(ValueError):
            K.setup_report(cfg=other)


class TestGate(unittest.TestCase):
    def test_run_gate_on_the_real_contract(self):
        rep = K.run_gate()
        self.assertIs(rep['T05 incompatible pair refused'], True)
        self.assertIs(rep['T08b single-tray step refused'], True)
        self.assertIs(rep['O8 foreign splice refused'], True)
        got, total = rep['T03f off-by-one caught'].split('/')
        self.assertEqual(got, total)                     # n of n
        self.assertGreater(int(total), 0)
        self.assertEqual(rep['oracle (transduction, boundary read)'], 'agree')
        self.assertEqual(rep['distinct primary tuples'], 30030)
        assert_pure(self, rep)

    def test_run_gate_is_cached_per_process_and_returns_copies(self):
        fake = FakeContract(lambda cfg: dict(GOOD_REPORT))
        first = K.run_gate(fake)
        second = K.run_gate(fake)
        self.assertEqual(fake.calls, 1)
        self.assertEqual(first, second)
        first['T05 incompatible pair refused'] = False       # a caller changing its copy
        self.assertIs(K.run_gate(fake)['T05 incompatible pair refused'], True)
        self.assertEqual(fake.calls, 1)
        real = K.load_contract()
        self.assertEqual(K.run_gate(), K.run_gate(real))

    def test_any_failure_raises_and_is_not_cached(self):
        real = K.load_contract()

        def failing(cfg):
            raise real.ContractViolation('control T05 failed: scripted')
        fake = FakeContract(failing)
        for attempt in (1, 2):
            with self.assertRaises(real.ContractViolation):
                K.run_gate(fake)
            self.assertEqual(fake.calls, attempt)

    def test_a_report_that_does_not_show_every_control_passing_raises(self):
        real = K.load_contract()
        broken = [
            {k: v for k, v in GOOD_REPORT.items() if k != 'T05 incompatible pair refused'},
            dict(GOOD_REPORT, **{'T05 incompatible pair refused': False}),
            dict(GOOD_REPORT, **{'T08b single-tray step refused': False}),
            dict(GOOD_REPORT, **{'O8 foreign splice refused': 'yes'}),
            dict(GOOD_REPORT, **{'T03f off-by-one caught': '9/10'}),
            dict(GOOD_REPORT, **{'T03f off-by-one caught': '0/0'}),
            dict(GOOD_REPORT, **{'T03f off-by-one caught': 'all'}),
            dict(GOOD_REPORT, **{'oracle (transduction, boundary read)': 'disagree'}),
            dict(GOOD_REPORT, **{'distinct primary tuples': 30029}),
        ]
        for report in broken:
            fake = FakeContract(lambda cfg, report=report: report)
            with self.assertRaises(real.ContractViolation):
                K.run_gate(fake)

    def test_instruments_do_not_read_until_the_controls_pass(self):
        real = K.load_contract()

        def failing(cfg):
            raise real.ContractViolation('control T05 failed: scripted')
        fake = FakeContract(failing)
        with self.assertRaises(real.ContractViolation):
            K.k_read_260(4, 19, ct=fake)
        with self.assertRaises(real.ContractViolation):
            K.venus_rows(ct=fake)
        with self.assertRaises(real.ContractViolation):
            K.setup_report(ct=fake)


class TestKRead(unittest.TestCase):
    def test_k_read_260_agrees_with_the_contract_on_20_sampled_pairs(self):
        ct = K.load_contract()
        cfg = K.dresden_config(ct)
        pairs = [((5 * i) % 13 + 1, (7 * i + 3) % 20) for i in range(20)]
        self.assertEqual(len(set(pairs)), 20)
        for coef, sign in pairs:
            t = K.k_read_260(coef, sign)
            self.assertEqual(K.k_read_260(coef, sign, ct, cfg), t)
            self.assertEqual(ct.State.ingest(cfg, t, 'kit-test', 0).transduce(260), t)
            self.assertEqual(K.name260(t), (coef, sign))
            self.assertEqual(t, K.position260(coef, sign))

    def test_k_read_260_agrees_with_the_contract_on_all_260_pairs(self):
        ct = K.load_contract()
        cfg = K.dresden_config(ct)
        seen = set()
        for coef, sign in ALL_STATES:
            t = K.k_read_260(coef, sign, ct, cfg)
            self.assertEqual(ct.State.ingest(cfg, t, 'kit-test', 1).transduce(260), t)
            seen.add(t)
        self.assertEqual(seen, set(range(260)))

    def test_k_read_260_raises_when_the_contract_disagrees(self):
        real = K.load_contract()

        class LyingState:
            @classmethod
            def ingest(cls, cfg, x, source, event):
                return cls()

            def transduce(self, b):
                return 7                                  # position 0 is read as 7

        fake = FakeContract(lambda cfg: dict(GOOD_REPORT), state=LyingState)
        with self.assertRaises(real.ContractViolation):
            K.k_read_260(4, 19, ct=fake)

    def test_setup_report_matches_the_prior_session_setup_lines(self):
        rep = K.setup_report()
        with open(LOG_FILE, encoding='utf-8') as fh:
            lines = fh.read().splitlines()
        guards = ast.literal_eval(re.search(r'lanes they guard: (\{.*?\}) \|', lines[0]).group(1))
        readable = ast.literal_eval(re.search(r'one sister: (\{.*\})$', lines[1]).group(1))
        self.assertEqual(rep['guards'], guards)
        self.assertEqual(rep['readable_through'], readable)
        self.assertEqual(rep['primary'], (2, 3, 5, 7, 11, 13))
        self.assertEqual(rep['M'], 30030)
        self.assertEqual(rep['extension'], (17, 19))
        self.assertEqual(rep['sisters'], (34, 57, 115, 203, 341, 481, 584))
        self.assertEqual(rep['d'], {34: 2, 57: 3, 115: 5, 203: 7, 341: 11, 481: 13, 584: 2})
        self.assertEqual(rep['dependent_register'], {'prime': 73, 'sister': 584, 'reduced_modulus': 292,
                                                     'cofactor': 4})
        self.assertEqual(rep['controls'], K.run_gate())
        assert_pure(self, rep)


# ================================================================== 8: regression oracle
def log_table_lines():
    with open(LOG_FILE, encoding='utf-8') as fh:
        return [ln for ln in fh.read().splitlines() if re.match(r'^   F(46|47|48|49|50)  ', ln)]


class TestRegressionOracle(unittest.TestCase):
    FORMAT = '   F%d  %d   %3d  %4d  | %2d %-7s %-10s %3d'

    def test_rows_equal_the_prior_session_table_line_for_line(self):
        rows = K.venus_rows()
        want = log_table_lines()
        self.assertEqual(len(rows), 20)
        self.assertEqual(len(want), 20)
        self.assertEqual([self.FORMAT % row for row in rows], want)

    def test_row_shape(self):
        rows = K.venus_rows()
        kinds = (int, int, int, int, int, str, str, int)
        for row in rows:
            self.assertEqual(len(row), 8)
            self.assertEqual(tuple(type(x) for x in row), kinds)
        self.assertEqual(rows[0], (46, 1, 236, 236, 3, 'Cib', '9 Zac', 236))
        self.assertEqual(rows[3], (46, 4, 8, 584, 13, 'Kan', '12 Yax', 0))
        self.assertEqual(rows[-1], (50, 4, 8, 2920, 9, 'Ahau', '18 Kayab', 0))
        self.assertEqual([(r[0], r[1]) for r in rows], [(46 + i // 4, i % 4 + 1) for i in range(20)])

    def test_written_numerals_steps_and_totals(self):
        base = K.place_value([9, 9, 9, 16, 0])
        self.assertEqual(base, 1364360)
        steps = [K.place_value([11, 16]), K.place_value([4, 10]), K.place_value([12, 10]), K.numeral(1, 3)]
        self.assertEqual(steps, [236, 90, 250, 8])
        self.assertEqual(sum(steps), K.place_value([1, 11, 4]))     # the four steps of a page make 584
        rows = K.venus_rows()
        self.assertEqual([r[2] for r in rows], steps * 5)
        running = 0
        for row in rows:                                            # verification only
            running += row[2]
            self.assertEqual(row[3], running)
        self.assertEqual(rows[-1][3], K.place_value([8, 2, 0]))     # 2920 after five pages

    def test_rows_against_an_independent_number_line_oracle(self):
        base = K.place_value([9, 9, 9, 16, 0])
        for page, col, step, total, coef, sign, haab, place in K.venus_rows():
            x = base + total                                        # verification only
            self.assertEqual((coef, SIGNS.index(sign)), K.name260(x % 260))
            yy = (x % 365 + 348) % 365                              # day 0 is 4 Ahau 8 Cumku: 17 x 20 + 8 = 348
            self.assertEqual(haab, '%d %s' % (yy % 20, MONTHS[yy // 20]))
            self.assertEqual(place, total % 584)

    def test_venus_rows_is_repeatable(self):
        self.assertEqual(K.venus_rows(), K.venus_rows())


# ================================================================== rank_completions
def random_chain(rng, n):
    start = (rng.randrange(1, 14), rng.randrange(20))
    steps = [rng.randrange(0, 520) for _ in range(n)]
    return chain_from(start, steps), steps


def candidate_lists(rng, truth_states, truth_steps, extra):
    """Candidate lists that all hold the truth, at a random place, with decoys (some of them also consistent)."""
    s_lists, d_lists = [], []
    for st in truth_states:
        pool = [st]
        for _ in range(rng.randrange(0, extra + 1)):
            decoy = (rng.randrange(1, 14), rng.randrange(20))
            if decoy not in pool:
                pool.append(decoy)
        rng.shuffle(pool)
        s_lists.append(pool)
    for d in truth_steps:
        pool = [d]
        for _ in range(rng.randrange(0, extra + 1)):
            decoy = rng.choice((d + 260, d + 20, d + 13, rng.randrange(0, 520)))
            if decoy not in pool:
                pool.append(decoy)
        rng.shuffle(pool)
        d_lists.append(pool)
    return s_lists, d_lists


def brute_rank(S, D):
    n = len(D)
    spaces = []
    for j in range(n):
        spaces.append(range(len(S[j])))
        spaces.append(range(len(D[j])))
    spaces.append(range(len(S[n])))
    found = []
    for combo in itertools.product(*spaces):
        if all(K.step_syndrome(S[j][combo[2 * j]], D[j][combo[2 * j + 1]], S[j + 1][combo[2 * j + 2]]) == (0, 0)
               for j in range(n)):
            found.append((sum(1 for x in combo if x != 0), combo))
    found.sort()
    return found


class TestRankCompletions(unittest.TestCase):
    def test_matches_brute_force_on_random_instances(self):
        rng = random.Random(1226)
        several = 0
        for _ in range(150):
            n = rng.randrange(1, 4)
            states, steps = random_chain(rng, n)
            S, D = candidate_lists(rng, states, steps, 2)
            want = brute_rank(S, D)
            self.assertTrue(want)                                   # the planted chain is always among them
            several += len(want) > 1
            got = K.rank_completions(S, D, 10 ** 6)
            self.assertEqual([(r['cost'], tuple(r['choices'])) for r in got], want)
            for limit in (1, 2, 3):
                self.assertEqual(K.rank_completions(S, D, limit), got[:limit])
        self.assertGreater(several, 3)                              # the sweep does meet ties and several completions

    def test_every_result_is_a_consistent_chain_that_states_what_it_changed(self):
        rng = random.Random(77)
        for _ in range(60):
            n = rng.randrange(1, 5)
            states, steps = random_chain(rng, n)
            S, D = candidate_lists(rng, states, steps, 2)
            results = K.rank_completions(S, D, 25)
            costs = [r['cost'] for r in results]
            self.assertEqual(costs, sorted(costs))
            for r in results:
                self.assertEqual(sorted(r), sorted(['cost', 'states', 'steps', 'changes', 'choices']))
                self.assertEqual(len(r['states']), n + 1)
                self.assertEqual(len(r['steps']), n)
                for j in range(n):
                    self.assertEqual(K.step_syndrome(r['states'][j], r['steps'][j], r['states'][j + 1]), (0, 0))
                self.assertEqual(r['cost'], len(r['changes']))
                self.assertEqual(r['cost'], sum(1 for x in r['choices'] if x != 0))
                for kind, index, first, proposed in r['changes']:
                    if kind == 'state':
                        self.assertEqual((first, proposed), (S[index][0], r['states'][index]))
                    else:
                        self.assertEqual((first, proposed), (D[index][0], r['steps'][index]))
                    self.assertNotEqual(first, proposed)
                changed_states = {i for kind, i, _, _ in r['changes'] if kind == 'state'}
                changed_steps = {i for kind, i, _, _ in r['changes'] if kind == 'step'}
                for i in range(n + 1):
                    if i not in changed_states:
                        self.assertEqual(r['states'][i], S[i][0])
                for j in range(n):
                    if j not in changed_steps:
                        self.assertEqual(r['steps'][j], D[j][0])
                assert_pure(self, r)

    def test_first_choices_that_already_agree_come_first_at_cost_zero(self):
        states, steps = random_chain(random.Random(5), 4)
        S = [[st, (1 + st[0] % 13, st[1])] for st in states]
        D = [[d, d + 1] for d in steps]
        best = K.rank_completions(S, D, 3)[0]
        self.assertEqual((best['cost'], best['changes']), (0, []))
        self.assertEqual(best['states'], states)
        self.assertEqual(best['steps'], steps)

    def test_a_misread_sign_glyph_is_proposed_back(self):
        steps = [236, 90, 250, 8, 236, 90]
        truth = chain_from((1, 19), steps)
        first = list(truth)
        wrong = (truth[3][0], (truth[3][1] + 1) % 20)               # state 3 read one sign too high
        first[3] = wrong
        S = [[st] for st in first]
        S[3] = [wrong, truth[3]]                                    # the reader lists the true reading second
        D = [[d] for d in steps]
        results = K.rank_completions(S, D, 5)
        self.assertEqual(len(results), 1)
        self.assertEqual(results[0]['cost'], 1)
        self.assertEqual(results[0]['changes'], [('state', 3, wrong, truth[3])])
        self.assertEqual(results[0]['states'], truth)
        self.assertEqual(S[3], [wrong, truth[3]])                   # the reads themselves are untouched

    def test_a_misread_step_numeral_is_proposed_back(self):
        steps = [236, 90, 250, 8, 236]
        truth = chain_from((1, 19), steps)
        D = [[d] for d in steps]
        D[2] = [255, 250]                                           # 250 read as 255; the true value is the second
        S = [[st] for st in truth]
        results = K.rank_completions(S, D, 5)
        self.assertEqual([r['changes'] for r in results], [[('step', 2, 255, 250)]])

    def test_no_completion_gives_an_empty_list(self):
        S = [[(4, 19)], [(9, 4)]]
        D = [[3, 4, 6]]                                              # only a step of 5 (or 265, ...) links these two
        self.assertEqual(K.rank_completions(S, D, 10), [])
        D = [[3, 4, 6, 265]]                                         # 265 is 5 plus a full turn of the 260 count
        self.assertEqual([r['steps'] for r in K.rank_completions(S, D, 10)], [[265]])

    def test_limit_zero_and_single_state(self):
        S = [[(4, 19), (5, 0), (6, 1)]]
        self.assertEqual(K.rank_completions(S, [], 0), [])
        got = K.rank_completions(S, [], 2)
        self.assertEqual([r['states'] for r in got], [[(4, 19)], [(5, 0)]])
        self.assertEqual([r['cost'] for r in got], [0, 1])

    def test_duplicates_are_listed_once_and_inputs_are_never_changed(self):
        rng = random.Random(9)
        states, steps = random_chain(rng, 3)
        S, D = candidate_lists(rng, states, steps, 2)
        S[1] = S[1] + [S[1][0]]                                     # a repeated reading
        before = (json.dumps(S), json.dumps(D))
        results = K.rank_completions(S, D, 50)
        self.assertEqual((json.dumps(S), json.dumps(D)), before)
        S_clean = [list(dict.fromkeys(c)) for c in S]
        self.assertEqual(results, K.rank_completions(S_clean, D, 50))
        results[0]['states'].append('mutated')                      # a caller editing a proposal ...
        self.assertEqual(K.rank_completions(S, D, 50)[0]['states'][-1], states[-1])   # ... changes nothing

    def test_a_repeated_reading_on_the_true_first_choice_costs_nothing(self):
        # The repeat sits on the reading that lies on the consistent chain, so a version that kept both copies would
        # charge the chain one change for 'choosing the second copy' and would list the same chain twice.
        steps = [3, 17, 29]
        truth = chain_from((4, 19), steps)
        decoy = (1, 1) if truth[2] != (1, 1) else (2, 2)
        S = [[truth[0]], [truth[1], truth[1]], [truth[2], decoy, truth[2]], [truth[3], truth[3]]]
        D = [[3, 3, 263], [17, 17], [29, 29]]            # 263 is 3 plus a full turn: the same link, a different numeral
        results = K.rank_completions(S, D, 50)
        self.assertEqual(results[0]['cost'], 0)
        self.assertEqual(results[0]['states'], truth)
        self.assertEqual(results[0]['steps'], steps)
        self.assertEqual(results[0]['choices'], (0,) * 7)
        self.assertEqual(results[0]['changes'], [])
        clean = K.rank_completions([[truth[0]], [truth[1]], [truth[2], decoy], [truth[3]]], [[3, 263], [17], [29]], 50)
        self.assertEqual(results, clean)
        seen = [(tuple(r['states']), tuple(r['steps'])) for r in results]
        self.assertEqual(len(seen), len(set(seen)), 'the same chain was listed twice')
        self.assertEqual([r['steps'] for r in results], [[3, 17, 29], [263, 17, 29]])
        self.assertEqual([r['cost'] for r in results], [0, 1])

    def test_pruning_keeps_large_candidate_sets_cheap(self):
        steps = [3, 17, 29, 58, 101, 144, 201, 236, 250, 8, 90, 13]
        truth = chain_from((4, 19), steps)
        S = []
        for st in truth:
            S.append([st] + [x for x in ALL_STATES if x != st])        # all 260 readings are candidates everywhere
        D = [[d, d + 1, d + 2, d + 3, d + 4] for d in steps]
        results = K.rank_completions(S, D, 5)
        self.assertEqual(len(results), 5)
        self.assertEqual(results[0]['cost'], 0)
        self.assertEqual(results[0]['states'], truth)
        costs = [r['cost'] for r in results]
        self.assertEqual(costs, sorted(costs))

    def test_bad_arguments_raise(self):
        with self.assertRaises(ValueError):
            K.rank_completions([[(4, 19)], [(5, 0)]], [], 3)         # two states need one step
        with self.assertRaises(ValueError):
            K.rank_completions([[(4, 19)]], [[1]], 3)
        with self.assertRaises(ValueError):
            K.rank_completions([[], [(5, 0)]], [[1]], 3)             # a state with no reading at all
        with self.assertRaises(ValueError):
            K.rank_completions([[(4, 19)], [(5, 0)]], [[]], 3)
        with self.assertRaises(ValueError):
            K.rank_completions([[(4, 19)], [(5, 0)]], [[1]], -1)
        with self.assertRaises(ValueError):
            K.rank_completions([[(0, 19)], [(5, 0)]], [[1]], 3)      # coefficient 0 does not exist
        with self.assertRaises(ValueError):
            K.rank_completions([], [], 3)
        with self.assertRaises(ValueError):
            K.rank_completions([[(4, 19)], [(5, 0)]], [[DECIMAL]], 3)


# ================================================================== 9: lint
SAFE_MATH = {'gcd', 'lcm', 'isqrt'}
SAFE_IMPORTS = {'os', 'random', 'types', 'math'}
BANNED_WORDS = ('garner', 'mixed radix', 'mixed-radix', 'mixed_radix', 'mixedradix', 'dyncrt', 'dyn_crt', 'dyn crt')
PLAIN_CONSTANTS = (int, str, bytes, bool, type(None), type(Ellipsis))


def without_comments(src):
    """The source with every comment cut off; strings and docstrings stay (they are code)."""
    cut = {}
    for tok in tokenize.generate_tokens(io.StringIO(src).readline):
        if tok.type == tokenize.COMMENT:
            cut[tok.start[0]] = tok.start[1]
    return '\n'.join(line[:cut[i]] if i in cut else line for i, line in enumerate(src.splitlines(), 1))


def lint(src, strict=True):
    """Problems found in src; [] means clean. strict also reads the comment-free text the way a grep would."""
    problems = []
    for node in ast.walk(ast.parse(src)):
        line = getattr(node, 'lineno', 0)
        if isinstance(node, ast.Constant) and type(node.value) not in PLAIN_CONSTANTS:
            problems.append((line, 'decimal or complex literal'))
        if isinstance(node, (ast.BinOp, ast.AugAssign)) and isinstance(node.op, ast.Div):
            problems.append((line, 'true division'))
        if isinstance(node, ast.Name) and node.id == 'float':
            problems.append((line, 'float'))
        if isinstance(node, ast.Attribute) and isinstance(node.value, ast.Name) and node.value.id == 'math' \
                and node.attr not in SAFE_MATH:
            problems.append((line, 'math.' + node.attr))
        if isinstance(node, ast.ImportFrom) and node.module == 'math':
            problems.extend((line, 'from math import ' + a.name) for a in node.names if a.name not in SAFE_MATH)
        if strict and isinstance(node, ast.Import):
            problems.extend((line, 'import ' + a.name) for a in node.names if a.name.split('.')[0] not in SAFE_IMPORTS)
        if strict and isinstance(node, ast.ImportFrom) and (node.module or '').split('.')[0] not in SAFE_IMPORTS:
            problems.append((line, 'from ' + str(node.module)))
        if isinstance(node, ast.Call) and isinstance(node.func, ast.Name) and node.func.id == 'pow' \
                and len(node.args) == 3:
            second = node.args[1]
            if isinstance(second, ast.BinOp) and isinstance(second.op, ast.Sub) \
                    and isinstance(second.right, ast.Constant) and second.right.value == 2:
                problems.append((line, 'pow(x, m - 2, m)'))
        if isinstance(node, ast.BinOp) and isinstance(node.op, ast.Pow) and isinstance(node.right, ast.BinOp) \
                and isinstance(node.right.op, ast.Sub) and isinstance(node.right.right, ast.Constant) \
                and node.right.right.value == 2:
            problems.append((line, 'x ** (m - 2)'))
    if strict:
        text = without_comments(src)
        for label, pattern in (('digit.digit', r'[0-9]\.[0-9]'),
                               ('single slash', r'(?<![/])/(?![/])'),
                               ('the word for the decimal type', r'\bfloat\b'),
                               ('math. other than gcd lcm isqrt', r'\bmath\s*\.\s*(?!(?:gcd|lcm|isqrt)\b)\w+'),
                               ('exponent notation', r'[0-9][eE][-+]?[0-9]'),
                               ('pow(x, m - 2, m)', r'\bpow\s*\([^()]*,[^(),]*-\s*2\s*,')):
            for m in re.finditer(pattern, text):
                problems.append((text.count('\n', 0, m.start()) + 1, label))
        lowered = text.lower()
        for word in BANNED_WORDS:
            if word in lowered:
                problems.append((lowered.count('\n', 0, lowered.index(word)) + 1, 'the words: ' + word))
    return problems


class TestLint(unittest.TestCase):
    def test_kit_code_has_none_of_the_forbidden_constructs(self):
        with open(KIT_FILE, encoding='utf-8') as fh:
            src = fh.read()
        self.assertEqual(lint(src, strict=True), [])

    def test_this_test_file_is_integer_only_too(self):
        with open(THIS_FILE, encoding='utf-8') as fh:
            src = fh.read()
        self.assertEqual(lint(src, strict=False), [])

    def test_the_lint_does_catch_each_forbidden_construct(self):
        bad = ['x = 1.5\n', 'x = 2e3\n', 'x = 3j\n', 'x = a / b\n', 'x /= 2\n', 'x = float(3)\n',
               'import math\ny = math.sqrt(4)\n', 'from math import comb\n', 'y = pow(a, m - 2, m)\n',
               'y = a ** (m - 2) % m\n', 'import fractions\n', 'from decimal import Decimal\n',
               '"""Garner"""\n', 'x = "mixed radix"\n', 'DynCRT = 1\n', 'x = "MIXED-RADIX"\n',
               'x = "a/b"\n', 'x = "see 9.9.9.16.0"\n']
        for snippet in bad:
            self.assertNotEqual(lint(snippet, strict=True), [], snippet)
        for snippet in bad[:10]:                         # the first ten are caught by the syntax tree alone
            self.assertNotEqual(lint(snippet, strict=False), [], snippet)

    def test_the_lint_lets_clean_code_and_commented_prohibitions_through(self):
        clean = ['x = a // b  # not 1.5, not a / b, not float(3), no Garner, no mixed radix, no DynCRT\n',
                 'import math\nfrom math import gcd, lcm, isqrt\ny = math.gcd(4, 6) + math.isqrt(17)\n',
                 'import os\nimport random\nimport types\nz = pow(a, -1, m)\n',
                 'def f(x):\n    return x % 20  # math.sqrt, pow(x, m - 2, m)\n']
        for snippet in clean:
            self.assertEqual(lint(snippet, strict=True), [], snippet)


if __name__ == '__main__':
    unittest.main()
