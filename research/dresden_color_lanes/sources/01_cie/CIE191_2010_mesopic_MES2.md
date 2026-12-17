# CIE 191:2010 mesopic photometry system (MES2), as quoted in a fetched paper

Source fetched: https://eprints.whiterose.ac.uk/119719/10/oe-25-15-18365.pdf (fetched via Firecrawl PDF parser; landing page https://eprints.whiterose.ac.uk/119719)
Citation: Gao, C., Xu, Y., Wang, Z., Melgosa, M., Pointer, M., Luo, M.R., Xiao, K., Li, C. (2017).
"Improved computation of the adaptation coefficient in the CIE system of mesopic photometry."
Optics Express 25(15), 18365-18377. doi:10.1364/OE.25.018365. (They cite the system as [3] CIE Publication 191:2010.)
The CIE 191:2010 publication itself was not fetched (paywalled CIE webshop).

## Equations as given in the paper (Section 1, Eqs. 1-13)

Eq. (1)  M(m) V_mes(lambda) = m V(lambda) + (1 - m) V'(lambda),   for 0 <= m <= 1
         "where M(m) is a normalizing constant such that V_mes(lambda) attains a maximum value of 1"
         m = "coefficient of adaptation"; m = 0 gives V_mes = V'; m = 1 gives V_mes = V.
         "in the range from 0.005 cd m^-2 to 5.0 cd m^-2"

Eq. (2)  L_mes = 683 / V_mes(lambda_0) * integral_380^780 V_mes(lambda) E(lambda) dlambda,  lambda_0 = 555 nm
         E(lambda) is spectral radiance in W m^-2 sr^-1 nm^-1.

Eq. (3)  L_p = 683 * integral_380^780 V(lambda) E(lambda) dlambda ,  L_s = 1700 * integral_380^780 V'(lambda) E(lambda) dlambda
         (NOTE: the PDF text parse printed V(lambda) inside the L_s integral; L_s is the scotopic luminance, defined with V'(lambda).)

Eq. (4)  C = V'(lambda_0) = 683/1699   (parse shows "C = V(lambda_0) = 683/1699"; V(lambda_0) = 1 is stated just before)

Eq. (5)  L_mes = [ m L_p + (1 - m) L_s C ] / [ m + (1 - m) C ]

Eq. (6)  m = a + b log10(L_mes)
Eq. (7)  a = 0.7670,  b = 0.3334        (original CIE 191:2010 values)

Eq. (8)  If L_s <= 0.005 cd m^-2 then m = 0 and L_mes = L_s
Eq. (9)  If L_p >= 5.0 cd m^-2 then m = 1 and L_mes = L_p
Eq. (10) mesopic range: L_s > 0.005 cd m^-2 and L_p < 5.0 cd m^-2

Iteration recommended by CIE MES2: start m_0 = 0.5, then
Eq. (11) L_mes,n = [ m_n L_p + (1 - m_n) L_s C ] / [ m_n + (1 - m_n) C ]
Eq. (12) m_(n+1) = a + b log10(L_mes,n)
Eq. (13) stop when |m_(n+1) - m_n| <= epsilon  (paper uses epsilon = 10^-5)

## Revised a, b proposed by Gao et al. 2017 (their Eqs. 20-21), so that F(m)=0 has a unique root
Eq. (20) 0.005 = 10^(-a/b) ,  5 = 10^((1-a)/b)
Eq. (21) b = 1/3 ,  a = 1 - log10(5)/3
"The difference however, between the original and the new values of the parameters a and b is very small"

## Other mesopic-range statement fetched
https://en.wikipedia.org/wiki/Mesopic_vision : "Mesopic levels range approximately from 0.01 to 3.0" cd/m^2 (general statement, not the CIE 191 limits). Same page: photopic function peaks at 683 lm/W at 555 nm, scotopic at roughly 1700 lm/W at 507 nm.
