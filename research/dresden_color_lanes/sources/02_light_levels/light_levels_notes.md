# Light levels: notes and extra quotes (all fetched)

Columns of light_levels.csv: value_as_published is copied verbatim (number strings unchanged).

## Danjon scale (verbatim, https://en.wikipedia.org/wiki/Lunar_eclipse)
L = 0: "Very dark eclipse. Moon almost invisible, especially at mid-totality."
L = 1: "Dark eclipse, gray or brownish in coloration. Details distinguishable only with difficulty."
L = 2: "Deep red or rust-coloured eclipse. Very dark central shadow, while the outer edge of umbra is relatively bright."
L = 3: "Brick-red eclipse. Umbral shadow usually has a bright or yellow rim."
L = 4: "Very bright copper-red or orange eclipse. Umbral shadow is bluish and has a very bright rim."
The Wikipedia page gives no magnitude or factor for the dimming. Not found on a fetched page: a published table mapping Danjon L to magnitude.

## Lunar eclipse colour (abstracts, verbatim)
Gedzelman & Vollmer 2008, Appl. Opt. 47(34) H149-H156, doi:10.1364/AO.47.00H149, https://pubmed.ncbi.nlm.nih.gov/19037336/ :
 "Central portions of the umbra appear deep red for almost all eclipses due to preferential removal of short wavelengths in the spectrum of sunlight by scattering in the lower troposphere. The fringe of the umbra appears turquoise or blue due to selective removal of wavelengths around 600 nm by the Chappuis absorption bands of ozone in the stratosphere."
Vollmer & Gedzelman 2008, Appl. Opt. 47(34) H52-H61, doi:10.1364/AO.47.000H52, https://pubmed.ncbi.nlm.nih.gov/19037351/ :
 "On a spherical, sea-level Earth, and a cloudless, molecular atmosphere with no ozone, the eclipsed Moon appears red and calculated irradiance at the center of the umbra is reduced by a factor of about 2400 from direct moonlight. Selective absorption mainly of light around 600 nm by stratospheric ozone turns the periphery of the umbra pale blue. Typical distributions of aerosol particles, ozone, mountains, and clouds around the terminator reduce irradiance by an additional factor of the order of 100."

## Mesopic / scotopic vision anchors
CIE 191:2010 MES2 mesopic range: L_s > 0.005 cd m^-2 and L_p < 5.0 cd m^-2 (see ../01_cie/CIE191_2010_mesopic_MES2.md).
Wikipedia Mesopic vision: "Mesopic levels range approximately from 0.01 to 3.0" cd/m^2 (https://en.wikipedia.org/wiki/Mesopic_vision).

## Visual acuity at low luminance (easy find only)
Heinrich, S.P., Blechenberg, T., Reichel, C., Bach, M. (2020). The "speed" of acuity in scotopic vs. photopic vision. Graefe's Arch. Clin. Exp. Ophthalmol. 258, 2791-2798. doi:10.1007/s00417-020-04867-6.
Fetched: https://link.springer.com/article/10.1007/s00417-020-04867-6 and https://www.ncbi.nlm.nih.gov/pmc/articles/PMC7677280/
 Conditions: "photopic (90 cd/m2), mesopic (0.7 cd/m2), and scotopic (0.009 cd/m2)".
 "The logMAR difference between photopic and scotopic performance was about 1.0, i.e., a factor of 10 in terms of decimal acuity."
 Absolute logMAR values per condition are only in figures (not tabulated). No contrast-threshold numbers in this paper.
Not found: a tabulated contrast-threshold-vs-luminance dataset on a fetchable page (not pursued further, item marked "if easy").

## Caveat on the AAS page values
Fienberg's figures (100,000 lux day; 1,000 lux at 99%; ~5 lux totality; <0.5 lux full-Moon night) are rounded expository values, published 29 March 2026 on eclipse.aas.org.
