# Part A: ledger reproduction (gate A)

MEASURED. Integers only. Script: `R/analysis/scripts/a_ledger_repro.py` (with `tone5_v1.py`). Not the owner's CRAM path.

## 1. Result

**Gate A: PASS.** 78 of 78 ledger rows match in every column.

- File level: `ledger_repro.csv` is byte-identical to `prior_session/white_field_ledger.csv` (sha256 of mine `173f6ec5c43a1e79a69063a2af1ae2f13ac7f632f31848efda77a88ac715a2d3`, of the earlier file `173f6ec5c43a1e79a69063a2af1ae2f13ac7f632f31848efda77a88ac715a2d3`).
- 12 columns recomputed from the pixels (6 class shares, white centre cx and cy, row profile, column profile, warmth left and right) x 78 pages = 936 values; **936 match exactly, 0 differ**.
- The 3 identity columns (`order`, `pdf_page`, `page`) are carried: `pdf_page` is the key I recompute under, `page` is the label from `page_key.json`, `order` is the order of the owner's stitched video (not recomputable without the video; compared with `page_key.json` ledger.video_order, which was copied from the same ledger, so this is a consistency check, not an independent one).
- No mismatch in any page or column. The JPEG decoder (Pillow 13.0.0, libjpeg-turbo) gives exactly the pixels the earlier session's decoder gave, at least to the resolution of these statistics.

**What the pass verifies, stated plainly:** the 78 page images on disk are content-identical to the ones the earlier session measured. The earlier session hashed only six of them (pdf 24, 49, 50, 51, 52, 53); those six are also byte-identical here (sha256 equal, section 4). For the other 72 pages this is a content check by 936 recomputed statistics (class shares in per mille, white centroid, 24 row bands, 12 column bands, warmth halves) rather than a byte hash, because no earlier hashes of those 72 exist. A different image giving all 12 statistics identical on a page is not impossible in principle but would be a coincidence on every one of 78 pages.

Scope limit: three of the twelve statistic groups (row profile, column profile, warmth halves) are computed by code that is not in `white_field.py`; I inferred their definitions (section 2) and they reproduce all 78 rows exactly. That shows the inferred definitions equal the earlier ones on these images; it is not independent of the inference.

## 2. Setup

- Inputs: `SPR/shared/wdl_raw/wdl_pdf01.jpg` .. `wdl_pdf78.jpg` (SPR = `/tmp/claude-0/s/781055622031/scratchpad`). Note: the brief defines SP as `.../work/t2/` but the shared inputs sit under the scratchpad root, so inputs are read from SPR and my intermediates go to `.../work/t2/`. Sizes: 684 x 1350 (78 pages).
- Transform: TONE5_v1 copied verbatim from `harness_x/white_field.py` (sha256 of that file `5d4826549b444c91437c9a30a3dfdb5f06ec114337038e373336050de1abaffa`; lines 24-26, 43-53 and 56-78 copied; `diff` of my block against those source lines is empty). The harness file was read, not run. Same classes, same ROI (x 12 to 88 per cent, y 6 to 94 per cent), same 24 x 12 grid, integer arithmetic.
- Pixel decoder: Pillow 13.0.0 `Image.open(path).convert('RGB')` (libjpeg-turbo), the same call as the source.
- Columns that `white_field.py` does not compute. The ledger has `row_profile`, `col_profile`, `warmth_left`, `warmth_right`; the source file returns the 24 x 12 `grid` and `warm` arrays but has no code that writes the ledger. I coded 8 (row profile), 7 (column profile) and 8 (warmth) candidate definitions in a scratch script (cell-mean vs band pixel count, floor vs round, cell maximum, grid halves vs pixel halves, mean vs median, outer thirds; some candidates are mathematically equivalent to each other) and tested them against the ledger; exactly one definition of each column reproduces all 78 pages:
  - `row_profile[r]` = `min(9, (sum of the 12 cell shares of row r) // 1200)` (digit = mean cell share in hundreds of per mille, floor; the cap never acts).
  - `col_profile[c]` = `min(9, (sum of the 24 cell shares of column c) // 2400)`.
  - `warmth_left` / `warmth_right` = mean of the per-cell warmth `warm[r][c]` over the 24 x 6 cells of the left / right half of the 12 grid columns, truncated toward zero (integer: `sum // 144`; numpy `int(mean)` gives the same on all 78 pages, asserted in the script).
  The band-count variant of the profiles (white pixels of the band over the band area) matches 74 of 78 pages, so the profiles are the mean of the grid cells, not a recount of pixels.
