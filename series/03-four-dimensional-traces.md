# 3. One point moving in two planes

[Download deposit 03 with its code and figures](https://github.com/DougYouvan/exocentric-lathe/releases/download/v1.1.0/03-four-dimensional-traces.zip)

In the workshop, the traced orbit uses two coordinates while axial feed supplies a third. Give the feed a plane in which it too can rotate. The resulting mathematical trace is

$$
\gamma(t)=(e\cos 3t,e\sin 3t,b\cos 2t,b\sin 2t)
         =(e\,e^{3it},b\,e^{2it})\in\mathbb C^2,\qquad 0\le t\le2\pi.
$$

Here $e$ and $b$ in front of the exponentials are positive radii. The point turns three times in the first plane and twice in the second. A normalized projection onto either coordinate plane is a unit circle. The mixed projection $(x/e,w/b)=(\cos3t,\sin2t)$ traces a Lissajous figure. A crossing in that drawing can represent two distinct points upstairs.

![Trefoil, three-turn and two-turn circles, and mixed Lissajous projection of a common point](projections.png)

[Watch the same point in all four views](trace.gif) · [Move the phase slider in a downloaded HTML file](phase-viewer.html) · [Reproduce the plate and animation](draw_trace.py)

## The torus and the knot

At equal unit radii the trace lies on a sphere of radius $\sqrt 2$ in $\mathbb R^4$. Divide all coordinates by $\sqrt 2$ to obtain the Clifford torus $|z_1|=|z_2|=1/\sqrt2$ in the unit three-sphere. One stereographic projection of the unscaled trace is

$$
(X,Y,Z)=\frac{(z,w,y)}{\sqrt2-x},\qquad
\left(\sqrt{X^2+Y^2}-\sqrt2\right)^2+Z^2=1 .
$$

Lowercase $x,y,z,w$ here denote real coordinates. The image is a $(3,2)$ torus trefoil. The curve itself has one parameter. Its two rotation planes, three-dimensional stereographic image, and two-dimensional planar shadows describe different aspects of that same curve. The photograph-like shading in the figure comes from a narrow tube used to show which strand passes in front.

More generally $(e^{ipt},e^{iqt})$ closes for integer $p,q$. Coprime nonzero windings give a single primitive torus curve. If their greatest common divisor exceeds one, this parametrization retraces a primitive component. Constructing a torus link with all components requires additional starting phases. An irrational frequency ratio gives a nonperiodic orbit dense on the product of the two circles. Phase gained along an open segment can be fractional.

## The operation between dimensions

Given a three-dimensional body $K$, a rotation $R_{\kappa w}$ in a specified plane, and a new coordinate $w$, a different four-dimensional experiment makes the set

$$
\mathcal L(K)=\{(R_{\kappa w}p,w):p\in K,\ 0\le w\le W\}.
$$

This adds a coordinate that records progress through the rotation. By contrast the two-plane curve above replaces straight feed with a second circular motion. Both operations retain timing information that can disappear when viewed in fewer coordinates. Deposit 5 computes a measurable consequence for a ball subjected to the dimensional lift.

[Torus knots, Wolfram MathWorld](https://mathworld.wolfram.com/TorusKnot.html) · [Clifford torus, Wolfram MathWorld](https://mathworld.wolfram.com/CliffordTorus.html)

[Return to the research series](README.md)
