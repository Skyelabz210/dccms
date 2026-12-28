"""Instrument kit for the Dresden Codex decoding pass (CRAM-facing).

A state is a pair (coefficient 1 to 13, sign index 0 to 19). A black step d moves both lanes by d, and since 13 and 20
are coprime a state is a point of the 260 count. Everything here is integers only.

Order of work: run_gate() first (the contract's four negative controls; any failure raises), then turn written pairs
into positions (position260, k_read_260), check every written step (diagnose_step, chain_report), run the shuffle
control (shuffle_control), and use venus_rows() as the regression oracle. README_kit.md lists the functions.
"""
import os
import random
import types
from math import gcd

__all__ = [
    'SIGNS', 'MONTHS', 'VERDICTS', 'U', 'DRESDEN_SISTERS', 'DRESDEN_EXTENSION', 'DEPENDENT_REGISTER', 'DEFAULT_REPO',
    'contract_path', 'load_contract', 'dresden_config', 'run_gate', 'setup_report',
    'numeral', 'place_value', 'place_digits',
    'sign_index', 'sign_name', 'format_state', 'name260', 'position260', 'positions260', 'k_read_260',
    'apply_step', 'step_syndrome', 'displacement', 'diagnose_step', 'chain_report',
    'binom_tail_exact', 'shuffle_control', 'venus_rows', 'rank_completions',
]

# ----------------------------------------------------------------------------------------------------------------
# Binding rules kept in this file (the owner's):
#   * integers only: no decimal literals, no true division (use // and %), no math function beyond gcd;
#   * no Garner, no mixed radix, no DynCRT, no Fermat inverse; where an inverse is needed it is the inspection value
#     U below (or pow(a, -1, m), extended Euclid); this file never needs the second;
#   * K is derived at the read from two lane readings by one subtraction and one multiplication (position260,
#     displacement); it is never stored, never a counter, never an accumulated number-line sum followed by reduction;
#   * the contract module is the file AGENTS.md of the Theory-of-the-One repo, executed verbatim into a module
#     object as the earlier harness does, and its four negative controls run before any instrument reads it.
# Words: "wrong" is an incorrect technique; "off by one" is a correct application missing a piece.
# ----------------------------------------------------------------------------------------------------------------

# ---- conventions of the earlier harness, kept exactly ----------------------------------------------------------
SIGNS = ['Imix', 'Ik', 'Akbal', 'Kan', 'Chicchan', 'Cimi', 'Manik', 'Lamat', 'Muluc', 'Oc', 'Chuen', 'Eb', 'Ben', 'Ix',
         'Men', 'Cib', 'Caban', 'Etznab', 'Cauac', 'Ahau']
MONTHS = ['Pop', 'Uo', 'Zip', 'Zotz', 'Tzec', 'Xul', 'Yaxkin', 'Mol', 'Chen', 'Yax', 'Zac', 'Ceh', 'Mac', 'Kankin',
          'Muan', 'Pax', 'Kayab', 'Cumku', 'Uayeb']
# Position t in 0 to 259 with day 0 = 4 Ahau: coefficient (t + 3) % 13 + 1, sign index (t + 19) % 20.
# The era day 0 is also 8 Cumku in the 365 count: month Cumku is index 17, so the year position of day 0 is 17 * 20 + 8.
HAAB_DAY0 = MONTHS.index('Cumku') * 20 + 8
# The inspection value u = 20 inverse mod 13: 20 is 7 mod 13 and 7 * 2 = 14 = 1 mod 13.
U = 2
if (20 * U) % 13 != 1:
    raise ValueError('the inspection value U must invert 20 modulo 13')

VERDICTS = ('consistent', 'sign_lane_only', 'coef_lane_only', 'single_numeral_slip', 'displacement')