- Comparison: string equality of every recomputed column with `R/prior_session/white_field_ledger.csv`, page by page (key `pdf_page`).

## 3. Decoder sensitivity

A second decoder was run as a cross-check only (not the gate): OpenCV 5.1.0 on the same 78 files, same verbatim transform on its pixels. Pixel arrays identical to Pillow's on 78 of 78 pages (largest single-pixel difference on any page: 0). Ledger rows matching in all 12 recomputed columns with the OpenCV decode: 78 of 78.

Because the gate passed there is no decoder-induced difference to describe for the Pillow decode.

## 4. Input hashes

The sha256 of every input page image is in `R/analysis/ledger_repro/input_sha256.txt` (78 lines, `sha256sum -c` format, absolute paths); sha256 of that list itself: `5db51476587a005bb5b069e0b5143c5af61f1a001027802af10047e9009a7ac2`.

The six pages the earlier session hashed (`prior_session/dresden_page_images_source.txt`):

| pdf | page | sha256 of the file used here | equals the earlier hash |
|---|---|---|---|
| 24 | F24 | `58654a8dc8b8d456ff56c345a63a1a6637e46d96c6290a1a15fe1c260d978528` | yes |
| 49 | F46 | `65c93dd83a46332a4819c105a6e71e4af323dc60b5d492c5221f33fe44d0c5dc` | yes |
| 50 | F47 | `0f842ec4527043cd095e1e98d0bc4b7e6c9422a4ed49667d3ac20c308e094ee1` | yes |
| 51 | F48 | `ac81ea56e2b4ebf8c5f69b8cab32d36a78b8d0c9251f89e192a9e93cad9b7db5` | yes |
| 52 | F49 | `52d0d86e36c96817ddab7b643dce499db3d7e8eca1ca1649b61ffa5ed89536a4` | yes |
| 53 | F50 | `97f93a329c43b2ea6228291d2b9b1941fe1841d45623ae65e58d71755e060ba9` | yes |

Full list (pdf, sha256):

