"""Merge the shell-object and dot-ring records into two CSV catalogs.
Sources, in order of weight: (1) Claude's own crops and counts (this task); (2) the tile sweep readers' JSON
(22 pages: PDF 1-4, 14-17, 27-28, 40-42, 53-57, 66-69); (3) the first survey of all 78 pages (location only)."""
import csv, json, glob
PK = lambda p: f"F{p}" if p <= 28 else ("unnumbered leaf" if p in (29, 30, 31, 64) else (f"F{p-3}" if p <= 63 else f"F{p-4}"))
objs = [
 dict(pdf=42, register="3", bbox="455,1224,570,1284", kind="banded oval body under a seated figure",
      form="black outer outline; turquoise lens-shaped core; two thick black crescent bands above and three thin curved bands below sweep from the left; three round discs (left end, lower middle, right end)",
      divisions="discs 3; upper crescent bands 2; lower bands 3", colours="black line, turquoise core, pale discs",
      touching="a cross-legged figure sits on it; red rule directly below", confidence="medium: the closest drawing to a shell or carapace in the codex; reads as a rimmed shell or vessel seen from above",
      crop="crops/obj_PDF42_R3_banded_oval.jpg", source="Claude crop and count"),
 dict(pdf=73, register="2", bbox="80,1205,285,1320", kind="long seat with hooked top edge and ribs",
      form="long rounded body; a dashed line runs under the upper rim; curled hooks stand on the top edge; upright strokes hang below; dark-spotted rounded end at left",
      divisions="top hooks 4; under-strokes 6 (one more possible); dashed line 1", colours="black line, pale fill",
      touching="seated figure on it (left); red rule below", confidence="medium: shell-shaped seat",
      crop="crops/obj_PDF73_R2_scalloped_seat.jpg", source="Claude crop and count"),
 dict(pdf=73, register="1", bbox="105,520,280,720", kind="banded lower body of a standing figure",
      form="two legs drawn as banded columns: left turquoise and white, right red and white; serrated spikes along the outer edges",
      divisions="turquoise bands 5; red bands 7; edge spikes about 5 per side", colours="turquoise, red, white, black line",
      touching="figure's upper body above; scroll base below", confidence="low: banded body, not a shell",
      crop="crops/obj_PDF73_R1_banded_body.jpg", source="Claude crop and count"),
 dict(pdf=4, register="2", bbox="160,500,640,870", kind="plated long body with compartments",
      form="long turquoise body with a fine black grid (scales); red posts cut it into compartments, each holding a pale face; serrated top edge with red-capped points; head at left with a column of discs down the neck",
      divisions="compartments about 4 (red posts 3); faces 4-5; neck discs 6", colours="turquoise, red, black line, pale faces",
      touching="numeral rows above and below; continues to the right edge of the leaf", confidence="medium: a plated, segmented body holding faces in compartments",
      crop="crops/obj_PDF04_R2_plated_body.jpg", source="Claude crop and count; sweep reader"),
 dict(pdf=27, register="1", bbox="262,440,340,515", kind="round disc worn at the waist",
      form="outer circle with small hollow knobs on its rim; a ring of short rectangular marks inside; inner double circle with a central opening through which a strap passes; right half hidden by the figure",
      divisions="rim knobs 6 visible; ring marks 7 visible (about half the disc shows)", colours="black line",
      touching="the chain-staff figure standing on the four-disc frame", confidence="low: a worn disc, not a shell",
      crop="crops/obj_PDF27_R1_waist_disc.jpg", source="Claude crop and count; sweep reader"),
 dict(pdf=28, register="1", bbox="290,492,356,554", kind="round disc worn at the waist (same as PDF 27)",
      form="same construction as PDF 27, partly covered", divisions="rim knobs 4 visible", colours="black line",
      touching="chain-staff figure", confidence="low", crop="", source="sweep reader"),
 dict(pdf=55, register="2", bbox="160,1100,213,1150", kind="rimmed rounded-square disc on crossed arms",
      form="double rim; pale field; small ring at the centre; paired short strokes at the four sides; small rings at the corners outside",
      divisions="sides with marks 4; rims 2; centre ring 1", colours="black line", touching="hanging banded structure with four crossed arms",
      confidence="low: a quartered disc", crop="crops/obj_PDF55_R2_rimmed_disc.jpg", source="Claude crop; sweep reader"),
 dict(pdf=57, register="2", bbox="389,1100,443,1150", kind="rimmed rounded-square disc on a diagonal staff",
      form="same construction as PDF 55", divisions="sides with paired marks 4; rims 2; centre ring 1", colours="black line",
      touching="diagonal staff", confidence="low", crop="", source="sweep reader"),
 dict(pdf=39, register="2", bbox="455,770,560,925", kind="round body ringed with dots",
      form="large round body with an inner circle; an arc of separate dots runs around the inner circle; a curled head-like top; a pendant star-like mark below",
      divisions="dots about 14-16 (worn)", colours="black line, pale", touching="seated figure to the left",
      confidence="medium: round body with a dotted inner ring", crop="crops/obj_PDF39_R2_dotted_round_body.jpg", source="Claude crop"),
 dict(pdf=15, register="2", bbox="525,800,590,870", kind="dome with one banded row of cells",
      form="dome or bag; one horizontal band split into 3 cells holding small marks", divisions="band cells 3", colours="black line",
      touching="at the feet of a figure", confidence="low: bag or basket", crop="crops/obj_PDF15_R2_grid_dome.jpg", source="Claude crop; sweep reader"),
 dict(pdf=53, register="3", bbox="388,1158,462,1228", kind="rayed disc with a dotted red rim",
      form="pale round centre; rim drawn as a line of small red dots; outer band of radial wedges", divisions="radial wedges 8-12 visible (part hidden)",
      colours="red dots, black line, turquoise patch", touching="reclining figure in front", confidence="low", crop="", source="sweep reader"),
 dict(pdf=41, register="3", bbox="115,1230,250,1285", kind="shallow basin with water",
      form="wide basin, double lower rim, curled ends, turquoise water inside", divisions="rim lines 2; end curls 2",
      colours="black line, turquoise", touching="a figure's foot dips into it", confidence="low: vessel", crop="", source="sweep reader"),
]
# survey-only locations on pages the tile sweep did not reach
survey = [(5,"2","55,645,215,865","turquoise net-patterned creature body"),(26,"1","240,455,295,515","round disc with inner ring and dots held by the figure"),
          (26,"1","485,305,560,375","dotted round mass on the figure's back"),(27,"1","250,545,550,615","bracketed frame standing on four discs (the sled)"),
          (28,"1","270,580,560,650","the same frame on discs"),(39,"3","285,1270,410,1330","rounded seat or vessel with dotted rim and discs"),
          (43,"1","340,410,450,460","long rounded dotted body under a seated figure"),(43,"2","425,630,560,830","inverted animal with a round dotted body"),
          (44,"2","420,730,480,830","large blank oval"),(49,"2","330,840,400,900","round shield with ring and dots held by a figure"),
          (63,"1","115,975,200,1040","wheel-like disc with spokes on a staff"),(63,"1","520,1065,575,1110","round shield"),
          (70,"1","180,515,240,580","round shield held by a figure"),(70,"1","450,515,525,580","object ringed with dots held by a figure"),
          (71,"1","345,505,415,570","large disc with a dotted rim held by a figure"),(71,"1","535,515,595,580","figure-eight-shaped object")]
