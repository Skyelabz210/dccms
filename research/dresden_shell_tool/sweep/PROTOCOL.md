# Sweep protocol: shell objects and dot-ringed icons in the Dresden Codex (WDL facsimile)

You are one of six parallel readers. Read only your pages. Describe what is drawn by visible form, colour and count.
Never use deity names, glyph names, day-sign names or scholarly section labels. Never call any tool whose name starts
with mcp__hearthbot__. Write only inside /home/user/shellwork/sweep/. No network.

## Source
- Page images: /tmp/shell/native/p-NNN.jpg, where NNN = PDF page - 1, zero-padded (PDF 1 = p-000.jpg). Each is 684 x 1350 px,
  the native resolution of the WDL facsimile. All coordinates you record are native pixels (x to the right, y down).
- Crop tool: `python3 -I /home/user/shellwork/scripts/crop.py PDF x0 y0 x1 y1 SCALE OUT.png`
  (upscaling only helps the eye; it adds no detail).
- Page key (for the `f_key` field): PDF 1-28 = F1-F28; PDF 29, 30, 31, 64 = no F number (pale leaves);
  PDF 32-63 = F29-F60 (F = PDF - 3); PDF 65-78 = F61-F74 (F = PDF - 4).
- Registers: count from the top, separated by the horizontal red rules. If a page has no rule, register = 1.

## How to look
For every page: view it in 6 tiles (2 columns x 3 rows: x 0-350 and 334-684; y 0-470, 440-910, 880-1350) at SCALE 3.
Then crop every candidate at SCALE 5 or 6 and save that crop as /home/user/shellwork/sweep/crops/pdfNN_KIND_i.png
(NN = two-digit PDF page, KIND = shell or ring, i = 1, 2, ...). Count from the SCALE 5-6 crop.

## Category A: shell objects ("shell")
Anything that could be a shell, carapace, turtle or turtle-like body, plated or scaled body, shell-shaped seat or throne,
rimmed bowl, basin or vessel, round shield or disc with divisions, and any scene where a figure is making, binding,
joining, holding up or assembling an object (a tool being made). Include doubtful cases and say why they are doubtful.
Record:
- pdf, f_key, register, bbox [x0,y0,x1,y1] native
- form: plain description of the outline and inner marks
- divisions: every count you can make of plates, scutes, ribs, bands, rings, discs, scallops, segments, spokes or
  marginal notches, each named by what was counted, e.g. {"rim scallops": 7, "inner bands": 3}. Give a range if unsure.
- colours: which inks/paints fill or outline it (black line, red, turquoise/blue-green, yellow/ochre, white, maroon)
- touching: what touches or sits next to it (figure seated on it, figure holding it, numeral, glyph, serpent, water)
- confidence that it is a shell or carapace: high / medium / low, and the reason

## Category B: dot-ringed icons ("ring")
Any glyph, cartouche, disc or icon that is surrounded (wholly or nearly) by a ring or border made of separate dots, with a
hollow (empty) centre or with a glyph inside. Do NOT include ordinary solid-line cartouches, open dotted strands, dotted
hair/beard lines or rows of numeral dots. If a dotted border is open (does not close), include it with closed=false.
Record:
- pdf, f_key, register, bbox native
- ring_shape: circle / oval / rounded square / other
- rings: number of concentric dotted rings
- dots_per_ring: exact count for each ring, counted on the SCALE 5-6 crop dot by dot (state how many are worn or
  uncertain, e.g. {"count": 14, "uncertain": 2}); also note gaps
- centre: "empty" or a plain description of the marks inside
- numeral_adjacent: any bar-dot numeral immediately left / right / above / below (give dots, bars, ink colour)
- closed: true / false

## Also record ("zero")
Red lens- or eye-shaped signs (an oval with pointed ends, red, often with pale strokes inside) standing in number rows or
tables on pages OTHER than PDF 52-62, 65-68 and 76: just pdf, bbox and count per row. (Those pages are already counted.)

## Hints from a first look (check them; find everything else too)
See /home/user/shellwork/notes/survey_01_34.md and survey_35_78.md. These are rough and may be wrong.

## Output
Write one JSON file per page: /home/user/shellwork/sweep/pdf_NN.json with keys
{"pdf":N, "f_key":"F..", "shell":[...], "ring":[...], "zero":[...], "notes":"..."}.
Pages with nothing get empty lists and a one-line note. Your final message: one line per page with the counts and the
strongest items, and anything you could not settle.
