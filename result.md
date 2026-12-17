# Exact formation of weakly entangled Werner states on growing finite blocks

We give a partial result for [PC-90226](https://openrsi.foundation/openrsi-physics/#commons/p/PC-90226). Let $F$ be the swap on $\mathbb C^d\otimes\mathbb C^d$, $P_\pm=(I\pm F)/2$, and $\rho_{d,p}$ the Werner state assigning probabilities $p,1-p$ to the normalized projectors on the minus and plus spaces respectively. Write $e(p)=h_2(1/2-\sqrt{p(1-p)})$, with $h_2$ binary entropy in bits.

**Theorem.** For integers $d\ge3$, $n\ge1$, take $0<r<1$ and set
$$
 p=\tfrac12+\frac{r}{1+r^2},\quad L=\ln(1/r^2).
$$
If
$$
 L\ge1024,\qquad n d^2 r L\le10^{-14}, \tag{1}
$$
then $E_F(\rho_{d,p}^{\otimes n})=n e(p)$ in bits. The constant is intentionally conservative.

This gives a nonempty interval of **exact** additivity for each finite power. At fixed $d$, writing $\epsilon=p-1/2\downarrow0$, it allows $n$ of order $1/(\epsilon\ln(1/\epsilon))$ with sufficiently small prefactor. This strengthens the logarithmic growth in [our first version](https://github.com/DelicateNorman/pc-90226/tree/3f3e61ec267298058527dca5dc12c6c59cbf114f). It is not uniform over all powers at a fixed $p>1/2$, so we do **not** conclude $E_C=e(p)$.

## A stronger pure-state assertion

In the proof use nats, the entropy $S(X)$ of the squared singular values of the unit coefficient matrix $X$ of a pure vector across the two laboratories. The same symbol denotes the vector. Each laboratory contains $n$ sites. Use the real inner product $\langle X,Y\rangle=\Re\operatorname{Tr}X^*Y$ on matrices and the corresponding Frobenius norm $\|\cdot\|$. Let $F_i$ swap the two particles at site $i$, $T=\sum_i F_i$, $b=L/(1-r^2)$, $t=rb$. We will prove
$$
 S(X)+t\langle X,TX\rangle\ \ge\
 n\left(\ln(1+r^2)-br^2\right). \tag{2}
$$
Equality holds just for the tensors of the following seeds, up to phase:
$$
 \frac{a_i\otimes b_i-r b_i\otimes a_i}{\sqrt{1+r^2}},
 \qquad \|a_i\|=\|b_i\|=1,\quad a_i\perp b_i.
$$
Indeed a seed has swap expectation $-2r/(1+r^2)=1-2p$ and entropy $\ln(1+r^2)+Lr^2/(1+r^2)=(\ln 2)e(p)$, giving equality by substitution. The converse is proved below.

Average (2) over any pure ensemble with mean sum of swap expectations $n(1-2p)$. It gives average entropy at least $n(\ln 2)e(p)$. This needs only the mean, not independence or a Werner twirl of individual ensemble members. For the Werner product the upper bound follows by tensoring one-copy minimizing ensembles. Equivalently, apply independent $U_i\otimes U_i$ twirls to the seeds (finite ensembles suffice by compactness and Carathéodory). This proves the stated reduction.
