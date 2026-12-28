"""Scratch harness (not part of the repo): inject one fault at a time into a copy of dresden_kit.py and run the suite."""
import os, re, shutil, subprocess, sys, json
from concurrent.futures import ThreadPoolExecutor

R = '/home/user/dccms/research/dresden_cram_visual_decode'
WORK = '/tmp/claude-0/s/781055622031/scratchpad/t3/mut'
KIT = open(os.path.join(R, 'tools', 'dresden_kit.py'), encoding='utf-8').read()
ENV = dict(os.environ, TOTO_REPO='/home/user/skyelabz210/theory-of-the-one')

# (id, description, old, new)  ; old None means append `new`
M = [
 ('k_mult', 'position260 multiplies by 7 instead of u', "return r + 20 * (((s - r) * U) % 13)", "return r + 20 * (((s - r) * 7) % 13)"),
 ('k_r', 'position260 r without +1', "r = (sign_idx + 1) % 20", "r = sign_idx % 20"),
 ('k_s', 'position260 s with -3', "s = (coef - 4) % 13", "s = (coef - 3) % 13"),
 ('disp_130', '130 maps to -130', "return t if t <= 130 else t - 260", "return t if t < 130 else t - 260"),
 ('disp_noreduce', 'displacement does not reduce r', "r = _int(r, 'sign-lane syndrome') % 20", "r = _int(r, 'sign-lane syndrome')"),
 ('disp_neg', 'D negated', "D = displacement(r, s)", "D = -displacement(r, s)"),
 ('verdict_order', 'single slip tested before sign lane only', "    elif s == 0:\n        verdict, suggestions = 'sign_lane_only'",
  "    elif abs(D) <= 19 and s == 0:\n        verdict, suggestions = 'single_numeral_slip', [('step', step + D)] if step + D >= 0 else []\n    elif s == 0:\n        verdict, suggestions = 'sign_lane_only'"),
 ('slip_21', 'single slip bound 21', "elif abs(D) <= 19:", "elif abs(D) <= 21:"),
 ('slip_20_equiv', 'single slip bound 20 (equivalent: |D| = 20 means r = 0, caught earlier)', "elif abs(D) <= 19:", "elif abs(D) <= 20:"),
 ('slip_18', 'single slip bound 18 (strict)', "elif abs(D) <= 19:", "elif abs(D) < 19:"),
 ('step_coef', 'apply_step coefficient without -1', "return ((coef - 1 + d) % 13 + 1, (sign_idx + d) % 20)", "return ((coef + d) % 13 + 1, (sign_idx + d) % 20)"),
 ('step_sign', 'apply_step sign +1', "return ((coef - 1 + d) % 13 + 1, (sign_idx + d) % 20)", "return ((coef - 1 + d) % 13 + 1, (sign_idx + d + 1) % 20)"),
 ('syn_swap', 'syndrome moduli swapped', "return ((g1 - g0 - step) % 20, (c1 - c0 - step) % 13)", "return ((g1 - g0 - step) % 13, (c1 - c0 - step) % 20)"),
 ('syn_neg', 'syndrome sign flipped', "return ((g1 - g0 - step) % 20, (c1 - c0 - step) % 13)", "return ((g0 - g1 + step) % 20, (c0 - c1 + step) % 13)"),
 ('name_sign', 'name260 sign offset 18', "return ((t + 3) % 13 + 1, (t + 19) % 20)", "return ((t + 3) % 13 + 1, (t + 18) % 20)"),
 ('name_coef', 'name260 coefficient without +1', "return ((t + 3) % 13 + 1, (t + 19) % 20)", "return ((t + 3) % 13, (t + 19) % 20)"),
 ('name_range', 'name260 accepts 260', "if not 0 <= t <= 259:", "if not 0 <= t <= 260:"),
 ('pair_coef0', 'coefficient 0 accepted', "if not 1 <= coef <= 13:", "if not 0 <= coef <= 13:"),
 ('binom_start', 'binomial tail starts at k+1', "for j in range(k, n + 1):", "for j in range(k + 1, n + 1):"),
 ('binom_reduce', 'binomial tail not reduced', "return (num // g, den // g)", "return (num, den)"),
 ('shuf_ge', 'at_least uses >', "if hits >= observed:", "if hits > observed:"),
 ('shuf_inplace', 'shuffle continues on one list', "    for _ in range(trials):\n        arrangement = list(steps)\n        rng.shuffle(arrangement)",
  "    arrangement = list(steps)\n    for _ in range(trials):\n        rng.shuffle(arrangement)"),
 ('shuf_tail', 'exact tail uses observed+1', "binom_tail_exact(len(steps), observed, 1, 260)", "binom_tail_exact(len(steps), observed + 1, 1, 260)"),
 ('shuf_null', 'one step null 1 in 259', "'one_step_null': (1, 260),", "'one_step_null': (1, 259),"),
 ('shuf_seed', 'seed ignored', "rng = random.Random(seed)", "rng = random.Random(0)"),
 ('num_4bars', 'four bars allowed', "if not 0 <= bars <= 3:", "if not 0 <= bars <= 4:"),
 ('num_blank', 'blank numeral allowed', "if bars == 0 and dots == 0:", "if bars == 0 and dots == 0 and False:"),
 ('num_5dots', 'five dots allowed', "if not 0 <= dots <= 4:", "if not 0 <= dots <= 5:"),
 ('pv_360', 'third weight 400', "weights = [1, 20, 360]", "weights = [1, 20, 400]"),
 ('pv_18', 'higher weights times 18', "weights.append(weights[-1] * 20)", "weights.append(weights[-1] * 18)"),
 ('pv_order', 'place_value lowest first', "zip(digits, reversed(_weights(len(digits))))", "zip(digits, _weights(len(digits)))"),
 ('pv_digit20', 'digit 20 accepted', "if not 0 <= d <= 19:", "if not 0 <= d <= 20:"),
 ('pd_lt', 'place_digits count off by one', "while _weights(count + 1)[-1] <= n:", "while _weights(count + 1)[-1] < n:"),
 ('gate_nocache', 'gate not cached', "hit = _GATES.get(id(ct))", "hit = None"),
 ('gate_nocheck', 'gate report not checked', "        _check_report(ct, report)\n", ""),
 ('gate_t03f0', 'T03f 0/0 accepted', " \\\n            or int(parts[0]) == 0:", ":"),
 ('gate_t03f_eq', 'T03f n/m accepted', " or parts[0] != parts[1] \\\n", " \\\n"),
 ('gate_o8', 'O8 not checked', ", 'O8 foreign splice refused'):", "):"),
 ('ready_nogate', 'instruments skip the gate', "        ct = load_contract()\n    run_gate(ct)\n", "        ct = load_contract()\n"),
 ('kread_noconfirm', 'k_read_260 skips the contract confirmation',
  "    if ct.State.ingest(cfg, t, 'kit', 0).transduce(260) != t:\n        raise ct.ContractViolation('the contract reads position %d differently from the K read' % t)\n", "    pass\n"),
 ('venus_haab', 'Haab day 0 offset 349', "HAAB_DAY0 = MONTHS.index('Cumku') * 20 + 8", "HAAB_DAY0 = MONTHS.index('Cumku') * 20 + 9"),
 ('venus_order', 'Venus steps reordered', "(place_value([11, 16]), place_value([4, 10]), place_value([12, 10]), numeral(1, 3))", "(place_value([4, 10]), place_value([11, 16]), place_value([12, 10]), numeral(1, 3))"),
 ('venus_place', 'place584 not from the start', "(v - v0) % 584", "v % 584"),
 ('venus_base', 'Venus start digit changed', "_VENUS_START = [9, 9, 9, 16, 0]", "_VENUS_START = [9, 9, 9, 16, 1]"),
 ('rank_cost', 'DFS does not pay for state changes', "paid = acc + (1 if pick else 0) + (1 if c else 0)", "paid = acc + (1 if pick else 0)"),
 ('rank_order', 'start states reversed', "starts = [a for a in range(len(S[0])) if best[0][a] is not None]", "starts = [a for a in reversed(range(len(S[0]))) if best[0][a] is not None]"),
 ('rank_prune', 'prune too eager', "if paid + best[j + 1][c] > cost:", "if paid + best[j + 1][c] >= cost:"),
 ('rank_dedupe', 'no dedupe of states', "S = [_dedupe(_state(c) for c in cands) for cands in state_candidates]", "S = [[_state(c) for c in cands] for cands in state_candidates]"),
 ('rank_changes', 'state changes not listed', "        if sidx[j]:\n            changes.append(('state', j, S[j][0], states[j]))\n", "        if False:\n            pass\n"),
 ('sug_sign', 'sign suggestion sign flipped', "[('sign', (g1 - r) % 20)", "[('sign', (g1 + r) % 20)"),
 ('sug_coef', 'coef suggestion without -1', "('coef', (c1 - s - 1) % 13 + 1)", "('coef', (c1 - s) % 13 + 1)"),
 ('sug_step0', 'step suggestion drops zero', "[('step', step + D)] if step + D >= 0 else []", "[('step', step + D)] if step + D > 0 else []"),
 ('rep_counts', 'counts miss a verdict', "counts = {v: 0 for v in VERDICTS}", "counts = {v: 0 for v in VERDICTS[:4]}"),
 ('cfg_extra', 'declared sisters changed', "DRESDEN_SISTERS = (34, 57, 115, 203, 341, 481, 584)", "DRESDEN_SISTERS = (34, 57, 115, 203, 341, 481, 584, 23)"),
 ('repo_default', 'default repo changed', "'theory-of-the-one'))", "'theory-of-the-two'))"),
 ('load_nocache', 'contract module not cached', "module = _CONTRACTS.get((path, source))", "module = None"),
 ('load_name', 'contract module renamed', "types.ModuleType('cram_instance_contract')", "types.ModuleType('contract')"),
 ('sign_case', 'sign_index case sensitive', "want = name.strip().lower()\n    for i, s in enumerate(SIGNS):\n        if s.lower() == want:", "want = name.strip()\n    for i, s in enumerate(SIGNS):\n        if s == want:"),
 ('lint_float', 'a decimal literal sneaks in', None, "\nBAD = 1.5\n"),
 ('lint_div', 'a true division sneaks in', None, "\nBAD = 7 / 2\n"),
 ('lint_math', 'math.sqrt sneaks in', None, "\nimport math\nBAD = math.sqrt(4)\n"),
 ('lint_fermat', 'a Fermat inverse sneaks in', None, "\nBAD = pow(5, 11 - 2, 11)\n"),
 ('lint_word', 'a banned word in a string', None, "\nBAD = 'Garner'\n"),
 ('lint_float_call', 'float( sneaks in', None, "\nBAD = float(3)\n"),
 ('lint_import', 'a decimal-capable import', None, "\nimport fractions\n"),
]


