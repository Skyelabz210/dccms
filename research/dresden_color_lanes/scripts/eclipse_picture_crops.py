# Cut the pictures of the eclipse table (PDF 54-61 = F51-F58) straight out of the WDL facsimile page images.
# Unaltered: native pixels, no scaling, no color change, no marks. Boxes were set by eye on the page images
# and are listed here and in eclipse_pictures.csv so anyone can cut the same areas again.
import csv
from PIL import Image
SRC = '/tmp/wdl/p-%03d.jpg'   # pdfimages -j docs/facsimile/Dresden_Codex_Facsimile_WDL_11621.pdf -> PDF page n = p-(n-1).jpg, 684 x 1350
OUT = '/mnt/project-files/dresden_color_lanes/'
BOXES = [  # pdf_page, f_page, name, (x0, y0, x1, y1) in facsimile pixels
 (55, 52, 'lower_left',  (80, 965, 305, 1300)),
 (56, 53, 'upper_mid',   (245, 350, 425, 670)),
 (56, 53, 'lower_mid',   (210, 935, 405, 1295)),
 (57, 54, 'lower_right', (330, 950, 540, 1270)),
 (58, 55, 'upper_left',  (80, 355, 270, 680)),
 (59, 56, 'upper_left',  (145, 355, 365, 660)),
 (59, 56, 'lower_left',  (70, 970, 270, 1305)),
 (60, 57, 'upper_right', (375, 350, 590, 675)),
 (60, 57, 'lower_mid',   (290, 925, 470, 1295)),
 (61, 58, 'lower_left',  (190, 985, 375, 1295)),
 (61, 58, 'blue_panel',  (392, 1145, 602, 1295)),
]
rows = []
for pdf, f, name, box in BOXES:
    im = Image.open(SRC % (pdf - 1))
    c = im.crop(box)
    fn = 'crops/eclipse_pictures/PDF%02d_F%02d_%s.png' % (pdf, f, name)
    c.save(OUT + fn)
    rows.append({'pdf_page': pdf, 'f_page': f, 'picture': name, 'x0': box[0], 'y0': box[1], 'x1': box[2], 'y1': box[3],
                 'width_px': box[2] - box[0], 'height_px': box[3] - box[1], 'crop_file': fn,
                 'source': 'WDL facsimile (docs/facsimile/Dresden_Codex_Facsimile_WDL_11621.pdf), PDF page %d, native pixels' % pdf})
    print(fn, c.size)
w = csv.DictWriter(open(OUT + 'eclipse_pictures.csv', 'w', newline=''), fieldnames=list(rows[0]))
w.writeheader(); w.writerows(rows)
