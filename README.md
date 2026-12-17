# PC-90226 · Exact Werner formation near the separable boundary

[Eleven-page proof](proof.pdf) · [Statement](result.md) · [Other work and limitations](scope.md) · [Research log](log.md)

Does preparing many copies of a mixed Werner state together save Bell pairs? We give an explicit region in which no finite-block saving occurs. Write $p=1/2+r/(1+r^2)$, $0<r<1$. For $d\ge3$ we propose the exact identity
$$
 E_F(\rho_{d,p}^{\otimes n})=n h_2(1/2-\sqrt{p(1-p)})
 \quad\text{if}\quad L=\ln(1/r^2)\ge1024,\quad nd^2 rL\le10^{-14}.
$$
This revision of [#2470](https://github.com/OpenRSI-Foundation/physics-commons/issues/2470) strengthens the [first version](https://github.com/DelicateNorman/pc-90226/tree/3f3e61ec267298058527dca5dc12c6c59cbf114f). At fixed $d$ the permitted count now grows like $1/(rL)$ instead of $L$ as $r$ decreases to zero. The regime still lies extremely close to the separable boundary and stops at finite $n$ for any fixed entangled state. The unrestricted [Physics Commons question](https://openrsi.foundation/openrsi-physics/#commons/p/PC-90226) remains open in these materials.

The pure-state bound uses only the sum of the swap expectations. It gives the same lower bound on an entire affine slice of mixed states and characterizes equality by a convex hull. It builds on the one-copy seeds of Vollbrecht and Werner and the fixed-power threshold analysis of Ximing Wang, with precise links and differences in [scope.md](scope.md).

### Reading the proof

1. [Two-factor overlaps](swap.md), [orthogonal comparison](orthogonal.md) and [choice of axes and repeated swaps](reference.md). Alice or Bob may have internal entanglement between sites.
2. [Normalization](scale.md), [stationarity including a correction term](functional.md) and [entropy remainder](remainder.md).
3. [Change of the base product](compare.md), [signed estimates](collect.md) and [strict comparison](finish.md). Entropies in the supporting inequality use natural logarithms; the statement about formation is in bits.

### Reproduction

Python 3.12.3 with SymPy 1.14.0, NumPy 2.5.5 and python-flint 0.9.0. Run in this directory with assertions enabled.

~~~text
python3 -B words.py
python3 -B polar.py
python3 -B certify.py
python3 -B slack.py
python3 -B tiny.py
python3 -B geometry.py
~~~

* [words.py](words.py) uses Gaussian-integer vectors and physical-site permutations to check swap identities and inequalities, including a reversed-filter control. No normalization via floating point is used.
* [polar.py](polar.py) tests the Schmidt term estimates, subspace extensions and polar factors by SVD and Gram matrix square roots. Four rank-deficient linear algebra probes are separate from the physical swaps.
* [certify.py](certify.py) checks scalar budgets using nonnegative Laurent terms, $nd^2rL\le10^{-14}$ and $L\ge1024$. It also checks the slope and value identities by rational functions. This is not a checker for general pure states.
* [slack.py](slack.py) checks an alternate endgame directly from (11) by three exact principal minors, tests excessive curvature and error constants, and verifies the example count by interval arithmetic. See [details](slack.md).
* [tiny.py](tiny.py) uses Arb at 252 and 368 bits with log1p to compare gaps divided by r², including inside (1). The internal-pair test uses two orthogonal local alphabets, so the three matrix summands are orthogonal on both sides. The spectrum calculation is separate from the Taylor proof.
* [geometry.py](geometry.py) checks random complex matrices, tied eigenvalues, axes and the correction term at moderate radius by direct SVD and finite differences. These tests are floating-point diagnostics outside the theorem's interval.

[Recorded results](check_output.txt). [Revised calculations and attempts](trace/revision.jsonl) and [revision drafts](trace/revision-drafts.jsonl) complement the [original tool excerpts](trace/actions.jsonl) and [original draft excerpts](trace/drafts.jsonl). Action descriptions are reconstructed, lines shortened and UTC times taken from the call returning each result, including polls. Drafts use selected public lines from timestamped tool inputs. These are redacted excerpts, not a full transcript. [render.py](render.py) builds the PDF with Pandoc and LaTeX including newtx, sourcesanspro, titlesec and fancyhdr.

Xinglang Zhang (Independent Researcher) and Zhiqing Cui (HKUST), equal contributions (50% each): supervision and computing resources. OpenAI Codex (gpt-6.3-astra xhigh) performed literature screening, mathematical analysis, coding, checks and drafting. Original text and data CC BY 4.0; original code Apache-2.0.