# ---- the declared Dresden configuration (not to be changed) ----------------------------------------------------
DRESDEN_SISTERS = (34, 57, 115, 203, 341, 481, 584)
DRESDEN_EXTENSION = (17, 19)
# The dependent register 73 rides on sister 584: 584 over 2 is 292, and 292 = 4 x 73.
DEPENDENT_REGISTER = (73, 584)
READABLE_TARGETS = (260, 365, 584, 2920, 18980, 37960)
# Built from parts so that no slash character sits in this file's code (a slash in code reads as a true division).
DEFAULT_REPO = os.sep.join(('', 'home', 'user', 'skyelabz210', 'theory-of-the-one'))
_SLASH = chr(47)


# ---- input checks ----------------------------------------------------------------------------------------------
def _int(x, what='value'):
    if isinstance(x, bool) or not isinstance(x, int):
        raise ValueError('%s must be an integer, got %r' % (what, x))
    return x


def _pair(coef, sign_idx):
    coef = _int(coef, 'coefficient')
    sign_idx = _int(sign_idx, 'sign index')
    if not 1 <= coef <= 13:
        raise ValueError('a coefficient is 1 to 13, got %d' % coef)
    if not 0 <= sign_idx <= 19:
        raise ValueError('a sign index is 0 to 19, got %d' % sign_idx)
    return coef, sign_idx


def _state(state):
    try:
        coef, sign_idx = state
    except (TypeError, ValueError):
        raise ValueError('a state is a pair (coefficient, sign index), got %r' % (state,)) from None
    return _pair(coef, sign_idx)


def _dedupe(items):
    seen, out = set(), []
    for item in items:
        if item not in seen:
            seen.add(item)
            out.append(item)
    return out


def _chain(states, steps):
    states = [_state(s) for s in states]
    steps = [_int(d, 'step') for d in steps]
    if len(states) != len(steps) + 1:
        raise ValueError('a chain of n steps needs n + 1 states, got %d states and %d steps' % (len(states), len(steps)))
    return states, steps


# ---- the contract and its gate ---------------------------------------------------------------------------------
def contract_path(repo=None):
    """Path of the contract file: repo if given, else the TOTO_REPO variable, else the default checkout."""
    if repo is None:
        repo = os.environ.get('TOTO_REPO') or DEFAULT_REPO
    return os.path.join(repo, 'AGENTS.md')


_CONTRACTS = {}
_GATES = {}


def load_contract(repo=None):
    """The contract module: AGENTS.md of the Theory-of-the-One repo, executed verbatim into a module object, as the
    earlier harness does. The same file text gives the same module object within a process, so the gate result
    (cached per module object) stays tied to the exact text that was run."""
    path = contract_path(repo)
    try:
        with open(path, encoding='utf-8') as fh:
            source = fh.read()
    except FileNotFoundError as err:
        raise FileNotFoundError('contract file not found: %s (set TOTO_REPO to the checkout that holds AGENTS.md)'
                                % path) from err
    module = _CONTRACTS.get((path, source))
    if module is None:
        module = types.ModuleType('cram_instance_contract')
        exec(compile(source, 'AGENTS.md', 'exec'), module.__dict__)
        _CONTRACTS[(path, source)] = module
    return module


