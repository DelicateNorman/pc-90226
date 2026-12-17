# Entropy comparison on two scales

For $|x|\le2$ use $\psi(x)=2x^2-x^4$. For $|x|\ge 2$ set
$$
 \psi(x)=-8-24(|x|-2)-B(|x|-2)^2,\qquad B=24+\ln M^2.
$$
The two pieces match to first order. On $[-M,M]$ the function $\psi(x)+Bx^2$ is convex since the inner second derivative of $\psi$ is $4-12x^2\ge-44$. Also $g(x)\ge0$ there. Inside use $\ln y\le y-1$. Outside compare at $x=2$ the value and slope of $x^2(1-\ln x^2)$ (both higher) and use its second derivative $-2\ln x^2-4\ge-2B$ through $M$. By (7),
$$
 B\le24+\ln625+L/2<0.54L.
$$

We need the lower tangent estimate for $g$ only at
$$
 y\in\{0\}\cup\{\pm a_0 r^{j-1}:1\le j\le n\},
$$
the possible eigenvalues of the Hermitian dilation of $Z_0$. For each such $y$ and $|x|\le M$,
$$
 g(x)-g(y)-g'(y)(x-y)\ge -10^4 L r(x-y)^2 .
$$
Indeed in the inner region away from zero,
$$
 g'(x)=-2x\ln x^2-4x+4x^3,\qquad g''(x)=-2\ln x^2-8+12x^2.
$$
It is convex for $|x|\le0.1$ by continuity of $g'$ at zero and the positive second derivative elsewhere, and also on $[0.9,2]$ and its reflection. Thus $|x-y|\le1/20$ poses no issue, since $|y|\le r$ or $1-|y|\le r$. Otherwise the negative part divided by $(x-y)^2$ is at most $400g(y)+20|g'(y)|$. For $|y|\le r$ the bounds $g(y)\le Lr^2$, $|g'(y)|\le(2L+4)r$ follow by monotonicity of $-s\ln s^2$ on $[0,r]$. In the other case use $g(\pm1)=g'(\pm1)=0$ and $|g''|\le10$ between $y$ and the nearer sign.

Consequently
$$
 \mathcal B_G(Z_0,U)\ge -10^4 Lr\|U\|^2,\qquad
 \mathcal B_\Psi(Y,U)\ge-B\|U\|^2 \tag{10}
$$
whenever the endpoints have operator norms at most $M$. The second scalar comparison uses convexity of $\psi(x)+Bx^2$. For either inequality apply the scalar bound to every eigenvalue pair of the Hermitian dilations at the two endpoints, weighted by squared overlaps of orthonormal eigenvectors. The weights sum to one along each row and column. On summing, the linear term is the trace pairing with the derivative, and the sum of squared differences is $2\|U\|^2$. Divide by two. In particular the second bound works for a shifted base $Y$, even though the first one uses the special spectrum of $Z_0$.
