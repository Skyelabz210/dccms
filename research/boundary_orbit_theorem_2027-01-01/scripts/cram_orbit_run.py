"""G2, G3: the boundary orbit on Acid's contract module. Each B_k is its own written state, loaded once on the intact
Safe Basis with the sisters phase-locked to it; every reading below comes from the contract's own transduce / K_overlap.
Run: CRAM_AGENTS_MD=<Theory-of-the-One>/AGENTS.md python3 -I cram_orbit_run.py"""
import sys, os, hashlib
here = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, here)
from importlib.machinery import SourceFileLoader
from importlib.util import module_from_spec, spec_from_loader
from math import gcd
from bo_lib import M, B, lcm, split
print("PREREG sha256", hashlib.sha256(open(os.path.join(here, '..', 'PREREG.md'), 'rb').read()).hexdigest())
ld = SourceFileLoader("cram_preflight", os.path.join(here, "cram_preflight_pr40.py"))
pf = module_from_spec(spec_from_loader("cram_preflight", ld)); ld.exec_module(pf)
C0 = pf.load_contract()

SEVEN = (34, 57, 115, 203, 341, 481, 584)
L = lcm(260, 365, 584, 11960); P = lcm(L, M); R7 = lcm(*SEVEN)
TARGETS = {"L = 873,080": L, "P = 201,681,480": P, "R7 (seven sisters)": R7, "1,679": 1679, "520": 520, "120,120": 120120,
           "11,960": 11960, "37,960": 37960, "584": 584, "8": 8}
extra = tuple(dict.fromkeys(C0.sister_for(b) for b in TARGETS.values() if C0.sister_for(b) > 1))
sisters = tuple(dict.fromkeys(SEVEN + (260, 365, 11960, L, P, 1679) + extra))
C, cfg = pf.preflight("boundary orbit B_k = M^k - 1: the standard seven sisters, the four rings, L, P, 1,679 and one sister per target",
                      sisters=sisters, extension=(17, 19), carried=(23, 73),
                      reads=("transduce(b) for the 10 targets", "K_overlap on sisters 873,080 and 1,679 (the winding over the Safe Basis)"))
print("  the coprime registers 23 and 73 are declared (contract section 1); together they are R_M'(L) = R_M'(P) = 1,679")
fails = []
def gate(name, got, want):
    ok = got == want
    if not ok: fails.append(name)
    print(f"  GATE {name}: {'ok' if ok else 'MISMATCH'} | got {got} | want {want}")

KS = list(range(0, 61)) + [100, 500, 1000]
mism = checks = 0
lane_ok = kread_ok = 0; kreads = 0
proj = {name: [] for name in TARGETS}
for k in KS:
    x = B(k)
    st = C.State.ingest(cfg, x, f"B_{k}", 0)          # one written state, one source, loaded once
    for name, b in TARGETS.items():
        checks += 1
        r = st.transduce(b)
        if r != B(k, b): mism += 1
        if k <= 60: proj[name].append(r)
    if k >= 1:
        lane_ok += all(st.lanes[p].val % p == p - 1 for p in C.S6) and st.g.val % M == M - 1
        for a_mod in (L, 1679):
            kreads += 1
            q, a = st.K_overlap(a_mod)
            kread_ok += (q == B(k - 1, a))
print(f"\nG3 transductions: {checks} (state, target) pairs over {len(KS)} states (k = 0..60, 100, 500, 1000; B_1000 has {len(str(B(1000) // 10 ** 4000)) + 4000} digits)")
gate("transduce(b) equals the oracle pow(M, k, b) - 1 mod b", mism, 0)
print("\nG2 the orbit as read on the Safe Basis")
gate("for k >= 1 every lane reads p - 1 and the shell reads M - 1 (seat -1)", lane_ok, len(KS) - 1)
gate("the winding of B_k over 30,030, read by K_overlap on sisters 873,080 and 1,679, is B_(k-1)", (kread_ok, kreads), (kreads, kreads))
for name, b in TARGETS.items():
    seq = proj[name]
    seen = {}; first = None
    for k, v in enumerate(seq):
        if v in seen and first is None: first = (seen[v], k)
        seen.setdefault(v, k)
    print(f"  {name:20s} read through the contract, k = 0..60: distinct {len(set(seq)):>2}, first repeat {first}")
gate("L and P through the contract: first repeat (3, 47)", [next((seq.index(v), j) for j, v in enumerate(seq) if seq.index(v) < j) for seq in (proj['L = 873,080'], proj['P = 201,681,480'])], [(3, 47), (3, 47)])
# mutant: one sister reading of a B_k state perturbed by +1 must be refused
st = C.State.ingest(cfg, B(47), "B_47", 0)
try:
    bad = st.but(sis={**st.sis, L: C.Reading(L, st.sis[L].val + 1, "B_47", 0)}); bad.admit(); gate("mutant: L sister +1 refused", "admitted", "refused")
except C.ContractViolation as e:
    gate("mutant: L sister +1 refused", "refused", "refused"); print("    refusal:", str(e)[:70])
try:
    st3 = C.State.ingest(cfg, B(3), "B_3", 0)
    spliced = st.but(sis={**st.sis, 1679: C.Reading(1679, st3.sis[1679].val, "B_3", 0)}); spliced.admit(); gate("mutant: foreign splice of B_3's 1,679 reading onto B_47 refused", "admitted", "refused")
except C.ContractViolation as e:
    gate("mutant: foreign splice of B_3's 1,679 reading onto B_47 refused (B_3 = B_47 mod 1,679, so only the source tag can refuse it)", "refused", "refused"); print("    refusal:", str(e)[:70])
print("\nSUMMARY:", "all gates ok" if not fails else f"{len(fails)} MISMATCH: {fails}")
sys.exit(1 if fails else 0)
