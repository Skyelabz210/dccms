"""Q3 to Q7, Q10: the page's numbers on the CRAM instance, read through locked trays only.

Run from any folder:  python3 s1_machine.py
Every written number is its own source, loaded once on the Safe Basis {2,3,5,7,11,13} (30,030) and its sisters.
K is read by one subtraction where it is asked for and is never stored. Exact integers only.
"""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from cram_contract_v3_4 import Config, State, Reading, ContractViolation, run_controls, check_static_compliance, M, S6

LOW, HIGH = 5 * (M - 1), 13 * (M + 1)           # the two seated trays of the corrected cone lift
SIS = (260, 365, 584, 819, 242, 583, 585, 35, 36, 2340, LOW, HIGH)
CFG = Config(sisters=SIS, carried=(37,), extension=(17, 19), tower_rungs=1)
BAD = 0

def ok(name, cond, note=""):
    global BAD
    BAD += not cond
    print(("PASS " if cond else "FAIL ") + name + ("  " + note if note else ""))

print("trays:", SIS, "with 37 declared, lanes 17 and 19 on top, one tower rung")
for k, v in run_controls(CFG).items():
    s = str(v)
    print("  control", k, ":", s if len(s) < 150 else s[:150] + " ...")
print("  static check of the machine module:", check_static_compliance(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "cram_contract_v3_4.py")).read()))
print("  static check of this script:", check_static_compliance(open(os.path.abspath(__file__)).read()))