```
 1  3d684c450ec2c8e3d9e5f830af1c4022dd917d7027e009fdbc1c5c71149e15ea
 2  342b199f09546e119bcc408d50e350b1fbd2a617fe480bff17aec83fab63413b
 3  a40f38cba73d33c77f7880b5f46b2450160c6ee60015453c35d935fde52a2bc8
 4  09f558ee6d19a90293aaba2becfc22c13de1cfc131716309f9742d3db5c68ca2
 5  2b5af737813a8ecc6d681d6e45ef1bae194dcc95da75a0c2088ce4117d1cd310
 6  664c33c544f6edc54a5d1645ec6e52bb6b0e6534a4c6fd3150ce806cc3c537d9
 7  909be7373a3e50639ebd8d723baf2be783f7df063be211b8e8c6ab4a159e5bb1
 8  856ec32f98246d8a0b6400733df2ac63bcbed37cb0db569d9c27a28564b35d5f
 9  61306b07c1c53170edf019b882639ac7fc2b3f7e181eeb7c9f42b0d35453e16f
10  0b0c6868d982fad1ab2a3f7decd8a4c77cdcdf12da003ef19ba374c207a2796c
11  472c2b7ce6fca671d8da5bed3b9efaf7778f78cf24476839369c2cbcd919cefd
12  f744459ce110d056eaeb368e7656a90fd5e8cbc0743b973f93c7f227b8e1ef63
13  57d6984dcb11baa747fc6492d694c74e28bf44d66023ae78ca9b5671238fc092
14  1a910b23e216b226fff15f0f061098688c7dc4825c6e5ee42a8539f63ae7c7ee
15  49567a41a1ed5764553a3698a49323551e9bdecb79fa6fe01850d9ccc2b664d1
16  387fa2a2b343e72d52abf97d02739bebe31149fa6eb83767be7134c8a494911e
17  2c805d6e4a8d572daa8449be74d6bcb01f69665d4153af1c4421efb5c860bb6b
18  c005ef60f756008095e8e50f985440db4c5bdb68afefeb9ecf3432bb1c9df757
19  7909ed95298eccaf8db8556eac6c6bdffe4168296c5b0827ebbcb1861dd4cc46
20  0df638f110926df5d42b35b50a5f3232c417465790ae3870a1d12268884ebaed
21  dcb5d8178ad92b25327e963e78b4b4174c7fd3f4a5c96075c83029b761080880
22  b39b49e27d7250762058079e4cb60dfa8f1c9553a0387d99f2e90c4429f4ea95
23  12fcba090a94eefd7f9a532660bfc308b2eb9a84be69c856a8fc4c4972c418bd
24  58654a8dc8b8d456ff56c345a63a1a6637e46d96c6290a1a15fe1c260d978528
25  77d317da4ff9300898a4f722bab61177579d7b2bf6063a8daf5fe9e7c21932b4
26  0dc62ded022091fbfa744122a677968e8612f341193a47fcf7cf3c9af72e8bc8
27  57b96c5ac66b2e0b5079ab63fddb47af1fa4a783b782666d4f0c97d828fcffd3
28  770c048cf65871e4e622e3a403e705e2f04f593943a5641b126563b26f189714
29  d02b434e7d356cba719bb4d6d212b1232ed638cce17fe6f4a1f86ac799eb7310
30  1b8261273231f17b16c47ac45b1470c5f4474e12d6bb0bb40adec36f6b60ac0b
31  b1d23f0592ecb5a0897a587fdd902dc60c544bf569a07b7e0e7e69b198b8b266
32  268a1e0a5c7d075b804bb115083bb89255eba210abecd942aa6a91cd2daaa7f5
33  3d3a62de028b8b8dbf21d826ddec236a3f401c01cbab1f5e76149773f8039f8e
34  5051e83f73a999abf0a5b66ed691703587a290ed0d07007dc06e6dde91916b8b
35  6fe060c1a8f61276ccb887b3f0ea9518ddd7cf7bbb064eaae04293a60a8c2990
36  239c2876481cc18df9fca5231e1ea64b2e145c49b664ec2a43dfd5bf2a003a19
37  8a1a63c76394035ce5947ead4e824a7636ebc38a2f6e2fca54c114107fe000b8
38  7e94df81fa4c764b4b33f70871976dcfc708b958ecf523d97b2ceca485563830
39  6671493827c7afdd8cf95d4de53938dfcb54e7c84c12e1941fda4f115dc55d20
40  e1bda8f6cb95b18d1b68f337152b758d3c3f57da3b9519743f3a6854bfcd8ba7
41  a8a38dc0468c20819a2be269ca2165eef85c95bcbd5bea873539b487f6a7a11a
42  fe6c78bc067c769d6cb85171c2785503e40322f56c17b87304056ab19230c8a8
43  f384c7edfd4b975761825ee2b804aceba8fa7419e85eb87a6445678f0c106544
44  62cb009c0c7eda4f81b32705f4e489ba10ba29f0e4f6f7a90b1376116fcd7fab
45  c32b628dcba38f7333bf8a5bdab3f0da850694df966cd81aebdd734a23fef465
46  908e2ef54fa2f16a31e405b368060c436445465fd9251f1d00b83a4383c441be
47  1bfb85b1738b0f956d0478121e5d5cbd1afbab8eadfdc1a3bb7913b65dcd950f
48  44a5bd991af4bf6d6c936a9f5f944d2fbf485a59a202d9796c081d5219261949
49  65c93dd83a46332a4819c105a6e71e4af323dc60b5d492c5221f33fe44d0c5dc
50  0f842ec4527043cd095e1e98d0bc4b7e6c9422a4ed49667d3ac20c308e094ee1
51  ac81ea56e2b4ebf8c5f69b8cab32d36a78b8d0c9251f89e192a9e93cad9b7db5
52  52d0d86e36c96817ddab7b643dce499db3d7e8eca1ca1649b61ffa5ed89536a4
53  97f93a329c43b2ea6228291d2b9b1941fe1841d45623ae65e58d71755e060ba9
54  a8b0e164fa2ee7c80e44e8150323c3a1d9d37cad3a26a209fc0754501c19029a
55  b9fc568d9b541192230be83a7c0c8192524dc214c984baba9ed9a1aa1807521f
56  b8f569d312b9728c0728ecbd7a4e13c8fada9b2f30413fc60764cd0569e05a53
57  c97471bec12c43c0d7b119dbb14c940b3ea272d6496e9795f8d9234fdad4a906
58  6aca6fcefcdf983a52b0f0819c43993196dbbb9ff66d59fd07dafc103d130138
59  818f7e6ef85a65cb3582e123a022f6530679833c3a5507b55ad6ce8ab1d2e4bc
60  74a9fc53c9f0b4059350dbedf16f394831809881082b4ce572a27fb82e9c9895
61  a3876810048accf40456214f2d2fabb28b53836b294e7473bd649acd7bb39437
62  bac3e767b86eb6081c0f3627515ebcef47bb0e3ffe2799ad77a92d59a0b4956c
63  234261e3cd5febb35272df0580e64fa8c9aaeb5a99f89b42a56821e31c160c4d
64  d30a2bf7ca4493b6c209e28c8da7340b348edd8837bfaa86a8795b9e20bcd40d
65  0fac5a4f53b5ba3d3e30c0d54f0b8db11630b48df846a999ba8a6f1b71d1744b
66  1dc9dacec93d952b97e802bfbaf3b5549cc4e2492df88ac7211d1686d2cdaa63
67  7347f2deda9025a07e82cc4e0d081e15d954912bf7dc733a30f3fc96462e7000
68  a5cf94a1f131084aa516fa994bbac7ac15813349e775a8d09a97c72b3bd92679
69  5430ad5065f98b06d748362e99ea097583051896169750c11a7dbfb358841d8b
70  c3fccffa5dbb42c7cbe12a72b41a422d52a547e922279415e9a8c54d36125585
71  aaae97d30baa2ced7974c3aed683106618a6adc555dd60cef58aecd089f081d2
72  753d00df1eb6bf8e54f31d55f0b359606ed406ebccb95768ed5519af7bd7c12f
73  e2ae77631fcaeba7312d64e1047a1fe93649964cc5a7fb8fa2c94b66d18f7946
74  142081ecd454519a119970cad694b905c25d88a0c7626fa8404afb3ab844fb6a
75  92c1637d5b1fa4ec0ec9fe6260dd81be77e39bb6b305cd52f6a1692cac52ee41
76  0e9dbb63f381e3ba0cd7305a2ab93bdc55d707b193632eccf38a08708da39807
77  8974f93d0dfe6912bbf86d45341129722a94aec5c30bee0c46cbf7290871cd71
78  ef988b82c8db8bc96351bab864d292a233416bbd993b763128658930cc2af59a
```

