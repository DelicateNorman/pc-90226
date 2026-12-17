# Localizing any competitor

Assume (1). For bookkeeping we repeatedly use
$$
 d^2 r\le e^{-L/4},\quad L\ge 10^6 n,\qquad
 10^{15} L^{30} e^{-L/4}<10^{-12}. \tag{7}
$$
For the last bound the left side decreases for $L\ge10^6$ and the inequality holds at $10^6$ by taking logs. We have $L\le b\le 2L$.

Suppose $X$ has value in (2) no larger than the right side, which is negative by $\ln(1+r^2)\le r^2$. Let $a^2=1-u$ be its largest squared Schmidt coefficient. Write
$$
 X=aP+rZ,\qquad a=\sqrt{1-r^2\|Z\|^2},\qquad
 \sqrt u=r\|Z\|.
$$
Here $P$ is the top unit Schmidt product and $Z$ is orthogonal on both sides. Use $c,\Delta,W$ of the swap estimates for this $P$.

Since $S(X)\ge-\ln(1-u)\ge u$ and $\|T\|_{\rm op}\le n$ on vectors, $u\le nt\le e^{-L/3}$ using $2nL\le e^{L/6}$. The case $u=0$ is impossible since $c\ge0$. Thus
$$
 u L/3 \le -u\ln u \le S(X)
 \le t(2\sqrt u\,\|W\|+nu-a^2c). \tag{8}
$$

First use $\|W\|\le n$ in (8) to get $\sqrt u\le18nr$, and then $c\le108n^2r$ since $a^2\ge1/2$. Thus $ndc\le1$ and $2n^2\sqrt c\le1$ by (7). The earlier estimates now give
$$
 \|W\|\le\sqrt{2n},\qquad \|W\|_{\rm op}\le2.
$$
Substitute back in (8): $\sqrt u\le6r(2\sqrt{2n}+n\sqrt u)\le24r\sqrt n$. In what follows put $M=25\sqrt n$, so $\|Z\|\le M$.

Build the reference product as above. The tensor seed on its axes has the form
$$
 X_0=a_0\sum_S(-r)^{|S|}P_S=a_0P_0+rZ_0,\qquad a_0=(1+r^2)^{-n/2}.
$$
Then $\|Z_0\|\le\sqrt n$ since $1-a_0^2\le nr^2$. Also $1-a_0\le nr^2$ and
$$
 \|Z_0+W_0\|\le3nr .
$$
Indeed the singleton contribution is at most $\sqrt n\,nr^2$, and $\sum_{j\ge2}\binom nj r^{2j-2}\le2n^2r^2$.
