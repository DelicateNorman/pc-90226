# Swaps of a laboratory product

Take an arbitrary unit product $P=A\otimes B$ across laboratories. Denote its single-site densities by $A_i,B_i$, and multiple-site densities by $A_{ij}$ etc. Put
$$
 c_i=\operatorname{Tr}(A_iB_i),\quad c=\sum_i c_i=\langle P,TP\rangle,\qquad
 \Delta=\sum_i(1-\operatorname{Tr}(A_i^2)\operatorname{Tr}(B_i^2)).
$$
Both are nonnegative. The internal entanglement of $A,B$ is unconstrained. Write $U_i=F_iP$, $W=TP$ as coefficient matrices.

## Overlap and operator norm

For $i\ne j$ let $c_{ij}=\langle U_i,U_j\rangle=\operatorname{Tr}(A_{ij}B_{ij})$. Then
$$
 0\le c_{ij}\le d c_i,\qquad n\le\|W\|^2\le n+nd c.
$$
Indeed any positive two-site operator $R$ satisfies $R\le d(\operatorname{Tr}_jR)\otimes I_j$: for a pure vector use Cauchy–Schwarz on its at most $d$ Schmidt terms, then sum. Apply to $A_{ij}$.

The reduced density of $U_i$ on laboratory A is $B_i\otimes A_{\bar i}$ in the corresponding site order. Thus for $j\ne i$,
$$
 \|U_i^*U_j\|^2=\operatorname{Tr}(U_iU_i^*U_jU_j^*)\le c_i,
 \qquad \|U_iU_j^*\|^2\le c_i.
$$
In the first inequality enlarge $B_i\otimes A_{\bar i}$ to $B_i\otimes I$ and use the site-$i$ marginal of $U_j$. For the other use the B laboratory, with transposes in the matrix convention.

By expanding $W^*W$ the off-diagonal sum costs at most $n^2\sqrt c$ in operator norm. The norm of $\sum_i U_i^*U_i$ equals that of the block Gram matrix $(U_iU_j^*)_{ij}$ by vertical stacking. The diagonal blocks have norm at most one and the others norm at most $\sqrt c$. Thus
$$
 \|W\|_{\rm op}^2\le1+2n^2\sqrt c.
$$

## Fourth moment

With $\|W\|_4^4=\operatorname{Tr}[(WW^*)^2]$, we claim
$$
 \|W\|_4^4\le n-\Delta+n^4 d c. \tag{3}
$$
Expand in cyclic words $\operatorname{Tr}(U_i U_j^* U_k U_l^*)$. Constant words give $n-\Delta$, since $A_{\bar i}$ and $A_i$ have the same nonzero spectrum. If both the first and third adjacent pairs change index, bound the word by $c$ using the two Frobenius estimates and Cauchy–Schwarz; likewise for the second and fourth, including the wrap. The nonconstant cases left have just one exceptional index, so it remains to bound $|\operatorname{Tr}(U_j^* U_i U_i^* U_i)|$ for $i\ne j$, allowing conjugation.

As a vector $U_i U_i^* U_i$ is $F_i[(A_i A)\otimes(B_i B)]$, where the densities act just at site $i$. Indeed move the A-laboratory density of $U_i$ back through $F_i$ and use $A_{\bar i}A=A_i A$ from the Schmidt decomposition. Thus the complex trace in question is
$$
 \operatorname{Tr}(A_{ij} B_i B_{ij} A_i)
$$
by the two-site swap identity. Split cyclically at $\sqrt{A_{ij}}$ and $\sqrt{B_{ij}}$ and use Frobenius Cauchy–Schwarz. The squared norms are $\operatorname{Tr}(A_{ij} B_i B_{ij} B_i)$ and $\operatorname{Tr}(B_{ij} A_i A_{ij} A_i)$. The first is at most $d\operatorname{Tr}(A_i B_i^3)\le d c_i$ by the two-site bound on $B_{ij}$, and the second is bounded in the same way. This proves (3).
