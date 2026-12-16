# SOURCES index: dresden_color_lanes/sources

Gathered 2026-12-16. Every number in these files was copied from a page or file fetched in this session; the URL is given beside it.
Decimal strings are kept as published. Where a value comes from a figure read by a PDF parser (not a printed table) the file says so.

## 01_cie/  (item 1)
| file | what it gives | source |
|---|---|---|
| CIE_sle_photopic.csv (+ .source.txt) | photopic V(lambda), 360-830 nm, 1 nm (CIE 1924 function as tabulated in CIE 018:2019 Table 1) | CIE dataset doi:10.25039/CIE.DS.dktna2s3, https://files.cie.co.at/Publications-datasets/CIE_sle_photopic.csv ; bytes from a GitHub mirror, sha256 identical to the official CIE metadata checksum |
| CIE_sle_scotopic.csv (+ .source.txt) | scotopic V'(lambda), 380-780 nm, 1 nm (CIE 018:2019 Table 2) | doi:10.25039/CIE.DS.gr6w4b5g ; sha256-verified mirror |
| CIE_xyz_1931_2deg.csv (+ .source.txt) | CIE 1931 2 deg x_bar, y_bar, z_bar, 360-830 nm, 1 nm (CIE 018:2019 Table 6) | doi:10.25039/CIE.DS.xvudnb9b ; sha256-verified mirror |
| CIE_std_illum_D65.csv (+ .source.txt) | D65 relative SPD, 300-830 nm, 1 nm, 100 at 560 nm (ISO/CIE 11664-2:2022 Table B.1) | doi:10.25039/CIE.DS.hjfjmt59 ; sha256-verified mirror (metadata_v2) |
| CIE191_2010_mesopic_MES2.md | MES2: M(m)V_mes = mV + (1-m)V'; L_mes integral; m = a + b log10(L_mes), a = 0.7670, b = 0.3334; m = 0 if L_s <= 0.005 cd/m2, m = 1 if L_p >= 5.0 cd/m2; iteration from m0 = 0.5; revised a = 1 - log10(5)/3, b = 1/3 | Gao et al. 2017, Opt. Express 25(15):18365-18377, doi:10.1364/OE.25.018365, https://eprints.whiterose.ac.uk/119719/10/oe-25-15-18365.pdf (CIE 191:2010 itself not fetched) |
CSV format: the four CIE files are the official bytes (no header row, CRLF). Sidecars hold URL, title, author (CIE), year, table, checksum.

## 02_light_levels/  (item 2)
| file | what it gives | sources |
|---|---|---|
| light_levels.csv | daylight, overcast, twilight, full moon (0.05-0.3 lux), deep partial (99%: 1,000 lux), totality (~5 lux; 3.56 lux smartphone), sky radiance ratios at totality (1/4000; 10^4; 10,000), eclipsed Moon -10.75 mag, model umbra factor 2400 (x ~100) | https://en.wikipedia.org/wiki/Lux ; https://eclipse.aas.org/eclipse-basics/totality-darkness (Fienberg 2026) ; Vernier 2017 Phys. Teach. 55 https://www.vernier.com/files/misc/the_physics_teacher_article_by_david_vernier.pdf ; Krukar https://astro-geo-gis.com/light-level-measurements-during-total-solar-eclipse/ ; PubMed abstracts 20134896, 19037334, 29877366, 20068664, 20048949, 19037351 ; Strassmeier et al. arXiv:2002.08690 ; Emde & Mayer 2007 |
| light_levels_notes.md | Danjon scale L0-L4 text; lunar-eclipse colour mechanisms; MES2 range; acuity: photopic 90 / mesopic 0.7 / scotopic 0.009 cd/m2, photopic-scotopic logMAR difference about 1.0 | https://en.wikipedia.org/wiki/Lunar_eclipse ; Heinrich et al. 2020 doi:10.1007/s00417-020-04867-6 |

