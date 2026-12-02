# 4. Relative phase and winding in the complex plane

[Download deposit 04 with its code and figures](https://github.com/DougYouvan/exocentric-lathe/releases/download/v1.1.0/04-complex-winding.zip)

Represent the tracer and workpiece by unit complex numbers $u=e^{i\theta_1}$ and $v=e^{i\theta_2}$. With the convention “first relative to second,” their phase ratio is $q=u/v=u\overline v$. A continuous choice of the angle of $q$ records the accumulated slip. A single reading of its principal argument loses whole turns.

For a closed piecewise smooth path $\gamma$ avoiding a probe $a$, the signed winding number is

$$
\operatorname{Ind}(\gamma,a)=\frac{1}{2\pi i}\oint_\gamma\frac{dz}{z-a}
=\frac{\Delta\arg_{\rm unwrapped}(\gamma-a)}{2\pi}.
$$

It depends on both the path and the probe. When the relative phase closes, its winding is the number of full turns gained. For a differentiable unit phase the local slip rate per unit feed is $\operatorname{Im}(q'(s)/q(s))$. For the 3:2 trace $q=e^{it}$ winds once. The 2:1 trace also has relative winding one, although its primitive torus curve is an unknot while the 3:2 curve is a trefoil.

On the unit three-sphere a complex projective coordinate for the Hopf map is $z_1/z_2$ wherever $z_2\ne0$. A corresponding sphere-valued convention is $H(z_1,z_2)=(2z_1\overline z_2,|z_1|^2-|z_2|^2)$ in $\mathbb C\times\mathbb R$. For equal radii the image lies on the equator. Common phase disappears, while relative phase remains. This construction concerns the mathematical two-orbit model.

## A projected turn moves past the origin

Keep the 4D curve fixed and instead measure the complex linear combination

$$
P_\lambda(t)=e^{3it}+\lambda e^{2it}=e^{2it}(e^{it}+\lambda),\qquad \lambda\ge0.
$$

The first factor contributes two turns. The second is a circle centered at $\lambda$, of radius one. It adds one turn around zero for $0\le\lambda<1$ and zero turns for $\lambda>1$. At $\lambda=1$, $P_1(\pi)=0$ and the index about zero is undefined. The relative transmission winding remains one throughout.

![The origin lies in regions of winding three and two on either side of the singular projection](winding.png)

The shades label winding about **each possible probe point**. At weights 0.7, 1.0 and 1.3 the fixed origin lies inside the three-turn region, on the curve, and inside the two-turn region. A small three-turn region remains visible beyond the origin in the last panel. The script counts oriented crossings of horizontal scan lines. [Render the winding map](winding.py)

## Back at the spindle

In the archived Squashed Diamond, the blade-center path winds once about the spindle. The recovered cut profile winds zero times about that same point and once about the first-contact seed. These values use the positive orientation of the sampled center and profile paths. A single blade perimeter, a cloud of its sampled hits, and a closed center path are three different geometric objects. Disk membership and perimeter-hit density are different too. At 503 of the 1,440 recorded centers the radius-200 disk strictly contains the spindle; no recorded center puts the spindle exactly on its circle.

[Winding number and the argument principle, MIT](https://ocw.mit.edu/courses/18-04-complex-variables-with-applications-spring-2018/44f1db513a6a17d655abe0b6ff7748fc_MIT18_04S18_topic11.pdf) · [Hopf’s ratio map](https://kssarkaria.org/docs/Hopf.pdf)

[Return to the research series](README.md)
