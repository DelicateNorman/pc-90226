# Strict comparison and the equality case

For $\Phi$ in (9) the real gradient is $4Z-4ZZ^*Z$. The Hessian norm as an operator in Frobenius space is at most $4+12\|Z\|_{\rm op}^2$. Its difference between $X,Y$ has norm at most
$$
 12(\|X\|_{\rm op}+\|Y\|_{\rm op})\|X-Y\| .
$$
Both follow by expanding the three derivative terms of the cubic and using the operator norm on the two outside multipliers.

First compare $\mathcal B_{\Phi}(Z_0,-V)$ with $\mathcal B_\Phi(-W_0,-V)$. The integration segments for the two Taylor remainders differ by $Z_0+W_0$ of norm at most $3nr$. On the segment from $-W_0$ to $-W$ the operator norm is at most two, and on its translate at most three. Thus the remainders differ by at most $\eta\|V\|^2$, by (7). But $W_0$ has $n$ singular values one and the rest zero. Consequently $d\Phi(-W_0)=0$, and (3) yields
$$
 \mathcal B_\Phi(-W_0,-V)=\Phi(-W)-n\ge\Delta-n^4dc .
$$

Next change the increment $-V$ to $U=-V+E$. The gradient difference between $Z_0-V$ and $Z_0$ is at most $112\|V\|$ by the translated-segment bound. On the segment from $Z_0-V$ to $Z$ the operator norm is at most $25\sqrt n$, so half the Hessian bound is at most $4000 n$. We obtain
$$
 \mathcal B_{\Phi}(Z_0,U)\ge
 \Delta-n^4 d c-\eta\|V\|^2
 -112\|V\|\|E\|-4000n\|E\|^2 .
$$
Absorb the mixed term using $L\|E\|^2/4+(12544/L)\|V\|^2$. Since $\|U\|^2\le2\|E\|^2+2\|V\|^2$, (11) now gives
$$
 J(P,Z)-J(P_0,Z_0)\ge
 \frac L{4r}c + \frac L2\|E\|^2+\Delta
 -\frac{13000}{L}\|V\|^2-3\eta D^2 .
$$
Here we used $n^4dr\le L/12$, $4000n+6\eta\le L/4$ and $7\eta+12544/L\le13000/L$. Finally (4), (6), $52000n/L+12\eta<1/2$ and $(117000n^2/L+6\eta)d^2\le L/(8r)$ yield
$$
 J(P,Z)-J(P_0,Z_0)\ge
 \frac L{8r}c + \frac L2\|E\|^2+\frac12\Delta . \tag{12}
$$
For any competitor under consideration the left side is nonpositive. Thus $c=\Delta=0$, so $P=P_0$ by (4), and $E=0$, so $Z=Z_0$. This proves (2) and the equality assertion.
