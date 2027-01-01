# Boundary orbit projection theorem (1 Jan 2027)

- `THEOREM.md`: definitions, the star homomorphism, the projection theorem with proof, corollaries, the three worked cases (47, 47, 27,723 states), the Codex search targets as exact tests, verification record, next tests.
- `PREREG.md` (+ `.sha256`): predictions written before any script.
- `scripts/`: `bo_lib.py` (exact helpers), `verify_numbers.py`, `theorem_exhaustive.py [Mmax Rmax]`, `corollary_checks.py`, `cram_orbit_run.py` (needs `CRAM_AGENTS_MD=<Theory-of-the-One>/AGENTS.md`; loads `cram_preflight_pr40.py`, a copy of PR 40's `tests/cram_preflight.py`), `codex_signatures.py`, `codex_stations.py <stations csv>` (the 69 eclipse stations of research/dresden_theory_of_one_reading/data/).
- `outputs/`: the printed output of every script, as run.
- `lean/BoundaryOrbit.lean`: Lean 4 statement (not compiled here).

Standard library Python 3 only. Run each script with `python3 -I`.
