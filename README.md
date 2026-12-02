# The exocentric lathe in Python

[**Read the six research deposits on dimensional phase slips**](series/README.md) · [Download the grayscale editions, original notebook and Python experiments](https://github.com/DougYouvan/exocentric-lathe/releases/tag/v1.1.0)

Python edition of Douglas C. Youvan’s *An Exocentric Derivative for Any Object*, Example 20. The supplied example starts with the original off-axis green diamond and recovers the cut profile from the overlap of a moving circular blade. It follows that profile around the spindle to produce the two four-turn models saved in the Mathematica notebook.

![Blade paths, path density, and the mixed-handed helix](Exocentric_Lathe_Preview.jpg)

[Download the 4,800-pixel gallery and geometry arrays](https://github.com/DougYouvan/exocentric-lathe/releases/download/v1.0.0/Exocentric_Lathe_High_Resolution.zip) · [Open the scalable blade paths](Exocentric_Blade_Lines.svg)

## Run on Windows

Clone this repository or download and extract its source ZIP. Open PowerShell or Terminal in the folder containing this README. With Python 3.10 or later installed, run the following commands.

```powershell
py -m pip install -r requirements.txt
py exocentric_lathe.py
```

The default run writes the images and numeric data to a folder called `renders`. On macOS or Linux, substitute `python3` for `py`. The renderer works offline after the dependencies are installed. Mathematica is unnecessary.

To make just the blade projections at 8,000 pixels with 180 blade positions visible in the line drawing, use a separate output folder.

```powershell
py exocentric_lathe.py --views blade --size 8000 --lines 180 --out blade_8000
```

For an oblique view down a mixed-handed stack, change the camera elevation. A value of 90 degrees looks straight down the spindle. The separate front view always uses a side-on camera.

```powershell
py exocentric_lathe.py --views helix --hands RLLR --azimuth 40 --elevation 65 --out oblique
```

## Read the projections

| Output | What is drawn |
| --- | --- |
| `blade_lines.png` and `blade_lines.svg` | Each line follows the circumference of the blade at one angular position. The default selects 120 evenly spaced positions from the 1,440 computed. Color follows the rotation angle. The SVG can be enlarged for print. Use `--lines 1440` to draw every position. |
| `blade_density.png` | All 1,440 circles accumulate light. Brighter regions receive more blade circumference per unit area. The curves are resampled directly on the requested pixel grid and the brightness is log-scaled for visibility. |
| `notebook_blue.png` | The notebook’s blue overlap display at its native 1,600 × 1,600 size for the supplied example. Each sampled hit contributes 0.05 blue, with display saturation at 1. The raw counts in the NPZ retain higher values. |
| `template_orbit.png` | End-on superposition of the green template’s 525 pixels at each of the 1,440 rotated positions. Point color marks rotational phase. |
| `profile_orbit.png` | End-on superposition of 360 successive rotations of the recovered cut profile. Both orbit views use the notebook’s rounded lattice points. |
| `cut_construction.png` | The red curve traces the signed support height in polar coordinates, green follows the centers of the raised blade, and cyan follows first contact. Gray rays start from the gold seed point. White marks the template at 67.75° and the spindle at the plus sign. |
| `helix_RRRR.png` and `helix_RLLR.png` | Oblique wire views of the notebook’s cross-sections. Each turn has 18 recorded sections. Fine longitudinal lines connect corresponding points for visibility. |
| `front_RRRR.png` and `front_RLLR.png` | Side-on orthographic projections. Removing depth makes intersections and handedness changes easier to inspect. |
| `surface_RRRR.png` and `surface_RLLR.png` | Shaded interpolations of the cut profile through continuous turns, sampled with 120 intervals per turn. RLLR reverses winding in the middle two turns. |
| `lathe_geometry.npz` | NumPy arrays containing the signed supports, angular positions in radians, blade centers, raw hit counts, seed, template, first-contact points, profile and original discrete 3-D stacks. |

The apparent lines of force arise from geometry. In the sparse blade view you can trace a single colored curve all the way around a circle. Near the corners of the dark opening, many such circles nearly touch; in the density view these places become bright. The color in the line drawing represents angle. Brightness in the density image represents path overlap. The program computes no charge, current or electromagnetic field.

## How the port follows the notebook

1. Apply the original RGB threshold of 0.9. Average the red pixels to locate the pivot and collect the green pixels as the template. The notebook also isolates a blue stylus mark; the subsequent support calculation uses the highest rotated green pixel.
2. Rotate the green template about the red pivot. For each angle, take its highest rounded vertical coordinate. This is a signed support height. Exocentric templates can yield negative values.
3. Add the lift to that height, locate the corresponding blade center in polar coordinates, and draw the blade circle. Both lift and blade radius default to 200 input-image pixels. The native calculation samples 1,440 positions on each of the 1,440 circles.
4. Starting at the mean position of the template after the 270° rotation, inspect 1,000 equally spaced locations along the ray to each blade center. The first occupied pixel on each ray belongs to the recovered profile. The port keeps the notebook’s image-index convention, rounding, and one-based phase selection. For other inputs the count window expands to contain the sweep.
5. Select 360 profile points. Rotate their swapped image coordinates into cross-sections at 1°, 21°, …, 341°. Each original right-handed block uses height levels 1 through 18. Each left-handed block uses 18 minus those levels, reproducing the notebook’s boundary indexing. In viewing the stacks, the display uses the notebook’s 1:1:2 box proportions. The raw data retain the original integer heights.

The shaded surface is an added visualization. It interpolates continuously through each turn and its reversal. Use the wire views or the stored stacks to inspect the exact discrete slice positions. The original GIF fixes the resolution of the mathematical template. Increasing `--size` increases the resolution of the rendered figure; `--steps` changes the simulation sampling.

## Try another shape

Make an RGB PNG or GIF with a green outline and a small solid red pivot on white. To reproduce an exocentric setup, place the red pivot outside the outline. A blue stylus mark is optional. Color values near pure red and pure green work well. The support-height operation sees only the extreme edge at each angle, so interior markings and concavities that never reach the outer support cannot determine the cut.

```powershell
py exocentric_lathe.py --input MyTemplate.png --lift 200 --radius 200 --out my_shape
```

Use `--help` for the full option list. The number of angular steps must be a multiple of 360. Start with a small `--size` for framing. Raising `--steps` increases the number of native blade samples quadratically. Some choices of shape, lift and radius do not yield a first contact on every ray. The program reports the first missing angle.

## Verification and sources

Run `py verify.py` to repeat six comparisons against fingerprints taken from the numerical arrays embedded in the published Mathematica notebook. They cover the complete blade-hit raster, first-contact mask, template orbit, cut-profile orbit, and both four-turn stacks. For the original diamond, the first decimated contact is (702, 801) on the notebook’s one-based canvas. Each four-turn model has 72 × 360 coordinate triples.

- [Example 20 on Douglas Youvan’s website](https://www.youvan.com/pseudocolor_in_pure_and_applied.html)
- [Original Mathematica notebook](https://www.youvan.com/Source_Code_Mathematica_Notebooks/20.nb)
- [Twelve-page code listing](https://www.youvan.com/Source_Code_PDF/20.pdf)
- [Original input image, published as 20.data](https://www.youvan.com/Source_Code_Mathematica_Notebooks/20.data)
