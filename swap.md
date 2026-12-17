# Decomposing the swapped product

Let $P=A\otimes B$ be any unit product across laboratories. Write $A_i,B_i$ for site densities, $A_S,B_S$ for subset densities, and
$$
 c_i=\operatorname{Tr}(A_i B_i),\quad c=\sum_i c_i=\langle P,TP\rangle,\quad
 \Delta=\sum_i(1-\operatorname{Tr}(A_i^2)\operatorname{Tr}(B_i^2)).
$$
Both $c,\Delta$ are nonnegative. No factorization over sites is assumed. Put $F_S=\prod_{i\in S} F_i$. For any $i\in S$,
$$
 0\le\langle P,F_SP\rangle=\operatorname{Tr}(A_S B_S)\le d^{|S|-1}c_i .
$$
Indeed $A_S\le d^{|S|-1} A_i\otimes I$ by Cauchy–Schwarz on the Schmidt sum for a pure vector and then convex combination. Writing $U_i=F_iP$ and $W=TP$ as coefficient matrices therefore gives
$$
 n\le\|W\|^2\le n+nd c.
$$

## Two factors of overlap

For distinct $i,j$ we also have
$$
 \|U_i^* U_j\|^2,\ \|U_i U_j^*\|^2\ \le\ d c_i c_j .
$$
Indeed $U_i U_i^*=B_i\otimes A_{\bar i}\le d B_i\otimes A_j\otimes I$ in site order. Use Cauchy–Schwarz as above, now with at most $d$ Schmidt terms across $j$ versus the remaining sites of $\bar i$ (also valid for an empty remainder). The $i,j$ marginal of $U_jU_j^*$ is $A_i\otimes B_j$, so taking the trace against it proves the first inequality. For right vectors exchange the two laboratories, accounting for transposes in the matrix representation.

## Resolving the two-site overlap

In orthonormal eigenbases of $A_i,B_i$ let $\Pi_{ia},\Gamma_{ib}$ be their respective rank-one eigenprojections. The at most $d^2$ nonzero vectors
$$
 u_{iab}=F_i[(\Pi_{ia} A)\otimes(\Gamma_{ib} B)]
$$
are the individual Schmidt terms of $U_i$: after swapping, the A side has the $b$-th B vector at $i$ and the $a$-th A partner on the rest, and conversely on B. The norms $s_{iab}$ are square roots of products of the two eigenvalues. In particular $\sum s^2=n$ and $\sum s^4=n-\Delta$, summing over all terms at all sites.

For $i\ne j$ the sum of **absolute values** of pairings of these terms satisfies
$$
 \sum_{a,b,e,f}|\langle u_{iab},u_{jef}\rangle_{\mathbb C}|\le d^2 c_i . \tag{3}
$$
Indeed each complex pairing is
$\operatorname{Tr}(A_{ij} Q B_{ij} R)$ with $Q=\Pi_{ia}\Gamma_{jf}$, $R=\Gamma_{ib}\Pi_{je}$, by moving the filters across the swaps. Split at $\sqrt{A_{ij}},\sqrt{B_{ij}}$ and bound by
$\sqrt{\operatorname{Tr}(A_{ij} Q B_{ij} Q)\operatorname{Tr}(A_{ij} R B_{ij} R)}$.
The sum of the first trace over $a,f$ is the overlap of the two classical distributions in the product basis of $Q$, at most the overlap of their site-$i$ marginals, which is $c_i$ by diagonalization of $A_i$. The same argument for $R$ uses $B_i$. The sums of the square roots each cost at most $d\sqrt{c_i}$, proving (3).
