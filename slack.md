# Alternative check of the comparison constants

This check of the revised proof starts directly at (11) and avoids using the intermediate Young estimates in (12). Put
$$
 x=\sqrt L\|E\|,\qquad y=\sqrt{\Delta},\qquad z=\sqrt{(L/r)c},\qquad
 h=10^{-7},\quad w=h^2.
$$
All three variables are nonnegative, and $nd^2rL\le w$. Thus $\sqrt H\le y+z=:a$, $\|V\|\le4\sqrt n\,a$, $\|\widehat V\|\le9\sqrt n\,a$ and $\sqrt L\|J_1\|\le x+5hz=:b_1$. Here $K\le24nd^2c$ controls the last difference.

Relative to $x^2+y^2+z^2/2$ the losses are bounded above by the sum of the following polynomials:

* From $\mathcal E$ in (11):
$$
 10^5w((x+4a)^2+16a^2)+8wa^2+127wz^2.
$$
Indeed $\sqrt{Lr}\|U\|\le h(x+4a)$.
* From the signed swap pairings in (11), expanded as in the proof of (12):
$$
 2wx^2+4wx(6a+4hz)+40w^2z^2.
$$
For the mixed term use
$$
 \frac{2t}{\sqrt{L}}\|na_0 Q-T^2Q\|
 \le 4nr\sqrt{L}\big(6a+4\sqrt{nd^3r/L}\,z\big)
 \le 4w(6a+4hz).
$$
Here the coefficient of the second term uses $(nrd)^{3/2}\le w^{3/2}$ after multiplication; bounding the square root alone by $h$ would not be justified for unbounded $d$.

* From the translated quartic segment, its gradient difference, and the continuation to large singular values:
$$
 24\cdot81 w a^2+(y/8+48\cdot9 h a)b_1+0.54 b_1^2 .
$$
Use $\sqrt L\ge32$ and $r\sqrt{n/L}\le h$.

The [program](slack.py) subtracts these upper bounds and the desired $0.1x^2+0.9y^2+0.4z^2$. The remaining quadratic form is positive definite by exact leading principal minors. This verifies the final coefficients independently of the Young splits in the main argument, conditional on the same earlier inequalities. It does not prove (11) or the preceding operator statements.
