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
 \le4\Delta+2d^2 c . \tag{5}
$$
Here the loss in the B projection is at most $1-\beta_i+\beta_i|\langle a_i,\widetilde b_i\rangle_{\mathbb C}|^2$ and $\operatorname{Tr}(A_i^2)\le\alpha_i$, likewise for B.

For $S\subseteq\{1,\ldots,n\}$ put $P_S=F_SP_0$; $P_\emptyset=P_0$. These have mutually orthogonal row directions and mutually orthogonal column directions. For $S\ne\emptyset$, choose $i\in S$. On A, $P_S$ has site $i$ in $b_i$, and on B in $a_i$. By the probability estimates above and factorization across laboratories,
$$
 |\langle P_S,P\rangle_{\mathbb C}|\le 3 d^2\min_{i\in S} c_i.
$$

## Repeated swaps

Put $Q=P-P_0$, $W_0=TP_0$, $V=TQ$ and $H=\Delta+d^2c$. Then
$$
\begin{aligned}
 |\langle Q,TQ\rangle|&\le7d^2c,\qquad
 \|V\|^2\le nD^2+7nd^2 c\le11n H,\\
 \langle Q,T^3 Q\rangle&\ge-6n^2d^2 c,\qquad
 \|T^2 Q\|^2\le3n^2D^2+7n^3d^3 c .
\end{aligned} \tag{6}
$$
Indeed in $T^k$ each ordered tuple reduces by parity to $F_S$. For $S\ne\emptyset$, $\langle Q,F_S Q\rangle$ is between $-6d^2\min_{i\in S}c_i$ and $(d^{|S|-1}+6d^2)\min_{i\in S}c_i$. By symmetry the sum of the minima is at most $n^k c/n$: replace the minimum by the mean over $S$ and use equal total weight on each site. Empty sets contribute $D^2$ each and arise $0,n,0,3n^2-2n$ times respectively for $k=1,2,3,4$. This proves all four bounds, with $D^2\le4H$ by (5).
