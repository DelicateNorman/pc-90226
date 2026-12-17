# Localizing any competitor

Assume (1). Throughout we have
$$
 L\le b\le 2L,\qquad
 \omega:=nd^2rL\le10^{-14},\quad n\le1/r,\quad L\ge1024. \tag{7}
$$
Only the last three bounds and $r=e^{-L/2}$ are needed to check the numerical slack.

Suppose $X$ has value in (2) no larger than the right side, which is negative. Let $a^2=1-u$ be its largest squared Schmidt coefficient. Write
$$
 X=aP+rZ,\qquad a=\sqrt{1-r^2\|Z\|^2},\qquad
 \sqrt u=r\|Z\|.
$$
Here $P$ is its top unit Schmidt product and $Z$ is orthogonal on both sides. Use $c,\Delta,W$ as above for this $P$.

Since $S(X)\ge-\ln(1-u)\ge u$ and $\|T\|_{\rm op}\le n$ on vectors, $u\le nt\le 2\omega$. The case $u=0$ is impossible since $c\ge0$. Using $a^2\ge1/2$ and the swap norm bound,
$$
\begin{aligned}
 u\ln(1/u)&\le S(X)\le t(2\sqrt u\,\|W\|+nu-a^2c)\\
 &\le t\,[2\sqrt{nu}+n(1+2d)u] .
\end{aligned} \tag{8}
$$
Indeed $\|W\|\le\sqrt n+\sqrt{ndc}$ and $2\sqrt{undc}-c/2\le2und$. Because $\ln(1/u)-nt(1+2d)\ge1$, we first get $u\le4nt^2\le16L^2e^{-L/2}\le e^{-L/3}$. For the last inequality use $2\ln L+\ln 16\le L/6$ at 1024 and compare derivatives.

Returning to (8), $\ln(1/u)-nt(1+2d)\ge L/4$, so $\sqrt u\le16r\sqrt n$. We work on the ball of radius $M=25\sqrt n$ for $Z$. In particular
$$
 a(Z)^2\ge 1-r^2M^2\ge1/2 .
$$

Build the tensor seed on the reference axes:
$$
 X_0=a_0\sum_S(-r)^{|S|}P_S=a_0P_0+rZ_0,\qquad a_0=(1+r^2)^{-n/2}.
$$
Then $\|Z_0\|\le\sqrt n$ since $1-a_0^2\le nr^2$. Put $R=Z_0+W_0$. A useful gain is
$$
 \|R\|_{\rm op}\le r
$$
in **matrix** operator norm: the singleton coefficients are $1-a_0\le nr^2\le r$, all remaining coefficients have magnitude at most $r$, and the $P_S$ have mutually orthogonal directions on each side. No sum of the errors over all subsets is needed in this norm.
