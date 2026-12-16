"""Every place in this reading where the codex's own data call for the K-Elimination step.
Exact integers only. His step: value = r + M*K, K = (s - r) * u mod A, u = M^-1 mod A.
For overlapping anchors (gcd g > 1): compatible iff (s - r) % g == 0, then K = ((s - r)//g) * u mod (A//g), u = (M//g)^-1 mod (A//g)."""

def inv(a, m):
    return pow(a, -1, m)

def kelim(r, s, M, A):
    return (s - r) * inv(M, A) % A

print('1. Day-count pair (coefficient mod 13, sign mod 20): M = 20, A = 13, u =', inv(20, 13))
ok = all(r + 20 * kelim(r, s, 20, 13) == n for n in range(260) for r, s in [(n % 20, n % 13)])
print('   all 260 days read back from (sign, coefficient):', ok)

print('2. Eclipse stations, residuals of (written date - previous date - written step):')
for st, where, r, s in [(7, 'F54a col 0 (PDF 57)', 1, 1), (11, 'F54a col 4 (PDF 57)', 10, 0), (12, 'F54a col 5 (PDF 57)', 10, 0),
                        (14, 'F55a col 0 (PDF 58)', 1, 1), (26, 'F57a col 3 (PDF 60)', 11, 10), (29, 'F58a col 2 (PDF 61)', 1, 1),
                        (37, 'F52b col 0 (PDF 55)', 1, 1), (50, 'F54b col 4 (PDF 57)', 0, 7), (52, 'F55b col 1 (PDF 58)', 1, 1),
                        (60, 'F56b col 1 (PDF 59)', 1, 1)]:
    K = kelim(r, s, 20, 13); d = r + 20 * K
    print(f'   station {st:2d} {where}: r = {r:2d}, s = {s:2d} -> K = {K:2d}, displacement {d} = {d if d <= 130 else d - 260:+d}')

print('3. F25-F28 (PDF 25-28): sign lane alone, stride 65 or 365 (both 5 mod 20), anchors 20 and 65 share g = 5')
for page, (first, follow) in zip(('F25', 'F26', 'F27', 'F28'), [(12, 13), (17, 18), (2, 3), (7, 8)]):
    d1, d2 = (first - 12) % 20, (follow - 13) % 20
    print(f'   {page}: gaps {d1}, {d2} from Eb, Ben; compatible {d1 % 5 == 0 and d2 % 5 == 0}; carrier k mod 4 = {d1 // 5}')
print('   365 k mod 20 == 5 k mod 20 and 65 k mod 20 == 5 k mod 20 for all k mod 4:',
      all(365 * k % 20 == 5 * k % 20 == 65 * k % 20 for k in range(4)))
print('   coefficient lane: 365 mod 13 =', 365 % 13, '; 65 mod 13 =', 65 % 13)
grid = {(k % 4, k % 13): k for k in range(52)}
print('   page x row grid (4, 13), u = 4^-1 mod 13 =', inv(4, 13), '; all 52 cells read back:',
      all(r + 4 * kelim(r, s, 4, 13) == k for (r, s), k in grid.items()))
starts = sorted(365 * k % 260 for k in range(52))
print('   year starts 365 k mod 260, k = 0..51: 52 distinct =', len(set(starts)) == 52,
      '; equal to the days 0 mod 5 of the 260:', starts == list(range(0, 260, 5)))
print('   sign of 365 k = 5 (k mod 4) mod 20 and coefficient = k mod 13 for all 52:',
      all(365 * k % 20 == 5 * (k % 4) and 365 * k % 13 == k % 13 for k in range(52)))

print('4. Calendar Round, anchors 260 and 365, g = 5, u = 52^-1 mod 73 =', inv(52, 73))
good = 0; bad = 0
for v in range(18980):
    t, h = v % 260, v % 365
    assert (h - t) % 5 == 0
    K = ((h - t) // 5) * inv(52, 73) % 73
    good += (t + 260 * K == v)
for t in range(260):
    for h in range(365):
        bad += (h - t) % 5 != 0
print('   all 18,980 days read back from (260-place, 365-place):', good == 18980, '; incompatible pairs rejected:', bad, '= 94,900 - 18,980:', bad == 94900 - 18980)

print('5. Venus totals in his star frame, anchors 72 and 73 (A = M + 1, u = 72^-1 mod 73 =', inv(72, 73), ', so K = r - s mod 73)')
for n in range(1, 6):
    for v in (584 * n - 8, 584 * n):
        r, s = v % 72, v % 73; K = (r - s) % 73
        assert r + 72 * K == v
        print(f'   cycle {n}: total {v:5d}: r = {r:2d}, s = {s:2d}, K = {K}' + ('   (the written 8 follows)' if v % 584 else ''))
print('   K = 8n before and after the written 8 in every cycle:',
      all(((584 * n - 8) % 72 - (584 * n - 8) % 73) % 73 == 8 * n == ((584 * n) % 72 - (584 * n) % 73) % 73 for n in range(1, 6)))

print('6. Place-value numbers: the lowest place is the sign-lane residue r (the first place counts to 20)')
for v in (2200, 820, 910, 1160, 1168, 1404, 1494, 1744, 1752, 2920, 11960):
    places = []; x = v
    places.append(x % 20); x //= 20; places.append(x % 18); x //= 18
    while x: places.append(x % 20); x //= 20
    r, s = v % 20, v % 13
    print(f'   {v:5d} = {".".join(map(str, reversed(places)))}: lowest place {places[0]} = v mod 20; K(20,13) = {kelim(r, s, 20, 13)} = (v div 20) mod 13 = {(v // 20) % 13}')
