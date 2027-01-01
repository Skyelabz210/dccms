# Preregistration: boundary orbit projection theorem (written 1 Jan 2027 before any script below exists)

Source of the claims: the pasted analysis in Acid's message of 1 Jan 2027 13:18 UTC ("Formalize this"), written by another assistant. Numbers below are that text's numbers; each is a prediction the scripts check with exact integers only.

Setup. M = 30,030 (Safe Basis {2,3,5,7,11,13}, unbroken). B_k = M^k - 1 for k >= 0. x * y = x + y + xy (the star). For a modulus R: R_M = the part of R made of primes dividing M (read as the limit of gcd(R, M^k)), R_M' = R / R_M. tau = least k with R_M | M^k. T = multiplicative order of M mod R_M' (T = 1 when R_M' = 1).

Predictions.
- V1. 1 + (x * y) = (1 + x)(1 + y) and B_{a+b} = B_a * B_b for all a, b >= 0.
- V2. L = lcm(260, 365, 584, 11960) = 873,080 = 520 x 1,679; gcd(L, M) = 130; R_M(L) = 520; R_M'(L) = 1,679 = 23 x 73.
- V3. P = lcm(L, M) = 201,681,480 = 120,120 x 1,679; R_M(P) = 120,120.
- V4. tau(L) = tau(P) = 3; ord_23(M) = 22; ord_73(M) = 4; T = 44; M^44 = 1 mod 1,679; M^44 = 0 mod 8.
- V5. B_k mod 8 for k = 0..5: 0, 5, 3, 7, 7, 7.
- V6. Distinct states of B_k mod L and mod P: 47 each; first repeat B_3 = B_47; no repeat with indices below (3, 47).
- V7. Standard seven sisters (34, 57, 115, 203, 341, 481, 584) from Acid's Dec 29 record: R7 = lcm = 120,120 x (17 x 19 x 23 x 29 x 31 x 37 x 73); orders 8, 18, 22, 28, 30, 12, 4; T = 27,720; distinct states 27,723; first repeat B_3 = B_27723.
- V8. X_K = r + 65K mod 584 has period 584 (gcd(65, 584) = 1).
- V9. lcm(260, 365, 584) = 37,960; lcm(260, 365, 584, 11960) = 873,080 = 23 x 37,960.
- G1 (general theorem). For every M >= 1 and R >= 1: the number of distinct values of B_k mod R is tau + T; the first repeat is B_tau = B_(tau+T); tau also equals max over p^e || R_M of ceil(e / v_p(M)). Checked exhaustively for 1 <= M <= 120, 1 <= R <= 400 (48,000 pairs), and on the sister moduli above. Kill: any pair where the enumerated count differs.
- G2 (reading on the Safe Basis, Claude's): for k >= 1, B_k reads M - 1 (seat -1) on every lane and its winding over 30,030 is B_(k-1). Kill: any k where the contract module reads otherwise.
- G3 (contract run): each B_k (k = 0..60, and k = 100, 500, 1000) ingested as its own written state through Acid's contract module (AGENTS.md sha256 8d52b69b..., PR 40 preflight, four controls first); transduction to L, P, 1,679, 520, 120,120, R7 equals the oracle pow(M, k, R) - 1 mod R; K read on sisters 873,080 and 1,679 equals B_(k-1) mod the reduced modulus. Kill: any mismatch.