for p, reg, bb, k in survey:
    objs.append(dict(pdf=p, register=reg, bbox=bb, kind=k, form="", divisions="not counted", colours="", touching="",
                     confidence="survey location only", crop="", source="first survey (native page)"))
seen = {(o["pdf"], o["bbox"]) for o in objs}
for f in sorted(glob.glob("sweep/pdf_*.json")):
    d = json.load(open(f))
    for e in d.get("shell", []):
        bb = ",".join(map(str, e.get("bbox", [])))
        if any(o["pdf"] == d["pdf"] and o["bbox"] == bb for o in objs): continue
        objs.append(dict(pdf=d["pdf"], register=str(e.get("register", "")), bbox=bb, kind="(sweep item)", form=e.get("form", ""),
                         divisions=json.dumps(e.get("divisions", {})), colours=json.dumps(e.get("colours", "")), touching=json.dumps(e.get("touching", "")),
                         confidence=str(e.get("confidence", "")), crop="", source="sweep reader"))
for o in objs: o["f_key"] = PK(o["pdf"])
objs.sort(key=lambda o: (o["pdf"], o["bbox"]))
cols = ["pdf", "f_key", "register", "bbox", "kind", "form", "divisions", "colours", "touching", "confidence", "crop", "source"]
with open("data/shell_objects.csv", "w", newline="") as f:
    w = csv.DictWriter(f, fieldnames=cols); w.writeheader(); w.writerows(objs)
