# Controlling the nonpolynomial entropy term

The scalar $g$ in (9) is nonnegative by $\ln y\le y-1$, and vanishes at $0,\pm1$. We use it only at base points
$$
 y\ \in\ \{0\}\ \cup\ \{\pm a_0 r^{j-1}:1\le j\le n\},
$$
the eigenvalues of the Hermitian dilation of $Z_0$. For every real $x$ at any such $y$,
$$
 g(x)-g(y)-g'(y)(x-y)\ge -10^5 L^2 r(x-y)^2. \tag{10}
$$

Indeed away from zero
$$
 g'(x)=-2x\ln x^2-4x+4x^3,\qquad
 g''(x)=-2\ln x^2-8+12x^2 .
$$
The second derivative is positive on $0<|x|<0.1$ and on $|x|\ge0.9$ (increasing with $|x|$ there), with $g'$ continuous at zero. Thus if $|x-y|\le1/20$ convexity suffices, as $|y|\le r$ or $1-|y|\le nr^2$.

Otherwise the negative part divided by $(x-y)^2$ is at most $400g(y)+20|g'(y)|$. For $|y|\le r$ use that $-s\ln s^2$ increases from zero to $Lr$ on $[0,r]$, giving $g(y)\le Lr^2$, $|g'(y)|\le(2L+4)r$. For $|y|\ge1-nr^2$ use $g(\pm1)=g'(\pm1)=0$ and $|g''|\le10$ between $y$ and the nearer sign. These imply (10).

Consequently for any $U$,
$$
 \mathcal B_G(Z_0,U)\ge -10^5 L^2 r\|U\|^2 .
$$
Indeed apply (10) to every eigenvalue pair $x,y$ of the dilations of $Z_0+U,Z_0$, weighting by the squared overlaps of orthonormal eigenvectors. The weights sum to one along each row and column. On summing, the linear term is the trace pairing with the derivative, and the sum of squared differences is the squared Frobenius norm of the difference of the dilations, namely $2\|U\|^2$. Divide by two. This needs neither commutativity nor simultaneous choices of Schmidt bases.