def run(m):
    mid, desc, old, new = m
    d = os.path.join(WORK, mid)
    shutil.rmtree(d, ignore_errors=True)
    for sub in ('tests', 'tools', 'prior_session'):
        os.makedirs(os.path.join(d, 'R', sub))
    shutil.copy(os.path.join(R, 'tests', 'test_dresden_kit.py'), os.path.join(d, 'R', 'tests'))
    shutil.copy(os.path.join(R, 'prior_session', 'follow_the_front_log.txt'), os.path.join(d, 'R', 'prior_session'))
    if old is None:
        src = KIT + new
    else:
        if KIT.count(old) != 1:
            return (mid, desc, 'BAD MUTANT: pattern occurs %d times' % KIT.count(old), [])
        src = KIT.replace(old, new)
    with open(os.path.join(d, 'R', 'tools', 'dresden_kit.py'), 'w', encoding='utf-8') as fh:
        fh.write(src)
    limit = 450 if mid in ('gate_nocache', 'load_nocache') else 150
    try:
        p = subprocess.run([sys.executable, '-B', '-I', '-m', 'unittest', 'discover', '-s', 'tests', '-p', 'test_dresden_kit.py'],
                           cwd=os.path.join(d, 'R'), env=ENV, capture_output=True, text=True, timeout=limit)
    except subprocess.TimeoutExpired:
        return (mid, desc, 'KILLED(timeout %ds)' % limit, [])
    out = p.stderr + p.stdout
    failed = sorted(set(re.findall(r'^(?:FAIL|ERROR): (\w+) \(test_dresden_kit\.(\w+)', out, re.M)))
    status = 'KILLED' if p.returncode != 0 else 'SURVIVED'
    return (mid, desc, status, ['%s.%s' % (c, t) for t, c in failed][:3])


if __name__ == '__main__':
    os.makedirs(WORK, exist_ok=True)
    only = set(sys.argv[1:])
    todo = [m for m in M if not only or m[0] in only]
    results = []
    with ThreadPoolExecutor(max_workers=4) as ex:
        for r in ex.map(run, todo):
            results.append(r)
            print('done %-16s %s' % (r[0], r[2]), flush=True)
    survived = [r for r in results if not r[2].startswith('KILLED')]
    for r in results:
        print('%-16s %-20s %s' % (r[0], r[2], ' | '.join(r[3])))
    print('mutants: %d, killed: %d, not killed: %d' % (len(results), len(results) - len(survived), len(survived)))
    for r in survived:
        print('NOT KILLED:', r[0], '-', r[1], r[2])
