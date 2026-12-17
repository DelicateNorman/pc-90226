# Comparing the two base products

Write
$$
 U=Z-Z_0,\qquad V=T(P-P_0),\qquad E=U+V,\qquad \eta=L^{-3}.
$$
Here $U$ is a matrix difference, not one of the $U_i$ above. We prove
$$
 J(P,Z)-J(P_0,Z_0)\ \ge\
 \frac{L}{3r}c+ L\|E\|^2+\mathcal B_{\Phi}(Z_0,U)
 -3\eta(D^2+\|U\|^2). \tag{11}
$$

**Change in $Z$ at $P_0$.** By stationarity this change is at least
$$
 L\|U\|^2+\mathcal B_{\Phi}(Z_0,U)-\eta\|U\|^2.
$$
Indeed the remainder of $G$ was just bounded. The Hessian of $C$ has norm at most $20r^2 M^2$ on the ball: differentiate $h(1-r^2 s)/r^2-s$ in $s=\|Z\|^2$ to get $\ln(1-r^2 s)$. The quadratic swap term has Hessian norm at most $2tn$. For $a=a(Z)$, $a\ge1/2$, $\|da\|\le2r^2 M$, $\|d^2a\|\le4r^2$. Hence $2ba\langle W_0,Z\rangle$ costs at most $16br^2 M\sqrt n$ in Hessian norm. The $c$ term vanishes at $P_0$, and the correction is linear. Together the costs fit $\eta$ by (7).

**Change of $P$ at the final $Z$.** The cost $(b/r)a^2 c$ is at least $(L/(2r))c$. The remaining change is
$$
 2b a\langle V,Z\rangle+2nt a_0\langle P-P_0,Z\rangle .
$$
Its value at $Z_0$ is
$$
 2b a_0\langle TZ_0+nr Z_0,P-P_0\rangle .
$$
In this last pairing $TZ_0+nr Z_0$ has empty coefficient $-na_0$, and hence the empty term, with the prefactor, is $b a_0^2 n D^2$. Its nonempty coefficients have absolute sum at most $10 n^2$: the sum for $Z_0$ is $a_0((1+r)^n-1)/r\le2n$, and each swap permutes the configurations. Thus by (5) the pairing with prefactor is at least
$$
 LnD^2-\eta D^2-120 L n^2 d^2 c ,
$$
using $1-a_0^2\le nr^2$.

The change from $Z_0$ to $Z$ in the remaining expression differs from $2L\langle V,U\rangle$ by at most $\eta(D^2+\|U\|^2)$. Indeed, bound the three errors by
$$
 2|ba_0-L|\,nD\|U\|,\qquad
 4b r^2 M^2 nD\|U\|,\qquad 2nt D\|U\|,
$$
respectively, expanding $a=a_0+(a-a_0)$, using $\|V\|\le nD$ and $|ba_0-L|\le2L(n+1)r^2$. Apply (7).

Now $nD^2\ge\|V\|^2-7n^2d^2c$ by (6), giving the square $\|E\|^2$. Since $127 n^2 d^2r\le1/6$ by (7), this proves (11).
