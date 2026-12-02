# 5. Reading the transmission backward

[Download deposit 05 with its code and figures](https://github.com/DougYouvan/exocentric-lathe/releases/download/v1.1.0/05-reading-the-wood.zip)

[Read the five-page grayscale research note](research-note.pdf) · [Reproduce the experiments](experiments.py) · [Build the note](build_note.py)

Let $K$ be a bounded regular planar section with a compact smooth boundary, $P$ its perimeter, $n(p)$ its outward normal and $J(x,y)=(-y,x)$. The sphere, helices, and wood are related here by a precise operation. Sweep copies of $K$ along a new coordinate $s$ while rotating each copy by $\phi(s)$:

$$
\mathcal S=\{(e^{i\phi(s)}p,s):p\in K,\ 0\le s\le H\},\qquad |\mathcal S|=H|K|.
$$

![Original and rotated disks and the helical solid formed by the sweep](Helical_Wood_Sweep.png)

## A flat measurement bounds a curved area

The instantaneous normal velocity per radian is $v(p)=Jp\cdot n(p)$. A small rotation sweeps out a thin strip at each point of the edge. Adding both parts of the symmetric difference yields

$$
C(K)=\lim_{\epsilon\to0}\frac{|K\triangle e^{i\epsilon}K|}{|\epsilon|}
=\int_{\partial K}|v(p)|\,d\ell .
$$

The rotation component tangent to the edge cancels from the side-area element. Thus

$$
A'_{\rm side}(s)=\int_{\partial K}\sqrt{1+\phi'(s)^2v(p)^2}\,d\ell,\qquad
q(s)=\lim_{h\to0}\frac{|K_{s+h}\triangle K_s|}{|h|}=|\phi'(s)|C(K).
$$

Averaging the convex function $\sqrt{1+x^2}$ around the boundary gives $A'_{\rm side}(s)\ge\sqrt{P^2+q(s)^2}$. This bound uses a common spindle and the area belonging to exactly one of two adjacent slices. Area and volume are unchanged by reversing the sign of a fixed slip law. Phase-sensitive readouts recover handedness.

## Disk in 3D, ball in 4D

For an $n$-dimensional section and skew-symmetric rotation generator $A$, the generalized sweep is $X(p,s)=(e^{\phi(s)A}p,s)$ in $\mathbb R^{n+1}$, with normal velocity $\langle Ap,n\rangle$. For radius $b$ and center offset $a$ from the axis, $C_{\rm disk}=4ab$ and $C_{\rm ball}=2\pi ab^2$. For constant slip put $u=|\kappa|a$. The side-measure ratios relative to straight extrusions of the same height are

$$
D(u)=\frac1{2\pi}\int_0^{2\pi}\sqrt{1+u^2\sin^2\theta}\,d\theta,\qquad
B(u)=\frac12\left(\sqrt{1+u^2}+\frac{\operatorname{arsinh}u}{u}\right).
$$

Both ratios tend to one at zero. At $a=2$, $b=1$, and $|\kappa|=1/2$, the disk gains 21.60% lateral area and the ball gains 14.78% three-dimensional side measure. The disk lower bound guarantees 18.54%. These values exclude end caps. A 384 × 384 mesh of the one-turn disk gives 1.216009 against the integral’s 1.216007.

![Comparison of the side measures of disk and ball sweeps](Side_Measure_Comparison.png)

## Which motion survives in the sculpture?

A nonzero centroid obeys $c(s)=e^{i\phi(s)}c(0)$. When the centroid vanishes, resolve the filled shape by angle at fixed spindle radius:

$$
F_m(r,s)=\frac1{2\pi}\int_0^{2\pi}{\bf1}_{K_s}(re^{i\theta})e^{im\theta}\,d\theta=e^{im\phi(s)}F_m(r,0).
$$

Let $g$ be the greatest common divisor of the active positive angular orders, counting those with nonzero coefficients over a set of radii of positive measure. Orientation is then identifiable modulo $2\pi/g$. A centered square gives $g=4$. A centered disk has no such harmonic. Starting from a known slice, the nearest-branch rule recovers an exact sequence when $|\Delta\phi|<\pi/g$ between adjacent slices. In two orthogonal rotation planes a mode $(m,n)$ sees $m\alpha+n\beta$. Two independent mode pairs can determine the two local phase rates.

| Original Mathematica stack | Mean angular step recovered within each successive block |
|---|---|
| RRRR | +19.996°, +19.996°, +19.996°, +19.996° |
| RLLR | +19.996°, −19.996°, −19.996°, +19.996° |

Each 18-slice block was ordered by axial height before taking successive arguments of its contour-point mean. Maximum within-block step error was 0.071°. The test uses the simulated, lattice-rounded contours. The note also describes a separate experiment on an actual sculpture using registered scans, held-out slices and independent surface-area measurements. Shape alone cannot distinguish two mechanisms with the same sequence of sections.

[Fourier registration in images](https://doi.org/10.1109/83.506761) · [Related overlap derivatives for translations](https://www.dlib.si/stream/URN%3ANBN%3ASI%3ADOC-U2TUZYJZ/6d4991c4-7c58-4afe-a272-64fc70a6e98b/PDF)

[Return to the research series](README.md)