## 03_eclipse_spectra/  (item 3)
| file | what it gives | source |
|---|---|---|
| limb_darkening_NeckelLabs1994_TableI.csv (+ .source.txt) | 5th-order limb-darkening polynomial A0..A5 and F/I at 30 wavelengths 303.327-1098.950 nm (I(mu)/I_centre = sum A_n mu^n) | Neckel & Labs 1994, Sol. Phys. 153, 91-114, doi:10.1007/BF00712494, https://articles.adsabs.harvard.edu/pdf/1994SoPh..153...91N (scan parsed). FLAG: row 365.875 nm fails the paper's own checks; A2 likely 0.17682 not 0.17482 |
| limb_darkening_HestrofferMagnan1998_Table2_alpha.csv (+ .source.txt) | single-parameter law I(mu) = mu^alpha, alpha vs wavelength (PS 303-730 nm, PSW 740-1099 nm, NL 303-1099 nm); Bernhard & Petkov 2019 quotes (306 nm to ~22%, 1020 nm to ~67% of geometric expectation near totality) | Hestroffer & Magnan 1998, A&A 333, 338-342, https://adsabs.harvard.edu/pdf/1998A%26A...333..338H ; Bernhard & Petkov 2019 ACP 19, 4703-4719, doi:10.5194/acp-19-4703-2019 |
| totality_sky_published_values.md | verbatim abstract results for totality sky: zenith 10^4 dimmer and bluer, horizon reddened (lowest 8 deg), effective temperature 9100 K -> 11,100 K, 8.4 kR/A at 560 nm, 19.5 kR/A at 520 nm, a contrary reddening report (Carman 1981) | Shaw 1975, Shaw 1978, Gedzelman 1975, Dandekar 1968, Sharp et al. 1966, Carman et al. 1981, Hall 1971, Bruns & Bruns 2018, Shaw et al. 2026, Konnen & Hinz 2008 (PubMed abstracts); Emde & Mayer 2007 |
| totality_sky_EmdeMayer2007_Fig10_11_digitised.csv | 300-500 nm umbra irradiance and zenith radiance (mW m-2 nm-1 [sr-1]) and non-eclipse/eclipse ratios; PLOT-DIGITISED by the PDF parser, approximate | Emde & Mayer 2007, ACP 7, 2259, https://acp.copernicus.org/articles/7/2259/2007/acp-7-2259-2007.pdf |
| eclipsed_moon_published_values.md | eclipsed-Moon light: Chappuis band 0.375-0.650 um, Pallé 2009 Table 1 equivalent widths, umbra blue deficit; diffuse light dominates below 600 nm (Garcia Munoz 2011); -10.75 mag | Pallé et al. 2009 Nature doi:10.1038/nature08050 / arXiv:0906.2958 ; Garcia Munoz et al. arXiv:1106.3050 ; Strassmeier et al. arXiv:2002.08690 |