def reads(st):
    """All reads used below. Each is one subtraction between two trays of one source."""
    st.admit()
    s = {a: r.val for a, r in st.sis.items()}
    r584, r585, r583 = s[584], s[585], s[583]
    r36, r35, r37 = s[36], s[35], st.car[37].val
    g = st.g.val
    return dict(
        seat584=r584, up585=r585, wind584_up=(r584 - r585) % 585, wind584_low=(r583 - r584) % 583,
        seat36=r36, wind36_up=(r36 - r37) % 37, wind36_low=(r35 - r36) % 35,
        j584=(-(r584 // 4)) % 146 if r584 % 4 == 0 else None,
        n585=(8 * (r585 // 65)) % 9 if r585 % 65 == 0 else None,
        n36=(7 * (r36 // 4)) % 9 if r36 % 4 == 0 else None,
        g=g, K_low=(s[LOW] % (M - 1) - g) % (M - 1), K_high=(g - s[HIGH] % (M + 1)) % (M + 1),
        lanes=tuple(st.lanes[p].val for p in S6), haab=s[365], tz=s[260])

PAGE = [("33,280", 33280, "page F24", (1, 2)), ("68,900", 68900, "page F24", (2, 3)), ("185,120", 185120, "page F24", (5, 2)),
        ("9,100", 9100, "page F24", (4, 61)), ("37,960", 37960, "page F24", (1, 0)), ("1,366,560", 1366560, "page F24", (0, 0)),
        ("35,620", 35620, "derived, not on the page", (1, 1)), ("9,360", 9360, "Thompson's amendment of 9,100", (0, 142)),
        ("2,340", 2340, "one correction", (0, 145))]
print("\nWRITTEN NUMBERS, READ THROUGH THE TRAYS")
print("number     | on 584: seat -> j | 585: value -> n | winding 584 (up/low) | on 36: seat -> n | winding 36 mod 37 | shell 30,030: g, K (low tray/high tray) | lanes 2 3 5 7 11 13")
for name, x, where, (n, j) in PAGE:
    r = reads(State.ingest(CFG, x, name, 0))
    print(f"{name:>10} | {r['seat584']:>4} -> {r['j584']:>3} | {r['up585']:>4} -> {r['n585']} | {r['wind584_up']:>4}/{r['wind584_low']:<4} | {r['seat36']:>2} -> {r['n36']} | {r['wind36_up']:>2} | {r['g']:>6}, {r['K_low']}/{r['K_high']} | {r['lanes']}  [{where}]")
    ok(name + " decodes", (r["n585"], r["j584"], r["n36"]) == (n, j, n) and r["K_low"] == r["K_high"] == x // M and r["tz"] == 0 and r["lanes"][2] == r["lanes"][5] == 0,
       f"n = {n} mod 9, j = {j} mod 146, K = {r['K_low']} on both seated trays, 260 reads 0, lanes 5 and 13 read 0")

print("\nONE CORRECTION, FOUR NULL STEPS OF 585, ON THE LIVE TRAYS (from one great cycle, 37,960)")
st = State.ingest(CFG, 37960, "gc", 0)
prev = reads(st)
first = prev
for i in range(1, 9):
    st = st.step_add(-585, i)
    r = reads(st)
    d = ((r["seat584"] - prev["seat584"] + 1) % 584, (r["up585"] - prev["up585"]) % 585, (st.sis[583].val - (prev_low + 0 if i > 1 else 37960 % 583) + 2) % 583)
    prev_low = st.sis[583].val
    print(f"  after {i} steps: seat584 {r['seat584']:>3}, 585 reads {r['up585']}, 260 reads {r['tz']:>3}, seat36 {r['seat36']:>2}, winding36 {r['wind36_up']:>2}, lanes {r['lanes']}" + ("   <- 1 Ahau again" if r["tz"] == 0 else ""))
    ok(f"step {i}", d == (0, 0, 0) and (r["tz"] == 0) == (i % 4 == 0), "seat -1, upper neighbour still, lower neighbour -2")
    prev = r
a, b = reads(State.ingest(CFG, 37960, "a", 0))["lanes"], reads(State.ingest(CFG, 35620, "b", 0))["lanes"]
ok("one correction moves lanes 7 and 11 only", [p for p, u, v in zip(S6, a, b) if u != v] == [7, 11], f"{a} -> {b}")

print("\nMONTH POSITIONS (365 tray). Place = 20 x month + day, 0 Pop = 0; the table's base is 18 Kayab = 338")
names = ["Pop", "Uo", "Zip", "Zotz", "Tzec", "Xul", "Yaxkin", "Mol", "Chen", "Yax", "Zac", "Ceh", "Mac", "Kankin", "Muan", "Pax", "Kayab", "Cumku", "Uayeb"]
for j, want in ((0, "18 Kayab"), (1, "8 Yax"), (2, "18 Uo"), (3, "13 Mac"), (4, "3 Xul"), (5, None), (6, "8 Chen")):
    p = (338 + State.ingest(CFG, 7 * 37960 - 2340 * j, "m", j).sis[365].val) % 365
    got = f"{p % 20} {names[p // 20]}"
    print(f"  j = {j}: place {p:>3} = {got}")
    if want:
        ok(f"j = {j}", got == want)

print("\nMUTANTS ON THESE READINGS (each must be refused)")
base = State.ingest(CFG, 33280, "page", 0)
def refuse(name, f):
    try:
        f().admit()
    except ContractViolation as e:
        ok(name, True, "refused: " + str(e)[:110]); return
    ok(name, False, "admitted")
def swap(sis=None, lanes=None, adj=None):
    return State(CFG, lanes or base.lanes, base.g, {**base.sis, **(sis or {})}, base.car, adj or base.adj, base.tower_readings, "page", 0)
refuse("tray 584 stepped alone by one correction day", lambda: swap(sis={584: Reading(584, 33280 - 4, "page", 0)}))
refuse("tray 585 stepped alone by one null step on 584", lambda: swap(sis={585: Reading(585, 33280 - 584, "page", 0)}))
refuse("lane 13 off by one", lambda: swap(lanes={**base.lanes, 13: Reading(13, 1, "page", 0)}))
refuse("low seated tray from 35,620", lambda: swap(sis={LOW: Reading(LOW, 35620, "derived", 0)}))
refuse("low seated tray from 35,620 with the page's label", lambda: swap(sis={LOW: Reading(LOW, 35620, "page", 0)}))
print("\nRESULT:", "ALL PASS" if BAD == 0 else f"{BAD} FAILED")
