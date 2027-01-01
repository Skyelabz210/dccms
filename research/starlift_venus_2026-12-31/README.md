# StarLift and Venus correction research pack

31 December 2026. Start with `PAPER.pdf`.

| file | what it holds |
|---|---|
| `PAPER.pdf`, `PAPER.md` | the discovery, the proofs, the pages, the frictions with their tests |
| `SOURCES.md` | every historical claim, who said it, and what the source shows |
| `CORRECTIONS.md` | fixes to earlier texts, and the matches still waiting for a derivation |
| `OUTPUTS.md` | the exact output of every run |
| `PREREGISTRATION.md`, `_2`, `_3` | predictions, each hashed before its run |
| `scripts/` | s1 the machine path, s2 the independent route, s3 to s6 the follow-ups |
| `logs/` | the outputs as files |
| `images/` | unaltered page images and one crop |
| `inputs/` | the white paper, its script and the conjunction table |

Run any script with `python3 -I scripts/NAME.py`. Python 3.10 or later, nothing to install. Every value is an exact whole number or fraction. `s2_route.py` draws a new seed each time and prints it; add a number to repeat a run.

`s1` runs on the record's contract module `cram_contract_v3_4.py`, copied unchanged from the main branch of Theory-of-the-One. `s2` to `s6` share no code with it. `make_pdf.py` only lays out the paper; run it from this folder, with reportlab and pillow installed.

One prediction missed: 364, in the first list. It is kept as it fell, and paper section 3 says what came of it.