rings = [
 dict(pdf=p, register="1 (top text)", bbox=bb, shape=sh, rings=1, dots=dots, centre="two facing crescents joined by a short double bar; otherwise empty",
      numeral_before=n, closed="true", crop=f"crops/ring_PDF{p}_cartouche_dots.png", source="Claude: integer detector vetted by eye")
 for p, bb, sh, dots, n in [(25, "405,168,462,221", "round", "30-35 (25 sure)", "9 (4 dots, 1 bar)"),
                            (26, "393,219,466,268", "rounded rectangle", "42-44 (native 40-44, 34 sure; his screenshot 42-46)", "7 (2 dots, 1 bar)"),
                            (27, "538,160,602,213", "rounded square", "31-35 (31 sure)", "11 (1 dot, 2 bars)"),
                            (28, "427,214,494,266", "rounded rectangle", "37-42 (37 sure)", "6 (1 dot, 1 bar)")]]
for p, bb, k in [(19, "505,580,580,625", "glyph with a dotted rounded-rectangle outline"), (59, "95,895,160,940", "dotted circle with an X"),
                 (18, "440,960,490,990", "small hollow dotted outline near a numeral")]:
    rings.append(dict(pdf=p, register="", bbox=bb, shape="", rings="", dots="not counted", centre=k, numeral_before="", closed="", crop="", source="first survey"))
for f in sorted(glob.glob("sweep/pdf_*.json")):
    d = json.load(open(f))
    for e in d.get("ring", []):
        dp = e.get("dots_per_ring", [])
        dots = "; ".join(f"{q.get('ring', q.get('segment', 'ring'))}: {q.get('count')} (±{q.get('uncertain', '?')})" if isinstance(q, dict) else str(q) for q in dp)
        rings.append(dict(pdf=d["pdf"], register=str(e.get("register", "")), bbox=",".join(map(str, e.get("bbox", []))), shape=e.get("ring_shape", ""),
                          rings=e.get("rings", ""), dots=dots, centre=e.get("centre", ""), numeral_before=e.get("numeral_adjacent", ""),
                          closed=str(e.get("closed", "")), crop="", source="sweep reader"))
for r in rings: r["f_key"] = PK(r["pdf"])
rings.sort(key=lambda r: r["pdf"])
cols = ["pdf", "f_key", "register", "bbox", "shape", "rings", "dots", "centre", "numeral_before", "closed", "crop", "source"]
with open("data/dot_rings.csv", "w", newline="") as f:
    w = csv.DictWriter(f, fieldnames=cols); w.writeheader(); w.writerows(rings)
print("objects", len(objs), "rings", len(rings), "closed rings", sum(1 for r in rings if r["closed"] in ("true", "True")))