def dresden_config(ct):
    """The declared Dresden configuration on the contract: sisters 34 57 115 203 341 481 584, extension 17 and 19."""
    cfg = ct.Config(sisters=DRESDEN_SISTERS, extension=DRESDEN_EXTENSION)
    prime, sister = DEPENDENT_REGISTER
    if cfg.covering(prime) != sister or (sister // gcd(ct.M, sister)) % prime != 0:
        raise ct.ContractViolation('the declared register %d is not carried by sister %d' % (prime, sister))
    return cfg


def _check_report(ct, report):
    bad = getattr(ct, 'ContractViolation', RuntimeError)
    if not isinstance(report, dict):
        raise bad('gate: the controls returned no report')
    for key in ('T05 incompatible pair refused', 'T08b single-tray step refused', 'O8 foreign splice refused'):
        if report.get(key) is not True:
            raise bad('gate: %s is not true' % key)
    caught = report.get('T03f off-by-one caught')
    parts = caught.split(_SLASH) if isinstance(caught, str) else []
    if len(parts) != 2 or not all(p.isascii() and p.isdigit() for p in parts) or parts[0] != parts[1] \
            or int(parts[0]) == 0:
        raise bad('gate: T03f must report n of n mutants caught with n above zero, got %r' % (caught,))
    if report.get('oracle (transduction, boundary read)') != 'agree':
        raise bad('gate: the transduction and boundary-read oracle does not agree')
    if report.get('distinct primary tuples') != ct.M:
        raise bad('gate: the primary tuples are not all distinct')


def run_gate(ct=None):
    """Run the four negative controls on the declared Dresden configuration (T05, T08b, O8, T03f, plus the oracle
    check) and return the report. Any failure raises. Cached per process for each contract module object; the
    returned dict is a copy."""
    if ct is None:
        ct = load_contract()
    hit = _GATES.get(id(ct))
    if hit is None or hit[0] is not ct:
        report = ct.run_controls(dresden_config(ct))
        _check_report(ct, report)
        hit = (ct, dict(report))
        _GATES[id(ct)] = hit
    return dict(hit[1])


def _ready(ct, cfg):
    """Controls first: the gate has passed on this contract before any instrument reads it."""
    if ct is None:
        ct = load_contract()
    run_gate(ct)
    if cfg is None:
        cfg = dresden_config(ct)
    elif tuple(cfg.sisters) != DRESDEN_SISTERS or tuple(cfg.extension) != DRESDEN_EXTENSION:
        raise ValueError('the Dresden configuration is declared and not to be changed')
    return ct, cfg


def setup_report(ct=None, cfg=None):
    """The setup to show before a run: primary, each sister with its d and the lanes it guards, the declared
    dependent register, what the fifth operator reads through one sister, and the four control results."""
    ct, cfg = _ready(ct, cfg)
    prime, sister = DEPENDENT_REGISTER
    reduced = sister // gcd(ct.M, sister)
    return {
        'primary': tuple(ct.S6),
        'M': ct.M,
        'extension': tuple(cfg.extension),
        'sisters': tuple(cfg.sisters),
        'd': {a: gcd(ct.M, a) for a in cfg.sisters},
        'guards': {a: [p for p in ct.S6 if gcd(ct.M, a) % p == 0] for a in cfg.sisters},
        'dependent_register': {'prime': prime, 'sister': sister, 'reduced_modulus': reduced,
                               'cofactor': reduced // prime},
        'readable_through': {b: cfg.covering(b) for b in READABLE_TARGETS},
        'controls': run_gate(ct),
    }


# ---- numerals and long-count places ----------------------------------------------------------------------------
def numeral(bars, dots, shell=False):
    """Value of one written numeral: 5 per bar plus 1 per dot (bars 0 to 3, dots 0 to 4). The shell glyph is
    zero and is written shell=True with no bars and no dots; a blank numeral is refused."""
    bars = _int(bars, 'bars')
    dots = _int(dots, 'dots')
    if not isinstance(shell, bool):
        raise ValueError('shell must be True or False')
    if shell:
        if bars or dots:
            raise ValueError('the shell glyph carries no bars and no dots')
        return 0
    if not 0 <= bars <= 3:
        raise ValueError('bars must be 0 to 3, got %d' % bars)
    if not 0 <= dots <= 4:
        raise ValueError('dots must be 0 to 4, got %d' % dots)
    if bars == 0 and dots == 0:
        raise ValueError('no bars and no dots is not a numeral: zero is the shell glyph (shell=True)')
    return 5 * bars + dots


def _weights(count):
    """Place weights from the lowest place: 1, 20, 360, 7200, 144000, then times 20 for each further place."""
    weights = [1, 20, 360]
    while len(weights) < count:
        weights.append(weights[-1] * 20)
    return weights[:count]


def place_value(places):
    """Value of a long-count digit list, highest place first: [9, 9, 9, 16, 0] is 1364360, [11, 16] is 236."""
    if not isinstance(places, (list, tuple)) or not places:
        raise ValueError('places must be a non-empty list of digits, highest place first')
    digits = [_int(d, 'place digit') for d in places]
    for d in digits:
        if not 0 <= d <= 19:
            raise ValueError('a place digit is 0 to 19, got %d' % d)
    return sum(d * w for d, w in zip(digits, reversed(_weights(len(digits)))))


def place_digits(n):
    """The inverse of place_value on its canonical form: the digit list of n, highest place first, no leading zero
    (zero is [0]). The second place runs 0 to 17 there; a list holding 18 or 19 in that place has a value but
    comes back as a different, canonical, list."""
    n = _int(n, 'number')
    if n < 0:
        raise ValueError('a count is not negative, got %d' % n)
    count = 1
    while _weights(count + 1)[-1] <= n:
        count += 1
    digits, rest = [], n
    for w in reversed(_weights(count)):
        digits.append(rest // w)
        rest = rest % w
    return digits


# ---- the 260 count ---------------------------------------------------------------------------------------------
def sign_index(name):
    """Index 0 to 19 of a day-sign name (case does not matter)."""
    if not isinstance(name, str):
        raise ValueError('a sign name is a string, got %r' % (name,))
    want = name.strip().lower()
    for i, s in enumerate(SIGNS):
        if s.lower() == want:
            return i
    raise ValueError('unknown day sign %r' % name)


def sign_name(sign_idx):
    sign_idx = _int(sign_idx, 'sign index')
    if not 0 <= sign_idx <= 19:
        raise ValueError('a sign index is 0 to 19, got %d' % sign_idx)
    return SIGNS[sign_idx]


def format_state(state):
    """A written state as text, for example '4 Ahau'."""
    coef, sign_idx = _state(state)
    return '%d %s' % (coef, SIGNS[sign_idx])


def name260(t):
    """(coefficient, sign index) at position t in 0 to 259; day 0 is 4 Ahau, (4, 19)."""
    t = _int(t, 'position')
    if not 0 <= t <= 259:
        raise ValueError('a position is 0 to 259, got %d' % t)
    return ((t + 3) % 13 + 1, (t + 19) % 20)


def position260(coef, sign_idx):
    """Position 0 to 259 of a written pair by the K-Elimination read: the sign lane gives r, the coefficient lane
    gives s, K is one subtraction and one multiplication ((s - r) times u mod 13), and the position is r + 20 K."""
    coef, sign_idx = _pair(coef, sign_idx)
    r = (sign_idx + 1) % 20
    s = (coef - 4) % 13
    return r + 20 * (((s - r) * U) % 13)


def positions260(states):
    """Positions of a list of written states."""
    return [position260(*_state(s)) for s in states]


def k_read_260(coef, sign_idx, ct=None, cfg=None):
    """The K read of a written pair, confirmed on the contract: the position t is read from the two lanes, then
    State.ingest(cfg, t, 'kit', 0).transduce(260) must give t. The gate has passed before this reads."""
    coef, sign_idx = _pair(coef, sign_idx)
    ct, cfg = _ready(ct, cfg)
    t = position260(coef, sign_idx)
    if ct.State.ingest(cfg, t, 'kit', 0).transduce(260) != t:
        raise ct.ContractViolation('the contract reads position %d differently from the K read' % t)
    return t


# ---- steps, syndromes, displacement ----------------------------------------------------------------------------
def apply_step(state, d):
    """Move both lanes by d: coefficient plus d mod 13, sign plus d mod 20."""
    coef, sign_idx = _state(state)
    d = _int(d, 'step')
    return ((coef - 1 + d) % 13 + 1, (sign_idx + d) % 20)


def step_syndrome(prev, step, nxt):
    """(r, s): what is left on the sign lane (mod 20) and on the coefficient lane (mod 13) after the written step.
    (0, 0) means the link is consistent."""
    c0, g0 = _state(prev)
    c1, g1 = _state(nxt)
    step = _int(step, 'step')
    return ((g1 - g0 - step) % 20, (c1 - c0 - step) % 13)


def displacement(r, s):
    """The unique D in (-130, 130] with D = r mod 20 and D = s mod 13 (130 stays +130). It is the correction to
    ADD to the written step to make the link consistent: a step read too high by delta gives D = -delta."""
    r = _int(r, 'sign-lane syndrome') % 20
    s = _int(s, 'coefficient-lane syndrome') % 13
    t = r + 20 * (((s - r) * U) % 13)          # the same one-subtraction, one-multiplication read as position260
    return t if t <= 130 else t - 260


def diagnose_step(prev, step, nxt):
    """Check one written link. Returns dict(r, s, D, verdict, suggestions); verdict in VERDICTS, decided in this
    order: consistent, sign_lane_only, coef_lane_only, single_numeral_slip (both lanes off and |D| at most 19),
    displacement (anything else). Suggestions are tuples naming what would make the link consistent."""
    c1, g1 = _state(nxt)
    step = _int(step, 'step')
    r, s = step_syndrome(prev, step, nxt)
    D = displacement(r, s)
    if r == 0 and s == 0:
        verdict, suggestions = 'consistent', []
    elif s == 0:
        verdict, suggestions = 'sign_lane_only', [('sign', (g1 - r) % 20), ('displacement', D)]
    elif r == 0:
        verdict, suggestions = 'coef_lane_only', [('coef', (c1 - s - 1) % 13 + 1), ('displacement', D)]
    elif abs(D) <= 19:
        verdict, suggestions = 'single_numeral_slip', [('step', step + D)] if step + D >= 0 else []
    else:
        verdict, suggestions = 'displacement', [('displacement', D)]
    return {'r': r, 's': s, 'D': D, 'verdict': verdict, 'suggestions': suggestions}


def chain_report(states, steps):
    """Diagnose every link of a written chain: states has n + 1 entries, steps has n. Returns
    dict(per_step=[diagnose_step ...], counts={verdict: n}); counts lists every verdict, zeros included."""
    states, steps = _chain(states, steps)
    per_step = [diagnose_step(states[i], steps[i], states[i + 1]) for i in range(len(steps))]
    counts = {v: 0 for v in VERDICTS}
    for diag in per_step:
        counts[diag['verdict']] += 1
    return {'per_step': per_step, 'counts': counts}


# ---- exact statistics ------------------------------------------------------------------------------------------
def binom_tail_exact(n, k, p_num, p_den):
    """Exact probability of at least k successes in n independent trials of probability p_num over p_den, as a
    reduced fraction (num, den). Integers only."""
    n = _int(n, 'n')
    k = _int(k, 'k')
    p_num = _int(p_num, 'p_num')
    p_den = _int(p_den, 'p_den')
    if n < 0:
        raise ValueError('n must not be negative')
    if p_den < 1 or not 0 <= p_num <= p_den:
        raise ValueError('p_num over p_den must be a probability: 0 at most p_num at most p_den, p_den at least 1')
    if k <= 0:
        return (1, 1)
    if k > n:
        return (0, 1)
    miss = p_den - p_num
    coeff = 1
    for j in range(k):                                  # coeff becomes C(n, k), exact at every step
        coeff = coeff * (n - j) // (j + 1)
    num = 0
    for j in range(k, n + 1):
        num += coeff * p_num ** j * miss ** (n - j)
        coeff = coeff * (n - j) // (j + 1)              # C(n, j + 1)
    den = p_den ** n
    g = gcd(num, den)
    return (num // g, den // g)


def shuffle_control(states, steps, trials, seed):
    """Shuffle control: the written steps are permuted among the positions (the states stay fixed), one fresh
    copy of the steps per trial, shuffled by one random.Random(seed). Counts the consistent links per trial.
    Returns dict(observed, trials, at_least, histogram, one_step_null, exact_tail): observed is the count in the
    written chain, at_least the number of trials with a count of at least observed, histogram maps count to
    number of trials, one_step_null is (1, 260), exact_tail is the exact chance of at least observed consistent
    links in n links if each were consistent with chance 1 in 260 (a reduced fraction)."""
    states, steps = _chain(states, steps)
    trials = _int(trials, 'trials')
    seed = _int(seed, 'seed')
    if trials < 0:
        raise ValueError('trials must not be negative')
    gaps = [(states[i + 1][1] - states[i][1], states[i + 1][0] - states[i][0]) for i in range(len(steps))]

    def consistent(arrangement):                        # the links with syndrome (0, 0)
        return sum(1 for (dg, dc), w in zip(gaps, arrangement) if (dg - w) % 20 == 0 and (dc - w) % 13 == 0)

    observed = consistent(steps)
    rng = random.Random(seed)
    histogram, at_least = {}, 0
    for _ in range(trials):
        arrangement = list(steps)
        rng.shuffle(arrangement)
        hits = consistent(arrangement)
        histogram[hits] = histogram.get(hits, 0) + 1
        if hits >= observed:
            at_least += 1
    return {
        'observed': observed,
        'trials': trials,
        'at_least': at_least,
        'histogram': dict(sorted(histogram.items())),
        'one_step_null': (1, 260),
        'exact_tail': binom_tail_exact(len(steps), observed, 1, 260),
    }


# ---- the regression oracle: the Venus rows of the earlier session -----------------------------------------------
_VENUS_START = [9, 9, 9, 16, 0]                       # the written starting state of page 24
_VENUS_STEPS = (place_value([11, 16]), place_value([4, 10]), place_value([12, 10]), numeral(1, 3))   # 236 90 250 8


def venus_rows(ct=None, cfg=None):
    """The 20 rows (page, col, step, total, coef, sign_name, haab, place584) of the earlier session's Venus table,
    computed as its section A computed them: the written start on the contract State, one step_add per written step
    (one map on every tray), then transduce 260, 365 and 584. The total column is the page's own written total
    (it also tags the event of the step); the state itself is moved only by step_add."""
    ct, cfg = _ready(ct, cfg)
    base = place_value(_VENUS_START)
    page_total = sum(_VENUS_STEPS)
    st = ct.State.ingest(cfg, base, 'F24 9-9-9-16-0', 0)
    v0 = st.transduce(584)
    rows = []
    for page in range(5):
        for col, step in enumerate(_VENUS_STEPS):
            total = page * page_total + sum(_VENUS_STEPS[:col + 1])
            st = st.step_add(step, total)
            t, y, v = st.transduce(260), st.transduce(365), st.transduce(584)
            coef, sign = name260(t)
            yy = (y + HAAB_DAY0) % 365
            rows.append((46 + page, col + 1, step, total, coef, SIGNS[sign],
                         '%d %s' % (yy % 20, MONTHS[yy // 20]), (v - v0) % 584))
    return rows


# ---- inferred completions ---------------------------------------------------------------------------------------
def _proposal(S, D, sidx, didx):
    n = len(D)
    states = [S[i][sidx[i]] for i in range(n + 1)]
    steps = [D[j][didx[j]] for j in range(n)]
    choices, changes = [], []
    for j in range(n + 1):
        choices.append(sidx[j])
        if sidx[j]:
            changes.append(('state', j, S[j][0], states[j]))
        if j < n:
            choices.append(didx[j])
            if didx[j]:
                changes.append(('step', j, D[j][0], steps[j]))
    return {'cost': len(changes), 'states': states, 'steps': steps, 'changes': changes, 'choices': tuple(choices)}


def rank_completions(state_candidates, step_candidates, limit):
    """Propose chains in which every link has syndrome (0, 0), built from the candidate readings. Each state i has
    an ordered list of candidate (coef, sign_idx) readings and each step j an ordered list of candidate values,
    the first being the reader's first choice. Results are ranked by the number of choices that differ from the
    first choices, then lexicographically by the choice indices in chain order (state 0, step 0, state 1, step 1,
    ...), at most limit of them. Each result is dict(cost, states, steps, changes, choices); changes lists
    (kind, index, first_choice, proposed). A repeated candidate is listed once. It only PROPOSES: the reads that
    were passed in are never changed."""
    limit = _int(limit, 'limit')
    if limit < 0:
        raise ValueError('limit must not be negative')
    S = [_dedupe(_state(c) for c in cands) for cands in state_candidates]
    D = [_dedupe(_int(v, 'step candidate') for v in cands) for cands in step_candidates]
    n = len(D)
    if len(S) != n + 1:
        raise ValueError('a chain of n steps needs n + 1 candidate lists of states, got %d for %d steps' % (len(S), n))
    if any(not c for c in S) or any(not c for c in D):
        raise ValueError('every state and every step needs at least one candidate reading')
    if limit == 0:
        return []
    # succ[j][a][b]: which candidate of state j + 1 the step b takes candidate a of state j to (None if none does).
    where = [{st: i for i, st in enumerate(c)} for c in S]
    succ = [[[where[j + 1].get(apply_step(S[j][a], D[j][b])) for b in range(len(D[j]))] for a in range(len(S[j]))]
            for j in range(n)]
    # best / worst: the fewest / most changes still to pay from candidate a of state j to the end (None if no
    # consistent completion exists), counting steps j.. and states j + 1..
    best = [None] * (n + 1)
    worst = [None] * (n + 1)
    best[n] = [0] * len(S[n])
    worst[n] = [0] * len(S[n])
    for j in range(n - 1, -1, -1):
        lows, highs = [], []
        for a in range(len(S[j])):
            low = high = None
            for b in range(len(D[j])):
                c = succ[j][a][b]
                if c is None or best[j + 1][c] is None:
                    continue
                paid = (1 if b else 0) + (1 if c else 0)
                lo, hi = paid + best[j + 1][c], paid + worst[j + 1][c]
                low = lo if low is None or lo < low else low
                high = hi if high is None or hi > high else high
            lows.append(low)
            highs.append(high)
        best[j], worst[j] = lows, highs
    starts = [a for a in range(len(S[0])) if best[0][a] is not None]
    if not starts:
        return []
    lowest = min((1 if a else 0) + best[0][a] for a in starts)
    highest = max((1 if a else 0) + worst[0][a] for a in starts)

    def chains(cost):
        """Every consistent chain of exactly this many changes, in lexicographic order of the choice indices."""
        for a0 in starts:
            first = 1 if a0 else 0
            if first + best[0][a0] > cost:
                continue
            path_s, path_d = [a0], []
            frames = [[first, 0]]                       # per slot: [changes so far, next step candidate to try]
            while frames:
                j = len(frames) - 1
                acc, b = frames[j]
                if j == n:
                    if acc == cost:
                        yield tuple(path_s), tuple(path_d)
                    frames.pop()
                    if path_d:
                        path_d.pop()
                        path_s.pop()
                    continue
                moved = False
                while b < len(D[j]):
                    pick = b
                    b += 1
                    c = succ[j][path_s[j]][pick]
                    if c is None or best[j + 1][c] is None:
                        continue
                    paid = acc + (1 if pick else 0) + (1 if c else 0)
                    if paid + best[j + 1][c] > cost:
                        continue
                    frames[j][1] = b
                    path_d.append(pick)
                    path_s.append(c)
                    frames.append([paid, 0])
                    moved = True
                    break
                if not moved:
                    frames.pop()
                    if path_d:
                        path_d.pop()
                        path_s.pop()

    out = []
    for cost in range(lowest, highest + 1):
        for sidx, didx in chains(cost):
            out.append(_proposal(S, D, sidx, didx))
            if len(out) == limit:
                return out
    return out
