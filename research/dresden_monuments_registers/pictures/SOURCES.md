# Pictures: sources and what each one is

Collected 2026-12-17 (UTC). Nothing here was drawn, generated, marked up or edited.

Two kinds of file:

- **Codex page**: the JPEG stored inside the repository's facsimile PDF, taken out byte for byte with `pdfimages -j`. Its SHA-256 equals that of a fresh extraction from the PDF.
- **Monument pictures**: screen pictures of the original image file as the browser showed it, fitted to the window. The content is the photographer's; only the size is smaller. The full-size original is at the link given for each.

## Codex

| File | Source | Size | SHA-256 |
|---|---|---|---|
| `pictures/codex_facsimile_PDF_page_24.jpg` | `docs/facsimile/Dresden_Codex_Facsimile_WDL_11621.pdf` in dccms, PDF page 24 (image object 150) | 684 × 1350 | 58654a8dc8b8d456ff56c345a63a1a6637e46d96c6290a1a15fe1c260d978528 |

Where the "yellow" class sits on this page (integer classifier in `scripts/colour_records.py`: saturation ≥ 64 of 255, hue 35–69). Leaf rectangle rows 47–1292, split into tenths from the top:

| Tenth from top | Rows | Pixels in the class | Mean colour of those pixels (R, G, B) |
|---|---|---|---|
| 1 | 47–170 | 4,912 | 126, 112, 89 |
| 2 | 171–295 | 176 | 106, 95, 76 |
| 3 | 296–419 | 30 | 105, 94, 76 |
| 4 | 420–544 | 60 | 105, 94, 76 |
| 5 | 545–669 | 4 | 75, 67, 54 |
| 6 | 670–793 | 22 | 89, 79, 64 |
| 7 | 794–918 | 14 | 64, 58, 45 |
| 8 | 919–1042 | 12 | 71, 64, 51 |
| 9 | 1043–1167 | 21 | 71, 63, 50 |
| 10 | 1168–1292 | 39 | 61, 55, 44 |
| All | 47–1292 | 5,290 | |

4,912 of the 5,290 (93 in 100) are in the top tenth, the frayed tan fibre band along the top edge of the leaf. Their mean colour is a tan-brown, not a painted yellow.

## Monuments

| File | What it is | Author, date | Licence | Original (full size) | Shown at |
|---|---|---|---|---|---|
| `screenshots/page-2026-12-17T00-09-03-515Z.png` | Quiriguá Stela C, east side. Maudslay, *Biologia Centrali-Americana, Archaeology*, Vol. II, Plate 17, unretouched photograph, with the plate's own caption | A. P. Maudslay; Vol. II published within the series' run, 1889–1902 | Public domain (age) | https://www.mesoweb.com/publications/Maudslay/V2_orig/V2Plate017.html (larger scan of the same plate) | Mesoweb's "browsing size" page, https://www.mesoweb.com/publications/Maudslay/V2_orig_50/V2Plate017.html |
| `screenshots/page-2026-12-17T00-10-08-222Z.png` | Quiriguá Stela C, east face, upper text, under its shelter | Dennis G. Jarvis, 19 Feb 2007 (Nikon Coolpix 8800) | CC BY-SA 2.0 | https://commons.wikimedia.org/wiki/File:Flickr_-_archer10_(Dennis)_-_Guatemala-0572.jpg (2448 × 3264) | 750 × 992 |
| `screenshots/page-2026-12-17T00-10-26-596Z.png` | Tortuguero Monument 6 as displayed in a museum | Alfonsobouchot, 17 Mar 2012 | CC BY-SA 3.0 | https://commons.wikimedia.org/wiki/File:Estela_6_de_Tortuguero._Tabasco.JPG (2170 × 2112) | 1020 × 992 |
| `screenshots/page-2026-12-17T00-10-38-531Z.png` | Cobá Stela 1, front, under its shelter | Dennis G. Jarvis, 7 May 2010 (Nikon D300) | CC BY-SA 2.0 | https://commons.wikimedia.org/wiki/File:Stela_1,_Coba.jpg (2848 × 4288) | 660 × 992 |

What each picture shows and does not show:

- **Stela C, Plate 17**: the whole stela at an angle in the 1880s forest clearing; the east-side text is two columns of blocks along the narrow face. At this size the blocks are not readable one by one.
- **Stela C, 2007**: the upper part of the same east face, close and nearly square-on. A large block spans the top; under it are paired blocks in two columns. Columns of dots are visible at the left edge of several blocks. The lower part of the face is outside this photograph.
- **Tortuguero Monument 6**: the display combines three things. The stone pieces (cream colour), white etched glass panels that fill in the missing parts (these are not stone), and a museum panel on the right with line drawings of the final passage and the museum's own Spanish reading of it. Only the stone is the monument.
- **Cobá Stela 1**: the front face with a standing figure in the middle and blocks in rows around it. The surface is weathered and the blocks are faint; individual numbers cannot be pointed out in this photograph.
