# A stationary comparison in the Schmidt remainder

Let $h(x)=-x\ln x$ with $h(0)=0$. For a function $f$ of matrices write
$$
 \mathcal B_f(Z_0,U)= f(Z_0+U)-f(Z_0)-df(Z_0)[U].
$$
Use real derivatives throughout. Define
$$
 \begin{aligned}
 \Psi(Z)&=\sum_i \psi(\sigma_i(Z)),\quad G(Z)=\sum_i g(\sigma_i(Z)),\\
 g(x)&=x^2(1-\ln x^2)-\psi(x),\quad g(0)=0,\\
 C(Z)&=r^{-2}h(1-r^2\|Z\|^2)-\|Z\|^2.
 \end{aligned}
$$
Here $\sigma_i$ are singular values. We use an even $C^1$ function $\psi$, specified below, which equals $2x^2-x^4$ for $|x|\le2$. For $\|Z\|\le M$ define $a=a(Z)$ as above. Consider the following function on that ball, **without imposing any orthogonality**:
$$
 \begin{aligned}
 J(P,Z)&=L\|Z\|^2+\Psi(Z)+G(Z)+ C(Z)+t\langle Z,TZ\rangle\\
 &\quad + (b/r)a^2 c + 2b a\langle TP,Z\rangle+2nt a_0\langle P,Z\rangle .
 \end{aligned} \tag{9}
$$
On the actual Schmidt data the last term vanishes and this is the left side of (2) divided by $r^2$. Indeed the entropy splits as $h(a^2)+\sum_i h(r^2\sigma_i(Z)^2)$. The same holds for $P_0,Z_0$. We will compare the two values of (9); no entropy interpretation is required at arbitrary points of the ball.

## Why the last term is present

We claim $d_Z J(P_0,Z_0)=0$ on the full matrix space. Work first in the variables $a,Y=rZ$, keeping them independent. For $P=P_0$ the unscaled expression is
$$
 h(a^2)+\sum_i h(\sigma_i(Y)^2)+
 t\langle aP_0+Y,T(aP_0+Y)\rangle+
 2nt r a_0\langle P_0,Y\rangle .
$$
The entropy sum is differentiable even with zero singular values, since $x\mapsto h(x^2)$ is $C^1$ and even. One can use the Hermitian dilation with off-diagonal blocks $Y,Y^*$ and half its trace functional; the trace derivative is the trace pairing with the scalar derivative, by polynomial approximation of that derivative on a compact interval.

At the seed, the coefficient of $TX_0$ on $P_S$ for $|S|=j$ is
$$
 -[(n-j)r+j/r]\,a_0(-r)^j.
$$
In half the $Y$-gradient, on the nonempty terms, the entropy multiplier $jL-\ln a_0^2-1$ combines with $-t[(n-j)r+j/r]$ to give
$\lambda=-\ln a_0^2-1-ntr$, independent of $j$, since $t(1/r-r)=L$. The $P_0$ component of $tTX_0$ is $-ntr a_0$ and is canceled by the correction. There are no other components by the orthogonality on each side. Half the $a$-derivative is $\lambda a_0$. Thus the gradient is normal to $a^2+\|Y\|^2=1$. Restricting to $a(Z)$ proves stationarity.
