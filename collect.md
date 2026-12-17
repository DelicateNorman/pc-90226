# Keeping the signed terms together

Separate norm bounds on the last two pairings in (11) would lose an additional factor $n$. We instead show
$$
 \mathcal D\ge 0.45(L/r)c + 0.95L\|E\|^2+\mathcal B_\Psi(Z_0,U)-0.01\Delta . \tag{12}
$$
Here and throughout, terminating decimals denote exact rationals.

Insert $U=E-V$ into those pairings. After removing the common $t$ the result is
$$
 \langle E,TE\rangle+2\langle E,na_0 Q-T^2Q\rangle+
 \langle Q,T^3 Q\rangle-2na_0\langle Q,TQ\rangle .
$$
The last two terms are bounded below by $-20n^2d^2 c$ by (6). The first is at least $-n\|E\|^2$. For the second use
$$
 \|na_0 Q-T^2Q\|^2\le 8n^2D^2+14n^3d^3 c\le32n^2H+14n^3d^3 c.
$$
Thus the total cost including $t$ is at most
$$
 (nt+L/40)\|E\|^2+
 \frac{40t^2}L(32n^2H+14n^3d^3c)+20tn^2d^2 c.
$$

## Scalar slack

Since $\|U\|^2+\|V\|^2\le2\|E\|^2+33nH$, the error in (11) satisfies
$$
 \mathcal E\le 2\cdot10^5 Lr\|E\|^2+4\cdot10^6 Lnr H+127Lnd^2 c.
$$

For clarity put $D_c=(L/r)c$, so $H\le\Delta+D_c$ since $d^2r\le1$. The two costs together are bounded by
$$
 \begin{aligned}
 &\big(1/40+2\omega+2\cdot10^5\omega\big)L\|E\|^2\\
 &\quad+(4\cdot10^6+5120)\omega H+
 (127\omega+2240\omega^3+40\omega^2)D_c .
 \end{aligned}
$$
For example $40t^2\cdot14n^3d^3 c/L\le2240(nrd)^3D_c$, and $5120L n^2r^2\le5120\omega$. Since $\omega\le10^{-14}$ this proves (12). The factor $n$ that remains in the errors is small when multiplied by $rL$; no estimate requires $n\le L$.
