# dresden_kit.py: instruments for the Dresden decoding pass (integers only)
Use: `sys.path.insert(0, 'R/tools'); import dresden_kit as K`. The contract is AGENTS.md of the Theory-of-the-One repo (env `TOTO_REPO`, default checkout built in). Tests: `cd R && TOTO_REPO=<checkout> python3 -I -m unittest discover -s tests -v`.
A state is (coefficient 1..13, sign index 0..19); a step d moves them by d mod 13 and d mod 20; 13 and 20 are coprime, so a state is a point of the 260 count (day 0 = 4 Ahau).
Functions (controls first: `run_gate()` before any read; every reading instrument runs it itself):
- `run_gate()` runs the four negative controls (T05, T08b, O8, T03f) plus the oracle check on the declared Dresden configuration, returns the report, raises on any failure. Also `load_contract`, `dresden_config`, `setup_report`.
- `numeral(bars, dots, shell=False)`, `place_value(places)`, `place_digits(n)`: 5*bars+dots (shell glyph is 0); long-count weights 1, 20, 360, 7200, 144000.
- `name260(t)`, `position260(coef, sign_idx)`, `k_read_260(...)`: t = r + 20*K with K = ((s - r)*2) % 13, derived at the read and confirmed on the contract.
- `apply_step(state, d)`, `step_syndrome(prev, step, nxt)` -> (r, s), `displacement(r, s)` -> D in (-130, 130]; ADD D to the written step.
- `diagnose_step(prev, step, nxt)`, `chain_report(states, steps)`: verdict is consistent, sign_lane_only, coef_lane_only, single_numeral_slip (|D| <= 19) or displacement, with suggestions.
- `binom_tail_exact(n, k, p_num, p_den)`, `shuffle_control(states, steps, trials, seed)`, `venus_rows()` (the earlier session's 20 Venus rows, the regression oracle), `rank_completions(state_candidates, step_candidates, limit)` (proposes only, never overwrites a read).

Diagnosing a chain: F46 as written, 1 Ahau, 3 Cib, 2 Cimi, 5 Cib, 13 Kan, with the third step misread 255 for 250:
    rep = K.chain_report(states, [236, 90, 255, 8])
    rep['counts']      -> {'consistent': 3, 'sign_lane_only': 0, 'coef_lane_only': 0, 'single_numeral_slip': 1, 'displacement': 0}
    rep['per_step'][2] -> {'r': 15, 's': 8, 'D': -5, 'verdict': 'single_numeral_slip', 'suggestions': [('step', 250)]}

Syndrome table (from 4 Ahau, true step 8, written step 8 + slip; D = -slip):
    slip   r   s     D  verdict              suggestions
      +1  19  12    -1  single_numeral_slip  [('step', 8)]
      +5  15   8    -5  single_numeral_slip  [('step', 8)]
      -1   1   1     1  single_numeral_slip  [('step', 8)]
    +130  10   0   130  sign_lane_only       [('sign', 17), ('displacement', 130)]
A slip of exactly 260 (a full turn) is invisible on both lanes: syndrome (0, 0).
