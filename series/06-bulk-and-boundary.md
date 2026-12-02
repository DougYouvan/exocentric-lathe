# 6. Could radial depth be written into boundary phase?

[Download deposit 06 with its code and figures](https://github.com/DougYouvan/exocentric-lathe/releases/download/v1.1.0/06-bulk-and-boundary.zip)

Gerard ’t Hooft’s holographic principle motivates describing bulk information using degrees of freedom associated with a surface. Take the spatial bulk here to be a ball and its boundary to be a two-sphere. In this toy model, inward depth plays the role of axial feed on the stagecoach lathe. The depth-dependent twist below is a proposed addition to a reference encoding. The holographic principle itself supplies neither its slip rate nor its reference axis.

## A reversible phase model

For a fixed background ball of radius $R$, write $d=R-r$. Introduce an axis, a reference phase at the boundary, and a slip rate $\kappa$ in radians per unit depth. The assumed rotation is $\delta(d)=\kappa d$. Going inward through $2\pi/|\kappa|$ adds a turn if the available radius permits it. Rotating a scalar angular pattern $e^{im\varphi}$ by $\delta$ multiplies the mode by $e^{-im\delta}$.

Take orthogonal bulk mode labels $|d,m\rangle$ (idealized distinct radial bins suffice) and a reference isometry $V_0$ on their span. The proposed encoding is

$$
V_\kappa|d,m\rangle=e^{-im\kappa d}V_0|d,m\rangle,\qquad V_\kappa^\dagger V_\kappa=I.
$$

The label $d$ belongs to the encoded state. The boundary geometry still has two spatial dimensions. The encoding preserves distinguishability and is reversible on its image. A global phase on a single mode is inaccessible. A relative phase between coherently prepared branches can affect interference against an independently fixed reference.

## A measurement and its winding

Prepare $(|d_1,m\rangle+|d_2,m\rangle)/\sqrt2$. Project the encoded result onto the original equal-phase output under $V_0$. Orthonormality gives

$$
\Delta\Phi=-m\kappa(d_2-d_1),\qquad P_+=\frac{1+\cos[m\kappa(d_2-d_1)]}{2}.
$$

![Probability fringes with zero, first and second angular modes](fringes.svg)

The $m=0$ fringe is flat. The $m=1$ signal runs from certainty to zero after half a slip turn. The $m=2$ signal cycles twice as fast. A single cosine measurement cannot identify the sign or count preceding turns. A quadrature reference and continuous tracking can retain the signed history.

Let $q=e^{i\Delta\Phi}$. A closed path in the phase plane carries

$$
W=\frac1{2\pi i}\oint\frac{dq}{q}.
$$

Fix $d_1$, take $\kappa>0$, and increase $d_2$ by $2\pi/\kappa$. The phase path closes with $W=-m$, even though the radial endpoints are different. An arbitrary open depth sweep has a phase advance that need not be an integer number of turns. The effect is a winding of the chosen relative phase.

## What would make this a physical proposal?

The preparation, depth and detector phase must have an independently fixed physical meaning. A simultaneous rephasing of states and detector is a change of convention. The outstanding questions are what physical dynamics would determine $\kappa$, which gauge-invariant or relational quantity defines depth, and which boundary observable would compare the two preparations. The toy probabilities follow from the stated encoding. They are not evidence of phase slip in gravity.

[’t Hooft, *Dimensional Reduction in Quantum Gravity*](https://arxiv.org/abs/gr-qc/9310026) · [Bousso, *The holographic principle*](https://doi.org/10.1103/RevModPhys.74.825) · [Dong, Harlow and Wall on bulk reconstruction](https://arxiv.org/abs/1601.05416) · [Angular modes, NIST](https://dlmf.nist.gov/14.30)

[Return to the research series](README.md)
