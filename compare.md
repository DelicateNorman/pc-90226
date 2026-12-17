# Comparing the two base products

Set $U=Z-Z_0$, $Q=P-P_0$, $V=TQ$, $E=U+V$, $H=\Delta+d^2 c$ as above. Write $\mathcal D=J(P,Z)-J(P_0,Z_0)$. We first show
$$
 \begin{aligned}
 \mathcal D\ \ge\ &\frac L{2r} c+L\|E\|^2+\mathcal B_\Psi(Z_0,U)\\
 &+t\left(\langle U,TU\rangle+2na_0\langle Q,U\rangle\right)-\mathcal E,\\
 \mathcal E={}&10^5 L r(\|U\|^2+\|V\|^2)+2Ln^2r^2D^2+127Lnd^2c.
 \end{aligned} \tag{11}
$$

**Change in $Z$ at $P_0$.** By stationarity we need only Taylor remainders. Retain $L\|U\|^2$, the $\Psi$ remainder and $t\langle U,TU\rangle$. The other remainders together cost at most $5\cdot10^4 Lr\|U\|^2$: use (10) and the following bounds on the ball. The Hessian of $C$ has norm at most $20r^2M^2$ by differentiating $h(1-r^2s)/r^2-s$ in $s=\|Z\|^2$ to get $\ln(1-r^2s)$. Since $a\ge1/2$, $\|da\|\le2r^2 M$, $\|d^2a\|\le4r^2$. Hence $2ba\langle W_0,Z\rangle$ costs at most $16br^2 M\sqrt n$ in Hessian norm. Use $M=25\sqrt n$, $nr\le1$ and $b\le2L$. The $c$ term is zero at $P_0$ and the correction is linear.

**Change in $P$ at $Z$.** The term $(b/r)a^2 c$ gives at least $(L/(2r))c$. The rest of the change is
$$
 2b a\langle V,Z\rangle+2nt a_0\langle Q,Z\rangle .
$$
Its value at $Z_0$ is $2b a_0\langle TZ_0+nr Z_0,Q\rangle$. In this pairing $TZ_0+nrZ_0$ has empty coefficient $-na_0$, contributing $b a_0^2 n D^2$ with the prefactor. Its remaining coefficients are symmetric in the sites with absolute sum at most $10n^2$: the sum for $Z_0$ is at most $((1+r)^n-1)/r\le2n$, and each swap permutes the configurations. Using the nonempty overlap bound and the averaging argument of (6), the pairing with prefactor is at least
$$
 LnD^2-2Ln^2r^2D^2-120Lnd^2 c .
$$

The increment from $Z_0$ to $Z$ in the same expression differs from $2L\langle V,U\rangle+2nt a_0\langle Q,U\rangle$ by at most
$$
 (2|b a_0-L|+4br^2M^2)\|V\|\|U\|\le 6000 Lr\|V\|\|U\|.
$$
Use $|b a_0-L|\le2L(n+1)r^2$. Now (6) gives $nD^2\ge\|V\|^2-7nd^2 c$, completing the square in (11).
