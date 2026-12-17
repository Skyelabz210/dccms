"""Carved number blocks on Maya monuments, and the codex long numbers they are compared with.

Every value below is copied from the source named in its `src` key (SOURCES maps key -> URL and citation).
Nothing is written from memory. Digits are high place first, exactly as the source prints them; a source's
parenthesised higher places are kept and flagged in `status`. Calendar Rounds are as the source prints them.
`scholarly` is the source's reading of the record, kept as context only: no test reads it.

Frames (how the digit string becomes n, the day count from the creation date 13.0.0.0.0 4 Ajaw 8 Kumk'u):
  era    n = value                                  (current-era Long Count, k'in place last)
  prior  n = value - 1,872,000                      (prior-era Long Count written with bak'tun 12 or 13)
  T      n = value - 1,900,800,000                  (Thompson 1950 App. IV frame: creation = 1.13.0.0.0.0.0.0)
  Thab   n = value - 460,800,000,000 - 1,900,800,000 (same frame after a borrow from the place above the alautun)
  dn     a distance number (value only)
  priorneg n = -value                          (a count the source states as days before the creation date)
  int    an integer the source gives in days
Place values: k'in 1, winal 20, then 360 * 20^(k-2) for place k >= 2 (tun, k'atun, bak'tun, piktun, ...),
as tabulated in the Wikipedia Long Count article (units table) and Thompson 1950 App. IV.
"""

SOURCES = {
    'WLC':  ('https://en.wikipedia.org/wiki/Mesoamerican_Long_Count_calendar', 'Wikipedia, Mesoamerican Long Count calendar (read 2026-12-16)'),
    'WMC':  ('https://en.wikipedia.org/wiki/Maya_calendar', 'Wikipedia, Maya calendar (read 2026-12-16)'),
    'WMA':  ('https://en.wikipedia.org/wiki/Maya_astronomy', 'Wikipedia, Maya astronomy (read 2026-12-16)'),
    'WQ':   ('https://en.wikipedia.org/wiki/Quirigu%C3%A1', 'Wikipedia, Quirigua (read 2026-12-16)'),
    'WLN':  ('https://en.wikipedia.org/wiki/Lords_of_the_Night', 'Wikipedia, Lords of the Night (read 2026-12-16)'),
    'WLD':  ('https://en.wikipedia.org/wiki/Lords_of_the_Day', 'Wikipedia, Lords of the Day (read 2026-12-16)'),
    'THO':  ('https://sacred-texts.com/nam/maya/mhw/mhwap4.htm', 'Thompson 1950, Maya Hieroglyphic Writing, Appendix IV, pp. 314-316'),
    'GRO':  ('https://www.cambridge.org/core/services/aop-cambridge-core/content/view/2A2A805F0E1F81ED42EFCEE75139094F/S1743921311012646a.pdf/measuring-deep-time-the-sidereal-year-and-the-tropical-year-in-maya-inscriptions.pdf', 'Grofe 2011, Measuring deep time, Proc. IAU 7(S278)'),
    'FUL':  ('https://www.cambridge.org/core/journals/ancient-mesoamerica/article/calculation-of-the-lunar-series-on-classic-maya-monuments/E34DF56C86A1FA3D7A55C36521BC65C5/share/ef747395422fca168045396315cf87bd8fb29a30', 'Fuls 2007, The Calculation of the Lunar Series on Classic Maya Monuments, Ancient Mesoamerica 18(2)'),
    'GML':  ('https://www.wayeb.org/notes/wayeb_notes0034.pdf', 'Gronemeyer and MacLeod 2010, Wayeb Notes 34 (Tortuguero Monument 6)'),
    'MKX':  ('https://mayadecipherment.com/2012/06/11/xultun-number-a-and-the-819-day-count/', 'MacLeod and Kinsman 2012, Xultun Number A and the 819-Day Count, Maya Decipherment'),
    'STU':  ('https://www.mesoweb.com/stuart/notes/Coba.pdf', 'Stuart, notes on Coba Stela 1 (Mesoweb)'),
    'MOR':  ('https://en.wikisource.org/wiki/An_Introduction_to_the_Study_of_the_Maya_Hieroglyphs/Chapter_5', 'Morley 1915, An Introduction to the Study of the Maya Hieroglyphs, ch. 5 (Wikisource)'),
    'LB23': ('https://doi.org/10.1017/S0956536122000323', 'Linden and Bricker 2023, The Maya 819-Day Count and Planetary Astronomy, Ancient Mesoamerica (abstract)'),
    'FVT':  ('https://user.tu-berlin.de/fuls/Homepage/mayaeng/venus.htm', 'Fuls, Venus Table page (TU Berlin)'),
    'BAB':  ('https://pmc.ncbi.nlm.nih.gov/articles/PMC29390', 'Bricker, Aveni and Bricker 2001, Ancient Maya documents concerning the movements of Mars, PNAS 98, Table 1'),
}

