# 2. An Exocentric Derivative for Any Object

[Download deposit 02 with its code and figures](https://github.com/DougYouvan/exocentric-lathe/releases/download/v1.1.0/02-blade-paths.zip)

Douglas C. Youvan’s Example 20 in *Pseudocolor in Pure and Applied Mathematics* starts with the Squashed Diamond. The original input is a color-coded numerical file. Red identifies the pivot, green the 525 outline pixels, and blue a stylus mark. Keeping these channel values makes the computation reproducible. The print plates use grayscale.

## The forward calculation

At each of 1,440 angles spaced 0.25° apart, the tracer takes the highest projected template pixel. With template points $(x_j,y_j)$ relative to the pivot and round-to-nearest-even denoted by $Q$, the signed support and blade center in the notebook’s coordinate order are

$$
h(\theta)=\max_j Q(x_j\sin\theta+y_j\cos\theta),\qquad B(\theta)=Q[(h(\theta)+200)(\cos\theta,\sin\theta)].
$$

The circular blade has radius $R=200$ input pixels. For each center the code deposits 1,440 points of the form $Q[B+R(\sin\psi,\cos\psi)]$. Repeated visits increment a hit count. The original blue display maps that count $N$ to $\min(1,0.05N)$. The printable density view uses dark ink for crowded paths. Sparse blade paths resemble electromagnetic lines of force because neighboring circumferences crowd together. Each line can be followed around an entire blade circle. No charge, current or field equation enters the calculation.

Starting at the notebook seed $(-141,1)$, the program takes up to 1,000 samples along the ray to each blade center and keeps the first occupied lattice pixel. It selects 360 points for the section, then stacks 18 sections per turn for four-turn RRRR and RLLR examples. Support sampling retains extreme points and can conceal concavities. The recovered cut can differ appreciably from its template.

![Blade circles, density, first contact, and the mixed-handed surface](overview.png)

The collection includes the native overlap map, both end-on orbits, the support/contact construction, front and oblique wire views, shaded surfaces for both hand sequences, and scalable blade circles. Shaded surfaces interpolate across the discrete recorded sections. In the print construction, dashes, dots, and markers distinguish overlapping quantities. The original pseudocolor gallery records angular phase with hue and remains part of the historical record.

## Files and reproduction

[Original Mathematica notebook](20.nb) · [Original 12-page source listing](20.pdf) · [Numerical arrays](lathe_geometry.npz) · [Scalable blade circles](blade_lines.svg) · [Grayscale plate builder](print_gallery.py)

The original notebook’s SHA-256 is **1a4d3d0b33a11161af9843c05a56499a7e3418edf6be59616e56dcc73195435e**. The listing’s SHA-256 is **100f165e683048fb03884bdca80de8beaf7e12fdbfa728a36bf4cdeb84a20b0b**. Its historical pages and embedded output retain the author’s original color information. The grayscale diagrams are separate print masters.

The Python source and the RGB input accompany the downloadable deposit in the **python-port** directory. Run **python verify.py** there for six array comparisons with the Mathematica archive. The first decimated contact is (702, 801) on the notebook’s one-based canvas. To render finer blade projections, run **python exocentric_lathe.py --views blade --size 8000 --lines 180**. To rebuild the print gallery, run **python print_gallery.py PATH_TO_EXTRACTED_GALLERY --out plates**. High-resolution plates are 4,800 pixels on a side except the original 1,600-pixel notebook raster.

[Example 20 on youvan.com](https://www.youvan.com/pseudocolor_in_pure_and_applied.html) · [Illustrated web example](https://www.youvan.com/exocentric-lathe.html) · [Verified Python port and archived color gallery](https://github.com/DougYouvan/exocentric-lathe/releases/tag/v1.0.0)

[Return to the research series](README.md)
