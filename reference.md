# Choosing the reference product

At each site take unit top eigenvectors $a_i,\widetilde b_i$ of $A_i,B_i$ with eigenvalues $\alpha_i,\beta_i$. Then $|\langle a_i,\widetilde b_i\rangle_{\mathbb C}|^2\le d^2c_i$ (the complex inner product is used inside absolute values). Project $\widetilde b_i$ onto $a_i^\perp$ and normalize to get $b_i$, choosing any unit vector there if the projection vanishes. Before any further phase changes,
$$
 \|b_i-\widetilde b_i\|^2\le2d^2c_i,\quad
 \langle b_i,A_i b_i\rangle\le 2d c_i+4d^2c_i,\quad
 \langle a_i,B_i a_i\rangle\le d c_i.
$$
Use $\alpha_i,\beta_i\ge1/d$ and the triangle inequality for $\sqrt{A_i}b_i$.

Let $P_0=(\bigotimes_i a_i)\otimes(\bigotimes_i b_i)$, choosing phases for nonnegative real inner products with $A,B$ respectively. Put $D=\|P-P_0\|$. A union bound for commuting site projections gives
$$
 D^2\le2\sum_i(1-\alpha_i+1-\beta_i+d^2c_i)
 \le4\Delta+2d^2 c . \tag{4}
$$
Here the loss in the B projection is at most $1-\beta_i+\beta_i|\langle a_i,\widetilde b_i\rangle_{\mathbb C}|^2$ and $\operatorname{Tr}(A_i^2)\le\alpha_i$, likewise for B.

For $S\subseteq\{1,\ldots,n\}$ put $P_S=(\prod_{i\in S} F_i)P_0$; $P_\emptyset=P_0$. These have mutually orthogonal row directions and mutually orthogonal column directions. For $S\ne\emptyset$, choose $i\in S$. On A, $P_S$ has site $i$ in $b_i$, and on B in $a_i$. By the probability estimates above and factorization across laboratories,
$$
 |\langle P_S,P\rangle_{\mathbb C}|\le 3 d^2 c . \tag{5}
$$
Use $W_0=TP_0$ and $V=W-W_0$. Expanding $T^2=nI+2\sum_{i<j} F_iF_j$ and applying (5) and $c_{ij}\le dc_i$ yields
$$
 \|V\|^2\le nD^2+7n^2 d^2c
 \le 4n\Delta+9n^2 d^2 c . \tag{6}
$$
In detail, each off-diagonal pair on $P-P_0$ contributes at most $c_{ij}+2(3d^2 c)$ before the factor two. These estimates hold also if a single-site density has a tied top eigenvalue; no continuity of the reference choices is used.
