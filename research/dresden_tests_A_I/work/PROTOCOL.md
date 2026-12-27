# Visual measurement protocol — WDL facsimile, by PDF page

## Files
- Page render (1774 x 3500 px, 140 dpi): /home/user/work/r140/pg-NN.jpg  (NN = 01..78)
- Reading tiles with rulers: /home/user/work/tiles/pg-NN/  (overview.jpg = whole page at 1/3 scale, y labels every 250;
  tileKK_yA-B.jpg = full-scale strip covering y A..B, y labels every 100 on both sides, x labels on top).
- Automatic geometry: /home/user/work/geom/pg-NN.json  (x0..x1 = this page's own width; neighbours' slivers at far left/right
  are NOT this page. "hrules" = auto-detected horizontal red rules: some are false (a row of red numerals), some faded rules are missed.
  "turq_components" = auto-detected turquoise boxes, use as pointers.)
- Earlier inventory text per page: /home/user/work/inventory_pages.json  (key = page number as a string; pages 56-78 are empty "pending" slots).
- You may crop and magnify with Python/PIL from the r140 page (e.g. 3x) whenever a count is hard to read. Run python with -I.

## Discipline
- Describe by PDF page number only. No scholarly page numbers, no glyph readings, no day/deity/animal names from scholarship,
  no dates, no calendar or astronomical interpretation. Shapes, positions, colours, counts only.
- Integers only. No decimals anywhere. A ratio is written as "a/b".
- All coordinates in the 1774 x 3500 frame (read them off the rulers; +/-15 px is fine).

## What to record
1. Registers (Test A). A register = horizontal zone bounded above and below by a red horizontal rule or by the page top/bottom edge.
   Confirm or reject each auto rule; add faded or partial rules the detector missed. Record each register's y_top, y_bottom and
   what bounds it ("rule", "partial rule x a..b", "page edge"). If part of the page is split into left/right sections with
   different rules, give section ids like "L1","R1" and say so in page_notes. Blank/illegible page: registers = [] and say why.
2. Zones inside each register, top to bottom, e.g. ["glyph_band","number_band","scene"] or ["table"] or ["scene"].
3. Dot/bar groups (Tests F, G, K, M). One group = one free-standing numeral made of dots (small filled discs) and bars (filled
   elongated strokes). value = 5*bars + dots. Do NOT count dots that belong to a sign's interior, beads/ornaments on figures,
   or decorative dots inside pictures. Shell-shaped sign: shell=true, value=null, write symbol "S" (do not convert to a number).
   orient: "upright" (bars horizontal, stacked; dots in a row) or "sideways" (bars vertical; dots in a column).
   ink: "red", "black" or "mixed" (say which part is which in note).
   pos (Test G): "top_band" (strip at top of the register above the pictures, including numbers between glyph rows there),
   "bottom_band" (strip under the pictures next to the lower boundary), "in_scene" (among/inside the pictures),
   "oval_column" (inside or directly beside a vertical column of ovals), "table" (a numbers/signs grid in a picture-less zone).
   Worn or partial group: give your working count AND "possible": [other counts the pixels still allow] AND "reason".
   Transcribe EVERY group on the page, in reading position order (top to bottom, left to right within a row).
4. Oval columns (Tests C, H, J). Oval = closed rounded outline (oval or rounded square) with interior strokes/dots, standing in a
   vertical column of 2 or more. For every such column: x_center, y_top, y_bottom, count, at_left_margin (true if it is the
   first content column at the page's left edge), y_centers (list, one per oval), and per oval whether a dot/bar group sits
   directly beside it (left or right, within one oval width) or directly above it -> paired_ovals = count of such ovals.
5. Turquoise (Test B). Blue-green/teal paint. For each painted area of real size: register id, vpos (top/middle/bottom third of
   that register), hpos (left/center/right third of the page width x0..x1), bbox [x0,y0,x1,y1], shape in a few words
   (vertical band behind a figure, patch, rectangle holding numbers, strip under a form, figure/animal body colour, ...).
6. Chains (Test D). Any chain, segmented rope or long implement made of repeated links held by or attached to a figure:
   links (integer count), held_by_figure, location. If links are uncertain give "possible".
7. Figure-animal (Test E). Any human-like figure in contact or close relation with an animal-like form (describe the form by
   shape only: long-bodied, four-legged, shelled, winged, coiled, ...). figure_rel: above / astride / beside / inside
   (in its mouth or body) / holding / under; animal_facing: left / right / up / down / unclear; register id.
8. Test I flags per register: number_only (numbers and maybe sign blocks, no picture), scene_only (pictures, no dot/bar groups).
9. Inventory check: for tests A, B, C, D, E, I and J give "agrees" / "differs" / "silent", and when it differs quote the
   inventory's words and say what the pixels show. (Pages 56-78 have no inventory text: mark all "silent".)

## Output — write exactly one file per page: /home/user/work/visual/pg-NN.json
{
 "page": 10,
 "legibility": "legible" | "partly legible" | "faded/blank",
 "auto_rules_confirmed": [1200, 2318],  "auto_rules_rejected": [],  "rules_added": [{"y":0,"x_from":0,"x_to":0,"kind":"faded|partial"}],
 "registers": [
  {"id": "1", "y_top": 83, "y_bottom": 1200, "bounded_by": "page edge / rule", "zones": ["glyph_band","number_band","scene"],
   "number_only": false, "scene_only": false,
   "groups": [ {"id":"1-01","x":520,"y":1100,"dots":3,"bars":2,"shell":false,"value":13,"ink":"red","orient":"upright",
                "pos":"top_band","beside_oval":false,"possible":[],"reason":"","note":""} ],
   "turquoise": [ {"vpos":"top","hpos":"right","bbox":[0,0,0,0],"shape":""} ],
   "figure_animal": [ {"figure_rel":"astride","animal_facing":"left","form":"long-bodied, four-legged","note":""} ],
   "chains": [ {"links":5,"possible":[],"held_by_figure":true,"x":0,"y":0,"note":""} ] }
 ],
 "oval_columns": [ {"register":"1","x_center":1100,"y_top":600,"y_bottom":1000,"count":3,"at_left_margin":false,
                    "y_centers":[640,790,940],"paired_ovals":0,"pair_detail":"none have a group beside/above"} ],
 "page_notes": "anything structural not captured above (split sections, damage, vertical rules, unusual layout)",
 "inventory_check": {"A":{"verdict":"agrees","quote":"","pixels":""}, "B":{}, "C":{}, "D":{}, "E":{}, "I":{}, "J":{}}
}