# (id, site, monument, block, digits, frame, CR (coef, day, haab_day, month) or None, extra, status, src, scholarly)
MONUMENTS = [
    # --- creation-date records
    ('QRG_C_era', 'Quirigua', 'Stela C (east)', 'A1-A6', '13.0.0.0.0', 'prior', (4, 'Ajaw', 8, 'Kumku'), {}, 'as carved', 'WLC', 'mythical creation date of the present era'),
    ('COB_1_era', 'Coba', 'Stela 1', 'A1-B17 (Fuls) / M1-M13 (Gronemeyer)', '13.0.0.0.0', 'prior', (4, 'Ajaw', 8, 'Kumku'), {'G': 9, 'MA': 23, 'C': 1, 'A': 30}, 'as carved; 19 places of 13 above the bak\'tun not included here (see COB_1_13s)', 'FUL', 'creation date with Lunar Series, backward-calculated'),
    ('COB_1_13s', 'Coba', 'Stela 1', 'M1-M13', '13.13.13.13.13.13.13.13.13.13.13.13.13.13.13.13.13.13.13.13.0.0.0.0', 'prior', (4, 'Ajaw', 8, 'Kumku'), {}, 'as carved (string of twenty 13s, then 0.0.0.0); read here as a number', 'GML', 'expanded creation date; 13s read by scholars as symbolic of completion'),
    ('COB_1_front', 'Coba', 'Stela 1', 'front Initial Series', '9.11.0.5.9', 'era', (4, 'Muluk', 17, 'Kayab'), {}, 'as read by Stuart', 'STU', 'Initial Series of the stela front'),
    ('COB_1_d2', 'Coba', 'Stela 1', 'date 2 (Fuls Table 3)', '9.12.0.0.0', 'era', (10, 'Ajaw', 8, 'Yaxkin'), {'MA': 25, 'C': 1}, 'as read (Mickler 1982 via Fuls)', 'FUL', 'K\'atun ending, possible dedication'),
    ('TRT_6_PE13', 'Tortuguero', 'Monument 6', 'N1-O3 (right panel)', '13.0.0.0.0', 'era', (4, 'Ajaw', 3, 'Kankin'), {}, 'reached by carved DN 3.8.3.9.2; CR carved', 'GML', 'future completion of the 13th bak\'tun (21 Dec 2012), event of Bolon Yokte\' K\'uh'),
    ('TRT_6_ded', 'Tortuguero', 'Monument 6', 'I7-I8', '9.11.16.8.18', 'era', (9, 'Etznab', 6, 'Kayab'), {'G': 7}, 'as carved; G7 written', 'GML', 'house dedication, contemporary date'),
    ('TRT_6_bir', 'Tortuguero', 'Monument 6 (missing left flange)', 'source computation', '9.8.19.9.16', 'era', None, {'G': 7}, 'date and G7 given by the source', 'GML', 'birth of Bahlam Ajaw'),
    ('TRT_6_PE', 'Tortuguero', 'Monument 6', 'J8-J10', '9.11.15.0.0', 'era', (4, 'Ajaw', 13, 'Mol'), {}, 'as read', 'GML', 'period ending'),
    ('TRT_6_cache', 'Tortuguero', 'Monument 6', 'N1-N3', '9.3.16.1.11', 'era', (8, 'Chuwen', 9, 'Mak'), {}, 'as read', 'GML', 'cache placing for Ahkal K\'uk\''),
    ('TRT_1_PE', 'Tortuguero', 'Monument 1', 'A1-B1', '9.10.13.0.0', 'era', (1, 'Ajaw', 3, 'Kankin'), {}, 'as read', 'GML', '13-tun ending, "first in order"'),
    ('TRT_1_K', 'Tortuguero', 'Monument 1', 'B4', '9.11.0.0.0', 'era', (12, 'Ajaw', 8, 'Keh'), {}, 'as read', 'GML', 'future k\'atun ending'),
    ('TRT_Bx1_a', 'Tortuguero', 'Box 1', 'A1-B1', '9.12.6.17.18', 'era', (6, 'Etznab', 11, 'Sek'), {}, 'as read', 'GML', 'death of Bahlam Ajaw'),
    ('TRT_Bx1_b', 'Tortuguero', 'Box 1', 'C1-D1', '9.12.7.0.0', 'era', (8, 'Ajaw', 13, 'Sek'), {}, 'as read', 'GML', '7-tun ending'),
    ('NAR_Alt1', 'Naranjo', 'Altar 1', 'K10-J11', '9.8.0.0.0', 'era', (5, 'Ajaw', 3, 'Chen'), {}, 'as read', 'GML', 'k\'atun ending'),
    ('LCR_P2_a', 'La Corona', 'Panel 2', 'V6-U7', '9.13.0.0.0', 'era', (8, 'Ajaw', 8, 'Wo'), {}, 'as read', 'GML', '13th k\'atun ending'),
    ('LCR_P2_b', 'La Corona', 'Panel 2', 'J8-K8', '9.12.5.7.4', 'era', (4, 'Kan', 7, 'Mak'), {}, 'as read', 'GML', 'base of forward count'),
    ('YAX_HS2', 'Yaxchilan', 'Hieroglyphic Stairway 2, Step VII', 'I1-P2', '9.15.13.6.9', 'era', (3, 'Muluk', 17, 'Mak'), {}, 'as carved, with eight 13s above (see YAX_HS2_13s)', 'GML', 'historical date in expanded notation'),
    ('YAX_HS2_13s', 'Yaxchilan', 'Hieroglyphic Stairway 2, Step VII', 'I1-P2', '13.13.13.13.13.13.13.13.9.15.13.6.9', 'era', (3, 'Muluk', 17, 'Mak'), {}, 'as carved; 13s read here as numbers', 'GML', 'expanded notation; 13s read by scholars as symbolic'),
    ('PAL_TXIX_a', 'Palenque', 'Temple XIX, south panel', 'G2-H6', '12.10.1.13.2', 'prior', (9, 'Ik', 5, 'Mol'), {}, 'as read (Stuart 2005)', 'WLC', 'seating of GI in the prior era'),
    ('PAL_TXIX_b', 'Palenque', 'Temple XIX, south panel', 'G6-H6', '1.18.5.3.2', 'era', (9, 'Ik', 15, 'Keh'), {}, 'reached by DN 2.8.3.8.0', 'WLC', 'rebirth of GI'),
    ('PAL_TC_a', 'Palenque', 'Temple of the Cross tablet', 'Initial Series', '12.19.13.4.0', 'prior', (8, 'Ajaw', 18, 'Sek'), {}, 'as read (Schele 1987)', 'WLC', 'prior-era date'),
    ('PAL_TFC', 'Palenque', 'Temple of the Foliated Cross tablet', 'A1-B7', '1.18.5.4.0', 'era', (1, 'Ajaw', 13, 'Mak'), {}, 'as carved', 'MOR', 'mythological date'),
    ('PAL_TS', 'Palenque', 'Temple of the Sun tablet', 'A1-B7', '1.18.5.3.6', 'era', (13, 'Kimi', 19, 'Keh'), {}, 'as carved', 'MOR', 'mythological date'),
    ('PAL_TS_ecl', 'Palenque', 'Temple of the Sun (lunar record)', 'per source', '9.16.4.10.8', 'era', None, {'MA': 26, 'A': 30}, 'as stated by the source; the same Long Count is the codex eclipse-table entry', 'WLC', 'lunar record: 26 days completed in a 30-day lunation'),
    ('PAL_HC', 'Palenque', 'Palace, House C stairway', 'fig. 69 A', '9.8.9.13.0', 'era', (8, 'Ajaw', 13, 'Pop'), {}, 'as carved', 'MOR', 'birth of K\'inich Janaab Pakal'),
    ('PAL_TI_acc', 'Palenque', 'Temple of the Inscriptions, west panel', 'E6-F6', '9.9.2.4.8', 'era', (5, 'Lamat', 1, 'Mol'), {}, 'as read', 'GML', 'accession of K\'inich Janaab Pakal'),
    ('PAL_TI_deep', 'Palenque', 'Temple of the Inscriptions', 'Long 1923 via Thompson', '1.5.2.6.19.19.10.7', 'T', (1, 'Manik', 10, 'Sek'), {}, 'reached by DN with the tun read 2 for 1 (Long 1923); higher places supplied by Thompson', 'THO', 'deep-past date tied to Pakal\'s accession'),
    ('PAL_TI_fut', 'Palenque', 'Temple of the Inscriptions', 'H6-G7', '1.0.0.0.0.8', 'era', (5, 'Lamat', 1, 'Mol'), {}, 'reached by DN 10.11.10.5.8 from 9.8.9.13.0', 'WLC', '80th Calendar Round anniversary of Pakal\'s accession, 4772 CE'),
    ('PAL_TI_pik', 'Palenque', 'Temple of the Inscriptions', 'per Thompson', '1.0.0.0.0.0', 'era', (10, 'Ajaw', 13, 'Yaxkin'), {}, 'piktun ending, 8 days before 1.0.0.0.0.8 (Thompson)', 'THO', 'completion of the first piktun'),
    ('PAL_TXIX_819', 'Palenque', 'Temple XIX bench', 'per source', '12.9.19.14.5', 'prior', (1, 'Chikchan', 18, 'Chen'), {}, 'as read', 'MKX', 'earliest known 819-day station'),
    ('ERA_819', 'Era base', '819-day count station', 'per source', '12.19.19.17.17', 'prior', (1, 'Kaban', 5, 'Kumku'), {}, 'station before the era base (Callaway and MacLeod via source)', 'MKX', '819-day station in the east quadrant'),
    ('QRG_F_ded', 'Quirigua', 'Stela F (east)', 'A3-B8', '9.16.10.0.0', 'era', (1, 'Ajaw', 3, 'Sip'), {}, 'as carved', 'MOR', 'dedication'),
    ('QRG_F_IS', 'Quirigua', 'Stela F (west)', 'A3-A6', '9.14.13.4.17', 'era', (12, 'Kaban', 5, 'Kayab'), {}, 'as carved', 'MOR', 'Initial Series'),
    ('QRG_F_deep', 'Quirigua', 'Stela F', 'C16b-C17a', '18.13.0.0.0.0.0.0.0', 'Thab', (1, 'Ajaw', 13, 'Yaxkin'), {}, '13 kinchiltuns at 1 Ahau 13 Yaxkin (Thompson\'s reading); higher place 18 is Thompson\'s', 'THO', 'deep-past period ending, about 90 million years'),
    ('QRG_D_ded', 'Quirigua', 'Stela D', 'dedication', '9.16.15.0.0', 'era', (7, 'Ajaw', 18, 'Pop'), {}, 'as given by Thompson', 'THO', 'dedication'),
    ('QRG_D_IS', 'Quirigua', 'Stela D (west)', 'Initial Series', '9.16.13.4.17', 'era', (8, 'Kaban', 5, 'Yaxkin'), {}, 'as carved', 'MOR', 'Initial Series, 2 k\'atun anniversary'),
    ('QRG_D_deep', 'Quirigua', 'Stela D', 'C20', '13.13.0.0.0.0.0.0.0', 'Thab', (7, 'Ajaw', 3, 'Pop'), {}, '13 kinchiltuns at 7 Ahau 3 Pop (Thompson\'s reading)', 'THO', 'deep-past period ending, about 400 million years'),
    ('QRG_E_IS', 'Quirigua', 'Stela E (west)', 'Initial Series', '9.14.13.4.17', 'era', (12, 'Kaban', 5, 'Kayab'), {}, 'as carved', 'MOR', 'Initial Series'),
    ('QRG_C_west', 'Quirigua', 'Stela C (west)', 'A1-B?', '9.1.0.0.0', 'era', (6, 'Ajaw', 13, 'Yaxkin'), {}, 'as carved', 'MOR', 'period ending'),
    ('QRG_A_IS', 'Quirigua', 'Stela A (east)', 'Initial Series', '9.17.5.0.0', 'era', (6, 'Ajaw', 13, 'Kayab'), {}, 'as carved', 'MOR', 'period ending'),
    ('QRG_ZP', 'Quirigua', 'Zoomorph P', 'Initial Series', '9.18.5.0.0', 'era', (4, 'Ajaw', 13, 'Keh'), {}, 'as carved', 'MOR', 'hotun ending'),
    ('QRG_ZG', 'Quirigua', 'Zoomorph G', 'Initial Series', '9.17.15.0.0', 'era', (5, 'Ajaw', 3, 'Muwan'), {}, 'as carved', 'MOR', 'hotun ending; memorial of K\'ak\' Tiliw Chan Yopaat'),
    ('QRG_I', 'Quirigua', 'Stela I', 'Initial Series', '9.18.10.0.0', 'era', (10, 'Ajaw', 8, 'Sak'), {}, 'as carved', 'MOR', 'hotun ending'),
    ('QRG_J', 'Quirigua', 'Stela J', 'Initial Series', '9.16.5.0.0', 'era', (8, 'Ajaw', 8, 'Sotz'), {}, 'as carved', 'MOR', 'hotun ending'),
    ('CPN_B', 'Copan', 'Stela B', 'A1-A6', '9.15.0.0.0', 'era', (4, 'Ajaw', 13, 'Yax'), {}, 'as carved', 'MOR', 'k\'atun ending'),
    ('CPN_A', 'Copan', 'Stela A', 'A1-B?', '9.14.19.8.0', 'era', (12, 'Ajaw', 18, 'Kumku'), {}, 'as carved', 'MOR', 'Initial Series'),
    ('CPN_6', 'Copan', 'Stela 6', 'A1-B4', '9.12.10.0.0', 'era', (9, 'Ajaw', 18, 'Sotz'), {}, 'as carved', 'MOR', 'hotun ending'),
    ('CPN_9', 'Copan', 'Stela 9', 'Initial Series', '9.6.10.0.0', 'era', (8, 'Ajaw', 13, 'Pax'), {}, 'cycle coefficient restored by Morley', 'MOR', 'hotun ending'),
    ('CPN_M', 'Copan', 'Stela M', 'Initial Series', '9.16.5.0.0', 'era', (8, 'Ajaw', 8, 'Sotz'), {}, 'as carved', 'MOR', 'hotun ending'),
    ('CPN_P', 'Copan', 'Stela P', 'Initial Series', '9.9.10.0.0', 'era', (2, 'Ajaw', 13, 'Pop'), {}, 'as carved', 'MOR', 'hotun ending'),
    ('CPN_N_base', 'Copan', 'Stela N', 'B10-B15', '9.16.10.0.0', 'era', (1, 'Ajaw', 8, 'Sip'), {}, 'as carved ([sic] in the source: 8 Sip)', 'GML', 'base of a deep-past count'),
    ('CPN_N_tgt_G', 'Copan', 'Stela N', 'target CR as carved', '1.12.5.12.9.0.0.0', 'T', (1, 'Ajaw', 8, 'Chen'), {}, 'target LC from Thompson\'s corrected DN; CR as given by Gronemeyer and MacLeod', 'GML', 'deep-past date'),
    ('CPN_N_tgt_T', 'Copan', 'Stela N', 'target as given by Thompson', '1.12.5.12.9.0.0.0', 'T', (1, 'Ajaw', 8, 'Sak'), {}, 'katun of the DN read 7 for carved 19 (Thompson)', 'THO', 'deep-past date'),
    ('CPN_C_base', 'Copan', 'Stela C', 'per Thompson', '1.12.19.17.19.14.17.0', 'T', (6, 'Ajaw', 18, 'Kayab'), {}, 'higher places supplied by Thompson', 'THO', 'deep-past date'),
    ('CPN_C_tgt', 'Copan', 'Stela C', 'per Thompson', '9.14.0.0.0', 'era', (6, 'Ajaw', 13, 'Muwan'), {}, 'as given', 'THO', 'k\'atun ending'),
    ('TIK_3', 'Tikal', 'Stela 3', 'B1-B3', '9.2.13.0.0', 'era', (4, 'Ajaw', 13, 'Kayab'), {}, 'as carved', 'MOR', 'period ending'),
    ('TIK_10_base', 'Tikal', 'Stela 10', 'per Thompson', '0.0.0.19.18.8.15.7', 'T', (8, 'Manik', 10, 'Mol'), {}, 'base reconstructed by Thompson; month position not carved', 'THO', 'opening date (reconstruction)'),
    ('TIK_10_tgt', 'Tikal', 'Stela 10', 'per Thompson', '9.2.0.0.0', 'era', (4, 'Ajaw', 13, 'Wo'), {}, 'CR read by Thompson', 'THO', 'period ending'),
    ('TIK_10_g1', 'Tikal', 'Stela 10', 'west side (Grofe)', '9.2.11.7.8', 'era', (4, 'Lamat', 6, 'Yaxkin'), {}, 'as read', 'GRO', 'historical date'),
    ('TIK_10_g2', 'Tikal', 'Stela 10', 'final date (Grofe)', '9.2.11.10.16', 'era', (7, 'Kib', 14, 'Yax'), {}, 'as read', 'GRO', 'accession of Chak Tok Ich\'aak II'),
    ('TIK_T6_ded', 'Tikal', 'Temple 6', 'facade', '9.16.15.0.0', 'era', (7, 'Ajaw', 18, 'Pop'), {}, 'as given', 'FUL', 'dedication of the glyphic facades'),
    ('TIK_T6_5b', 'Tikal', 'Temple 6', 'facade', '5.0.0.0.0', 'era', (12, 'Ajaw', 3, 'Sak'), {'MA': 5, 'C': 5}, 'as given', 'FUL', 'end of bak\'tun 5 with Lunar Series, backward-calculated'),
    ('YAX_11', 'Yaxchilan', 'Stela 11 (front)', 'Initial Series', '9.16.1.0.0', 'era', (11, 'Ajaw', 8, 'Sek'), {}, 'as carved', 'MOR', 'Initial Series'),
    ('YAX_A44', 'Yaxchilan', 'Altar in front of Structure 44', 'Initial Series', '9.12.8.14.1', 'era', (12, 'Imix', 4, 'Pop'), {}, 'carved 9.12.8.14.0 read with k\'in +1 by Morley', 'MOR', 'Initial Series'),
    ('NAR_22', 'Naranjo', 'Stela 22', 'B1-B3', '9.12.15.13.7', 'era', (9, 'Manik', 0, 'Kayab'), {}, 'as carved ("without error")', 'MOR', 'Initial Series'),
    ('NAR_24', 'Naranjo', 'Stela 24', 'B1-B3', '9.12.10.5.12', 'era', (4, 'Eb', 10, 'Yax'), {}, 'as carved', 'MOR', 'Initial Series'),
    ('TUX', 'Tuxtla', 'Tuxtla Statuette', 'fig. 73', '8.6.2.4.17', 'era', (8, 'Kaban', 0, 'Kankin'), {}, 'number carved; CR partly effaced, reached by Morley\'s calculation', 'MOR', 'early Initial Series'),
    ('LEY', 'Leiden', 'Leyden Plate', 'fig. 75 A', '8.14.3.1.12', 'era', (1, 'Eb', 0, 'Yaxkin'), {}, 'as carved', 'MOR', 'early Initial Series'),
    ('ELP_46', 'El Palmar', 'Stela 46', 'per source', '8.7.1.0.0', 'era', (4, 'Ajaw', 8, 'Sotz'), {}, 'as read', 'WLC', 'early period ending'),
    ('XUL_10', 'Xultun', 'Stela 10', 'per source', '10.3.0.0.0', 'era', (1, 'Ajaw', 3, 'Yaxkin'), {}, 'as read', 'WLC', 'late period ending'),
    ('OLM_ear', 'unknown', 'Olmec earspool', 'per source', '6.3.10.9.0', 'era', (2, 'Ajaw', 3, 'Keh'), {}, 'as given', 'WMC', 'earliest known Tzolk\'in inscription'),
    ('CHZ_2', 'Chiapa de Corzo', 'Stela 2', 'per source', '7.16.3.2.13', 'era', None, {}, 'reconstruction (alternative 8.7.3.2.13)', 'WLC', 'earliest contemporaneous Long Count'),
    ('TZP_C', 'Tres Zapotes', 'Stela C', 'per source', '7.16.6.16.18', 'era', None, {}, 'as read', 'WLC', 'early Long Count'),
    ('LMJ_1a', 'La Mojarra', 'Stela 1', 'per source', '8.5.3.3.5', 'era', None, {}, 'as read', 'WLC', 'early Long Count'),
    ('LMJ_1b', 'La Mojarra', 'Stela 1', 'left column', '8.5.16.9.7', 'era', None, {}, 'as read', 'WLC', 'early Long Count'),
    ('TIK_29', 'Tikal', 'Stela 29', 'per source', '8.12.14.8.15', 'era', None, {}, 'as read', 'WLC', 'earliest unequivocally Maya Long Count'),
    ('PAL_PT', 'Palenque', 'Palace Tablet', 'per source', '9.10.11.17.0', 'era', None, {}, 'as given (worked example 1,372,300 days)', 'WLC', 'date on the Palace Tablet'),
    ('PNG_14', 'Piedras Negras', 'Stela 14', 'per source', '9.16.6.12.16', 'era', None, {}, 'as given', 'FUL', 'Lunar Series date'),
    ('PNG_16', 'Piedras Negras', 'Stela 16', 'per source', '9.16.14.14.18', 'era', None, {}, 'as given', 'FUL', 'Lunar Series date'),
    ('PNG_25', 'Piedras Negras', 'Stela 25', 'per source', '9.8.10.3.14', 'era', None, {}, 'as given', 'FUL', 'Lunar Series date'),
    ('PNG_26', 'Piedras Negras', 'Stela 26', 'per source', '9.9.14.10.0', 'era', None, {}, 'as given', 'FUL', 'Lunar Series date'),
]

