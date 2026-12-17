# What the finite-block result implies

**Equality on a larger slice.** Let $\tau$ be any mixed state on these $n$ pairs, and suppose just that $\operatorname{Tr}(T\tau)=n(1-2p)$ with (1). Then $E_F(\tau)\ge n e(p)$, with equality if and only if $\tau$ is in the convex hull of tensors of the displayed seeds with the same $r$ and freely chosen orthonormal pairs at each site. Indeed in finite dimensions the convex hull of the compact set of pure projectors with their entropies appended is compact, so a finite minimizing ensemble exists. Equality forces every positive-weight member to attain (2). Conversely every such mixture both has the required mean and realizes the lower bound. No symmetry of the state or of the ensemble is needed in this corollary.

**Consequence for a possible saving.** At fixed $d,p$ any strict saving in a finite power needs
$$
 n>\frac{10^{-14}}{d^2 r L}\qquad (L\ge1024).
$$
For example at $d=3$ and $r=e^{-512}$, (1) allows more than $10^{204}$ copies. The explicit bound is meaningful only extremely close to the separability threshold. It supplies no lower bound of $e(p)$ for the **regularized** cost at fixed $p$. The earlier sufficient condition $L\ge10^6 n+8\ln d$ implies (1): then $nd^2rL\le 10^{-6}L^2e^{-L/4}$ with $L\ge10^6$.

## Relation to previous work

The one-copy computation and the product seeds come from [Vollbrecht and Werner, Section IV C](https://arxiv.org/abs/quant-ph/0010095). A particularly relevant predecessor is [X. Wang, *Optimal One-Copy Qubit Extraction and Formation at the Isotropic and Werner Separability Thresholds*, last theorem](https://github.com/vexpaer/justsomepaper/blob/8190b53026fc71d7b5988019544ae7d6e6a8dd0f/papers/antisymmetric-ququart-exact-cost/symmetry-threshold-cost/symmetry-threshold-cost.pdf). It gives the exact leading coefficient for fixed $n$ at the separable end, including the mean constraint. We use the ideas of testing the sum of swaps and splitting at the top Schmidt product. We do not assume the claimed asymptotic as an input.

The new steps are the quantitative fourth-moment deficit for the swapped product, the stationary comparison including its extra linear term, and a lower tangent estimate about the tensor seed for the nonpolynomial part of entropy. They allow an exact interval and equality classification instead of a leading term. The proof does not transfer [Fang's isotropic-state theorem](https://arxiv.org/abs/2610.00187v2) to Werner states and does not use [Wang's antisymmetric-endpoint claim](https://github.com/vexpaer/justsomepaper/tree/antisymmetric-ququart-exact-cost-v1.10.0/papers/antisymmetric-ququart-exact-cost/all-dimensions).
