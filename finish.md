# Strict comparison and equality

Write $\widehat V=\widehat W-W_0$, so $\|\widehat V\|^2\le2\|V\|^2+2K\le70nH$ by (4), (6). The matrices $W_0,\widehat W$ have operator norms at most one. Along the segment from $-W_0$ to $-\widehat W$ and its translate by $R=Z_0+W_0$ the operator norms are below two. There $\Psi$ is just
$$
 \Phi(Z)=2\|Z\|^2-\operatorname{Tr}[(ZZ^*)^2].
$$

Its gradient is $4Z-4ZZ^* Z$, and the Hessians at $X,Y$ differ in induced Frobenius norm by at most
$$
 12(\|X\|_{\rm op}+\|Y\|_{\rm op})\|X-Y\|_{\rm op}.
$$
Expand the three derivative terms of the cubic, bounding both multipliers of the test direction or its adjoint by operator norms. In particular the Hessian change under the translation is at most $48r$.

Since $W_0$ has $n$ unit singular values and the rest zero, $\nabla\Phi(-W_0)=0$. The singular values of $\widehat W$ give
$$
 \Phi(-\widehat W)-\Phi(-W_0)=\Delta,\qquad
 \|\nabla\Phi(-\widehat W)\|^2=16\sum s^2(1-s^2)^2\le16\Delta .
$$

Integrating the Hessian difference on the two segments gives, at $Y=Z_0-\widehat V$,
$$
 \begin{aligned}
 \mathcal B_\Psi(Z_0,-\widehat V)&\ge\Delta-24r\|\widehat V\|^2,\\
 \|\nabla\Psi(Y)-\nabla\Psi(Z_0)\|&\le4\sqrt\Delta+48r\|\widehat V\|.
 \end{aligned}
$$
Change the increment from $-\widehat V$ to $U$, a further step $J_1=E+\widehat W-W$. By (10) at $Y$ and Young's inequality,
$$
 \mathcal B_\Psi(Z_0,U)
 \ge \Delta-24r\|\widehat V\|^2
 -\frac{2.5}{L}(32\Delta+4608 r^2\|\widehat V\|^2)-0.64 L\|J_1\|^2.
$$

Use $80/L<0.08$, $24r+11520r^2/L\le40r$ and
$\|J_1\|^2\le1.25\|E\|^2+5K$. The costs $40r\|\widehat V\|^2$ and $3.2LK$ are at most $2800\omega H$ and $77\omega D_c$ respectively. Therefore (12) gives
$$
 \mathcal D\ge0.4(L/r)c+0.1L\|E\|^2+0.9\Delta .
$$
But $\mathcal D\le0$ for any competitor under consideration. Thus $c=\Delta=0$, so $D=0$ by (5); then $E=0$ gives $Z=Z_0$. This proves (2) and all the equality assertions.