## 04_maya_pigments/  (item 4)
| file | what it gives | source |
|---|---|---|
| dresden_codex_material_and_size.md | (a) no instrumental pigment study of the Dresden Codex found; Buti 2014: only Grolier analysed non-invasively; Dresden ground = calcium carbonate; Schwede 1912 bark paper; CSMC: black = soot (Ruß), red = hematite. (e) leaves ~91 mm x 205 mm; total 356 cm (9 x 182.5 cm + 9 x 174.3 cm); 39 leaves / 78 pages; Wikipedia gives 3.7 m and 20 cm | https://www.csmc.uni-hamburg.de/publications/aom/023-dt.html ; https://en.wikipedia.org/wiki/Dresden_Codex ; https://en.wikipedia.org/wiki/Maya_codices ; Buti et al. 2014 |
| maya_blue_optical_properties.csv | Maya blue reflectance max 430 nm (460->420 with concentration), absorption 500-730 nm, peak 656-657 nm dilute / ~635 nm concentrated, codices 664(4) nm and 294(2) nm, greenish shade max ~540 nm; Madrid Codex bands 290, 365-370, 655-665 nm; Leona 2004 540-730 nm band; Rondao 2010 680 nm and ~528 nm | Grazia et al. 2020 Heritage Science 8:1 doi:10.1186/s40494-019-0345-z (https://www.nature.com/articles/s40494-019-0345-z) ; Buti et al. 2014 ; Leona et al. 2004 JAIC 43(1):39-54 ; Rondao et al. 2010 doi:10.1021/jp907718k |
| maya_blue_photoluminescence.md | Madrid Codex Maya blue PL: exc. 532 nm, weak broad shoulder 720-740 nm, "very low emission quantum yield"; indigo in DMF: emission max 653 nm, phi_F 0.0023, tau_F 0.14 ns; indigo in toluene emission max 640 nm; Maya Blue fluorescence excitation bands 650 and 550 nm | Buti et al. 2014 ; Seixas de Melo et al. 2004 J. Phys. Chem. A 108(34):6975-6981 doi:10.1021/jp049076y ; Rondao et al. 2010 ; Budzak et al. 2022 (PMC9311193) ; IAEA/INIS abstract |
| red_black_pigments.md | hematite red edge: inflection 570 nm, slope 650 nm, broad minimum 860 nm (Madrid Codex in situ); pure hematite inflection >= 580 nm, heated ochres 580-615 nm, %R at 740 nm ~35-60%; blacks = vegetal carbon (no 2013 cm-1 bone-black band) | Buti et al. 2014 ; Buff et al., Colorants 5(3):24 doi:10.3390/colorants5030024 ; CSMC page |

## Not found after a real search (and where I looked)
- Item 1, CIE 191:2010 text itself: CIE webshop publication not fetched; equations taken from Gao et al. 2017 (which quotes CIE 191:2010). Wikipedia Mesopic vision page lost the equation in extraction.
- Item 2, Danjon L to magnitude conversion table: Wikipedia Lunar eclipse page gives none; not pursued further.
- Item 2, contrast-threshold vs luminance table: only an acuity paper fetched (marked "if easy").
- Item 3a, a TABLE of visible-range (380-780 nm) totality sky spectral radiance (zenith or horizon): searched Firecrawl research index, WebSearch (several wordings), PubMed; the measurement papers (Shaw 1975, Hall 1971, Dandekar 1968, Sharp 1966, Lloyd & Silverman 1971, Bruns 2018, Shaw et al. 2026) are paywalled Applied Optics; only abstracts fetched. Emde & Mayer 2007 covers 300-500 nm only, as plots.
- Item 3b: Neckel 2005 (Sol. Phys. 229, 13-33) coefficients and Pierce & Slaughter 1977 Table IV not fetched; Neckel & Labs 1994 Table I and Hestroffer & Magnan 1998 Table 2 cover the need.
- Item 3c, a TABLE of eclipsed-Moon relative spectral irradiance 380-780 nm: Pallé 2009 and Garcia Munoz papers give it as figures only; Vollmer & Gedzelman 2008 abstracts only.
- Item 4a, any instrumental pigment analysis of the Dresden Codex: none found (English and German searches, research index, SLUB pages, archaeometry abstracts). digital.slub-dresden.de not tried (blocked by instruction).
- Item 4b: Miliani et al. 2012 (Codex Cospi) full text and Miliani, Romani & Favaro 1998 not reachable; IAEA abstract has no numbers; no Maya-blue (indigo-palygorskite) PL quantum yield found.
- Item 4c: no Maya blue reflectance in per cent tabulated in Grazia 2020, Leona 2004 or Buti 2014. CHSOS Pigments Checker FORS data (zip) blocked at the proxy; IFAC-CNR FORS database does not allow data download.
- Item 4d: no numeric carbon-black reflectance table fetched (statements only).

## Network notes (this session)
curl to files.cie.co.at, cvrl.org, eprints.whiterose.ac.uk, acp.copernicus.org, chsopensource.org returned proxy 403; those pages were read through Firecrawl instead, and CIE CSV bytes came from GitHub mirrors verified by sha256 against CIE's own metadata.
