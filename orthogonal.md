# An orthogonal comparison matrix

We construct $\widehat W$ having precisely the singular values $s_{iab}$, with zeros appended as needed. Zero-pad the original coefficient matrices into a larger square if needed for this comparison only. All spectral functions below vanish at zero; $T$ always acts in the original space. The crucial estimate is
$$
 K:=\|W-\widehat W\|^2
 \le 24 n d^2 c. \tag{4}
$$

If $c=0$, the pairwise product bounds on the previous page give orthogonal supports on both sides and we take $\widehat W=W$. Otherwise call a term large if $s^2\ge c$. Let their sum be $W_+=X\Sigma Y^*$ with $X,Y$ the respective matrices of unit singular vectors and $\Sigma$ diagonal, entries $s$. The columns from a given site are orthonormal on each side, but different sites may overlap. Set $G_X=X^*X$ and similarly for $Y$. Then
$$
 \|(G_X-I)\Sigma\|^2,\ \|(G_Y-I)\Sigma\|^2\le d c .
$$
For example the squared contributions across sites $i\ne j$ involve one squared singular value times the squared overlap of two left vectors. Insert the other squared singular value at cost $1/c$ and sum, including also small terms. For each ordered pair before the cost, the sum on the two sides respectively is $\|U_i^*U_j\|^2$ and $\|U_i U_j^*\|^2$. Both are at most $d c_i c_j$ by the two-factor estimate, so the bound follows by summing.

## Both polar factors

Take $X=Q_X\sqrt{G_X}$, $Y=Q_Y\sqrt{G_Y}$ with isometries extended over any kernel by completing orthonormal systems. Write $E_X=\sqrt{G_X}-I$ and similarly $E_Y$. The displayed bounds apply also to $E_X\Sigma,E_Y\Sigma$ by the scalar inequality $|\sqrt{x}-1|\le |x-1|$.

By (3), $\|W_+\|^2\le\operatorname{Tr}\Sigma^2+nd^2c$. Also
$$
 \langle W_+,Q_X\Sigma Q_Y^*\rangle
 =\Re\operatorname{Tr}[\Sigma(I+E_X)\Sigma(I+E_Y)]
 \ge\operatorname{Tr}\Sigma^2-\|E_X\Sigma\|^2-\|E_Y\Sigma\|^2.
$$
Indeed $G_X$ has unit diagonal, so $\operatorname{Tr}(\Sigma^2E_X)=-\|E_X\Sigma\|^2/2$, likewise for $Y$; bound the mixed term by Cauchy–Schwarz. Thus the squared distance is at most $nd^2c+4dc\le5nd^2c$.

Complete these systems with mutually orthogonal new unit directions on each side for the remaining terms, retaining their singular values, to define $\widehat W$. The discarded squared mass $m=\sum_{s^2<c}s^2$ is at most $nd^2c$ by counting. Thus $\|\widehat W-Q_X\Sigma Q_Y^*\|^2=m$, and $\|W-W_+\|^2\le m+nd^2c$ by (3). Bounding the squared norm of a sum of three errors by three times the sum of their squares proves (4). The argument allows an empty large set; it uses no lower bound on any nonzero singular value.