# Distance numbers and the equations they sit in: (id, digits, frame, src, base_id, op, target_id, status)
DISTANCES = [
    ('DN_TRT6', '3.8.3.9.2', 'TRT_6_ded', '+', 'TRT_6_PE13', 'as carved (M5-P1)', 'GML'),
    ('DN_PALTC', '6.14.0', 'PAL_TC_a', '+', 'QRG_C_era', 'as read', 'WLC'),
    ('DN_TXIX', '2.8.3.8.0', 'PAL_TXIX_a', '+', 'PAL_TXIX_b', 'as read', 'WLC'),
    ('DN_TI_fut', '10.11.10.5.8', 'PAL_HC', '+', 'PAL_TI_fut', 'as carved', 'WLC'),
    ('DN_TI_deep', '7.18.2.9.2.12.1', 'PAL_TI_acc', '-', 'PAL_TI_deep', 'tun read 2 for carved 1 (Long 1923)', 'THO'),
    ('DN_TI_deep_c', '7.18.2.9.1.12.1', 'PAL_TI_acc', '-', 'PAL_TI_deep', 'tun as carved (1)', 'THO'),
    ('DN_CPN_N_c', '14.17.19.10.0.0', 'CPN_N_base', '-', 'CPN_N_tgt_G', 'as carved', 'GML'),
    ('DN_CPN_N_t', '14.17.7.10.0.0', 'CPN_N_base', '-', 'CPN_N_tgt_T', 'katun read 7 for carved 19 (Thompson)', 'THO'),
    ('DN_CPN_C', '11.14.5.1.0', 'CPN_C_base', '+', 'CPN_C_tgt', 'as given', 'THO'),
    ('DN_TIK10_t', '1.12.19.9.3.11.2.13', 'TIK_10_base', '+', 'TIK_10_tgt', '11 read 12 and k\'in 13 supplied (Thompson)', 'THO'),
    ('DN_QRG_F', '1.8.13.0.9.16.10.0.0', 'QRG_F_ded', '-', 'QRG_F_deep', 'Thompson\'s reading', 'THO'),
    ('DN_QRG_D', '6.8.13.0.9.16.15.0.0', 'QRG_D_ded', '-', 'QRG_D_deep', 'Thompson\'s reading', 'THO'),
]