## 5. Exact printed output (also `ledger_compare.txt`)

Command: `/tmp/claude-0/s/781055622031/scratchpad/venv/bin/python -I /home/user/dccms/research/dresden_cram_visual_decode/analysis/scripts/a_ledger_repro.py`

```
LEDGER COMPARE  (MEASURED; integers; TONE5_v1 copied from white_field.py, diff against the source lines empty)
inputs: 78 WDL page images SPR/shared/wdl_raw/wdl_pdfNN.jpg, sizes found: 684 x 1350 (78 pages)
reference: R/prior_session/white_field_ledger.csv (78 rows, 15 columns)
decoder: Pillow 13.0.0, JPEG library libjpeg-turbo=True (version tag 6.2)

RESULT  rows matching in every column: 78 of 78
        recomputed values matching: 936 of 936  (12 recomputed columns x 78 pages); values differing: 0
        carried columns (order, pdf_page, page) consistent with page_key.json: yes, 78 of 78
GATE A: PASS
file level: ledger_repro.csv sha256 173f6ec5c43a1e79a69063a2af1ae2f13ac7f632f31848efda77a88ac715a2d3 ; prior white_field_ledger.csv sha256 173f6ec5c43a1e79a69063a2af1ae2f13ac7f632f31848efda77a88ac715a2d3 ; byte-identical: yes

per column (pages matching of 78):
  order            carried    78 / 78
  pdf_page         carried    78 / 78
  page             carried    78 / 78
  ink_per_mille    recomputed 78 / 78
  blue_per_mille   recomputed 78 / 78
  red_per_mille    recomputed 78 / 78
  white_per_mille  recomputed 78 / 78
  grey_per_mille   recomputed 78 / 78
  beige_per_mille  recomputed 78 / 78
  white_cx         recomputed 78 / 78
  white_cy         recomputed 78 / 78
  row_profile      recomputed 78 / 78
  col_profile      recomputed 78 / 78
  warmth_left      recomputed 78 / 78
  warmth_right     recomputed 78 / 78

mismatches: none (no page, no column).

definitions that white_field.py does not contain (inferred, see ledger_repro.md section 2):
  row_profile[r]  = min(9, sum of the 12 cell shares of row r // 1200)
  col_profile[c]  = min(9, sum of the 24 cell shares of column c // 2400)
  warmth_left/right = truncation toward zero of (sum of the per-cell warmth over the 24 x 6 cells of that half) / 144
  the float form int(numpy.mean(...)) gives the same warmth values on all 78 pages (asserted)

six pages hashed by the earlier session (dresden_page_images_source.txt): sha256 of my input files
  pdf 24 F24 : identical
  pdf 49 F46 : identical
  pdf 50 F47 : identical
  pdf 51 F48 : identical
  pdf 52 F49 : identical
  pdf 53 F50 : identical

decoder cross-check (not part of the gate): OpenCV 5.1.0 decode vs Pillow decode of the same 78 files
  pages whose decoded pixel arrays are identical: 78 of 78; largest pixel difference on any page: 0; pages with any differing pixel: none
  ledger rows matching in all 12 recomputed columns with the OpenCV decode: 78 of 78

per-page status (pdf, label, recomputed columns matching of 12):
  pdf  1 F1                       12 / 12 MATCH
  pdf  2 F2                       12 / 12 MATCH
  pdf  3 F3                       12 / 12 MATCH
  pdf  4 F4                       12 / 12 MATCH
  pdf  5 F5                       12 / 12 MATCH
  pdf  6 F6                       12 / 12 MATCH
  pdf  7 F7                       12 / 12 MATCH
  pdf  8 F8                       12 / 12 MATCH
  pdf  9 F9                       12 / 12 MATCH
  pdf 10 F10                      12 / 12 MATCH
  pdf 11 F11                      12 / 12 MATCH
  pdf 12 F12                      12 / 12 MATCH
  pdf 13 F13                      12 / 12 MATCH
  pdf 14 F14                      12 / 12 MATCH
  pdf 15 F15                      12 / 12 MATCH
  pdf 16 F16                      12 / 12 MATCH
  pdf 17 F17                      12 / 12 MATCH
  pdf 18 F18                      12 / 12 MATCH
  pdf 19 F19                      12 / 12 MATCH
  pdf 20 F20                      12 / 12 MATCH
  pdf 21 F21                      12 / 12 MATCH
  pdf 22 F22                      12 / 12 MATCH
  pdf 23 F23                      12 / 12 MATCH
  pdf 24 F24                      12 / 12 MATCH
  pdf 49 F46                      12 / 12 MATCH
  pdf 50 F47                      12 / 12 MATCH
  pdf 51 F48                      12 / 12 MATCH
  pdf 52 F49                      12 / 12 MATCH
  pdf 53 F50                      12 / 12 MATCH
  pdf 54 F51                      12 / 12 MATCH
  pdf 55 F52                      12 / 12 MATCH
  pdf 56 F53                      12 / 12 MATCH
  pdf 57 F54                      12 / 12 MATCH
  pdf 58 F55                      12 / 12 MATCH
  pdf 59 F56                      12 / 12 MATCH
  pdf 60 F57                      12 / 12 MATCH
  pdf 61 F58                      12 / 12 MATCH
  pdf 62 F59                      12 / 12 MATCH
  pdf 63 F60                      12 / 12 MATCH
  pdf 64 no F number (pale leaf)  12 / 12 MATCH
  pdf 65 F61                      12 / 12 MATCH
  pdf 66 F62                      12 / 12 MATCH
  pdf 67 F63                      12 / 12 MATCH
  pdf 68 F64                      12 / 12 MATCH
  pdf 69 F65                      12 / 12 MATCH
  pdf 70 F66                      12 / 12 MATCH
  pdf 71 F67                      12 / 12 MATCH
  pdf 72 F68                      12 / 12 MATCH
  pdf 73 F69                      12 / 12 MATCH
  pdf 74 F70                      12 / 12 MATCH
  pdf 75 F71                      12 / 12 MATCH
  pdf 76 F72                      12 / 12 MATCH
  pdf 77 F73                      12 / 12 MATCH
  pdf 78 F74                      12 / 12 MATCH
  pdf 25 F25                      12 / 12 MATCH
  pdf 26 F26                      12 / 12 MATCH
  pdf 27 F27                      12 / 12 MATCH
  pdf 28 F28                      12 / 12 MATCH
  pdf 29 no F number (pale leaf)  12 / 12 MATCH
  pdf 30 no F number (pale leaf)  12 / 12 MATCH
  pdf 31 no F number (pale leaf)  12 / 12 MATCH
  pdf 32 F29                      12 / 12 MATCH
  pdf 33 F30                      12 / 12 MATCH
  pdf 34 F31                      12 / 12 MATCH
  pdf 35 F32                      12 / 12 MATCH
  pdf 36 F33                      12 / 12 MATCH
  pdf 37 F34                      12 / 12 MATCH
  pdf 38 F35                      12 / 12 MATCH
  pdf 39 F36                      12 / 12 MATCH
  pdf 40 F37                      12 / 12 MATCH
  pdf 41 F38                      12 / 12 MATCH
  pdf 42 F39                      12 / 12 MATCH
  pdf 43 F40                      12 / 12 MATCH
  pdf 44 F41                      12 / 12 MATCH
  pdf 45 F42                      12 / 12 MATCH
  pdf 46 F43                      12 / 12 MATCH
  pdf 47 F44                      12 / 12 MATCH
  pdf 48 F45                      12 / 12 MATCH
```