# Integers the sources give as day counts (no digit string)
INTEGERS = [
    ('XUL_A', 'Xultun', 'Structure 10K-2, north wall, Number A', 1195740, 'MKX', 'column of four large numbers; A divisible by 819'),
    ('PAL_LOUNS', 'Palenque', 'Tablet of the Cross interval (Lounsbury)', 1359540, 'MKX', 'pre-era interval = 4 x 819 x 415'),
    ('TIK_10_DN_grofe', 'Tikal', 'Stela 10 DN 1.11.19.9.3.11.2.[0] (Grofe)', 1841641600, 'GRO', 'deep-time interval read with k\'in 0'),
    ('DRS_SERP_PRE', 'Dresden', 'Serpent Series preface DN (Grofe reading)', 5482135, 'GRO', 'introductory distance number, pp. 61 and 69'),
]

# Codex long numbers (Dresden), each with its source
CODEX = [
    ('DRS_p52_13s', 'p. 52 era date, thirteen 13s', '13.13.13.13.13.13.13.13.13.13.13.13.13.0.0.0.0', 'prior', (4, 'Ajaw', 8, 'Kumku'), 'thirteen 13s (Callaway via Gronemeyer and MacLeod); lower places 0 assumed, since the source gives the CR 4 Ajaw 8 Kumk\'u', 'GML'),
    ('DRS_SERP_base_T', 'Serpent base (Beyer via Thompson)', '1.12.16.3.16.14.11.4', 'T', (9, 'Kan', 12, 'Kayab'), 'LC established by Beyer 1943; higher places from Thompson\'s frame', 'THO'),
    ('DRS_SERP_base_W', 'Serpent base (Wikipedia)', '1.18.1.8.0.16', 'priorneg', (9, 'Kan', 12, 'Kayab'), 'given as 1.18.1.8.0.16 in the prior era (5,482,096 days)', 'WLC'),
    ('DRS_SERP_tgt', 'Serpent number target (pp. 61-62)', '10.8.5.0.6', 'era', (3, 'Kimi', 14, 'Kayab'), 'base + 4.6.11.10.7.2 (Thompson)', 'THO'),
    ('DRS_SERP_3a', 'Serpent number 3a', '10.4.6.15.14', 'era', (3, 'Ix', 7, 'Pax'), 'as given by Grofe', 'GRO'),
    ('DRS_RING_base', 'Ring base', '12.12.17.3.1', 'prior', (13, 'Imix', 9, 'Wo'), 'ring number 7.2.14.19 before 13.0.0.0.0', 'WLC'),
    ('DRS_RING_tgt', 'Ring-number Long Count', '10.6.10.6.3', 'era', (13, 'Akbal', 1, 'Kankin'), 'ring base + DN 10.13.13.3.2', 'WLC'),
    ('DRS_LATE', 'Late Long Count', '10.19.6.1.8', 'era', None, 'as given', 'WLC'),
    ('DRS_ECL', 'Eclipse table entry', '9.16.4.10.8', 'era', None, 'entry date (same LC as PAL_TS_ecl)', 'WLC'),
    ('DRS_VEN_base', 'Venus base', '9.9.9.16.0', 'era', (1, 'Ajaw', 18, 'Kayab'), 'base date (Fuls reconstruction)', 'FVT'),
    ('DRS_VEN_wo', 'Venus base as written with 18 Wo', '9.9.9.16.0', 'era', (1, 'Ajaw', 18, 'Wo'), 'LC as written beside 1 Ahaw 18 Wo', 'FVT'),
    ('DRS_VEN_dn', 'Venus introduction LC', '9.9.16.0.0', 'era', (1, 'Ajaw', 18, 'Kayab'), 'as written beside 1 Ahaw 18 K\'ayab', 'FVT'),
    ('DRS_VEN_old', 'Venus ring base', '12.19.13.16.0', 'prior', (1, 'Ajaw', 18, 'Kayab'), 'creation minus ring number 6.2.0', 'FVT'),
    ('DRS_MARS_1', 'Mars/water table base 1', '1.4.3.6.10', 'era', (9, 'Ok', 13, 'Mak'), 'base date (Bricker et al. Table 1)', 'BAB'),
    ('DRS_MARS_2', 'Mars/water table base 2', '8.6.16.7.14', 'era', (9, 'Ix', 7, 'Mak'), 'base date', 'BAB'),
    ('DRS_MARS_3', 'Mars/water table base 3', '9.11.11.15.14', 'era', (9, 'Ix', 2, 'Yaxkin'), 'base date', 'BAB'),
    ('DRS_MARS_4', 'Mars/water table base 4', '9.13.10.15.14', 'era', (9, 'Ix', 12, 'Muwan'), 'base date', 'BAB'),
    ('DRS_MARS_5', 'Mars/water table base 5', '9.15.9.15.14', 'era', (9, 'Ix', 17, 'Sek'), 'base date', 'BAB'),
    ('DRS_MARS_6', 'Mars/water table base 6', '9.17.15.6.14', 'era', (9, 'Ix', 12, 'Sip'), 'base date', 'BAB'),
    ('DRS_MARS_7', 'Mars/water table base 7', '9.19.7.2.14', 'era', (9, 'Ix', 17, 'Chen'), 'base date', 'BAB'),
    ('DRS_MARS_8', 'Mars/water table base 8', '10.9.5.1.14', 'era', (3, 'Ix', 2, 'Kankin'), 'base date', 'BAB'),
    ('DRS_MARS_9', 'Mars/water table base 9', '10.11.4.0.14', 'era', (9, 'Ix', 7, 'Sip'), 'base date', 'BAB'),
    ('DRS_MARS_10', 'Mars synodic table base', '9.19.7.15.8', 'era', (3, 'Lamat', 6, 'Sotz'), 'base date', 'BAB'),
]
CODEX_DISTANCES = [
    ('DN_SERP', '4.6.11.10.7.2', 'DRS_SERP_base_T', '+', 'DRS_SERP_tgt', 'Thompson', 'THO'),
    ('DN_RING', '10.13.13.3.2', 'DRS_RING_base', '+', 'DRS_RING_tgt', 'Wikipedia', 'WLC'),
    ('DN_VEN', '9.9.16.0.0', 'DRS_VEN_old', '+', 'DRS_VEN_base', 'Fuls', 'FVT'),
    ('DN_VENRING', '6.2.0', 'DRS_VEN_old', '+', 'QRG_C_era', 'Fuls (ring number 6.2.0 up to the creation date)', 'FVT'),
]

# Periods and intervals the sources give as closures or units (T2, T3)
PERIODS = [
    (819, '819-day count', 'WMC'), (3276, '4 x 819 (four stations)', 'MKX'), (16380, '20 x 819 (Linden and Bricker calendar)', 'LB23'),
    (1195740, 'Xultun Number A', 'MKX'), (1359540, 'Palenque interval (Lounsbury)', 'MKX'),
    (2392, 'Palenque lunar unit, 81 months', 'FUL'), (4400, 'lunar unit, 149 months (Wikipedia)', 'WMC'),
    (177, 'six lunar months (Coba backward count)', 'FUL'), (490862, 'Tortuguero DN 3.8.3.9.2', 'GML'),
    (2340, 'Venus-Mercury almanac, Dresden 30c-33c', 'WMA'), (18980, 'Calendar Round', 'WMC'), (11960, 'eclipse table total (codex)', 'WMA'),
    (2922, 'Piedras Negras St. 14 to St. 16 interval', 'FUL'), (8766, 'Piedras Negras St. 25 to St. 26 interval', 'FUL'),
    (696600, 'Tikal 5.0.0.0.0 to 9.16.15.0.0', 'FUL'),
]
