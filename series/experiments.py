"""Reproduce the Helical Wood research note figures and checks.

Requires Python 3.10+, NumPy 1.24+ and Matplotlib 3.7+.
Run: python experiments.py --out figures
For the archival check add: --archive path/to/lathe_geometry.npz
Use the unmodified v1.0.0 gallery from github.com/DougYouvan/exocentric-lathe.
"""
import argparse
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.colors import LightSource, to_rgba
from mpl_toolkits.mplot3d.art3d import Poly3DCollection
from matplotlib.patches import Circle
import numpy as np
from PIL import Image

TEAL, RUST, INK = "#343434", "#808080", "#202020"
TAU = 2 * np.pi


def area_ratios(u):
    """Side measure divided by its untwisted value for a disk and a ball."""
    t = TAU * np.arange(2048) / 2048
    disk = np.sqrt(1 + (np.asarray(u)[..., None] * np.sin(t)) ** 2).mean(axis=-1)
    u = np.asarray(u, dtype=float)
    term = np.divide(np.arcsinh(u), u, out=np.ones_like(u), where=u != 0)
    return disk, (np.hypot(1, u) + term) / 2


def disk_difference(a, b, angle):
    distance = 2 * a * abs(np.sin(angle / 2))
    x = min(distance / (2 * b), 1)
    return 4 * b**2 * (np.arcsin(x) + x * np.sqrt(1 - x*x))


def numerical_side(a, b, k, h, n):
    """Triangulate the swept disk boundary, including the circular seam."""
    t = TAU * np.arange(n) / n
    s = np.linspace(0, h, n + 1)
    xy = (a + b * np.exp(1j*t)) * np.exp(1j*k*s[:, None])
    points = np.stack((xy.real, xy.imag, np.broadcast_to(s[:, None], xy.shape)), axis=-1)
    edges = np.roll(points, -1, axis=1)
    p, q, r, v = points[:-1], edges[:-1], edges[1:], points[1:]
    cross1 = np.cross(q-p, r-p)
    cross2 = np.cross(r-p, v-p)
    return (np.linalg.norm(cross1, axis=-1) + np.linalg.norm(cross2, axis=-1)).sum() / 2


def sweep_plate(target):
    a, b, k = 2., 1., .5
    fig = plt.figure(figsize=(11.4, 4.1), facecolor="white")
    left = fig.add_axes([.015, .05, .365, .87])
    right = fig.add_axes([.37, -.035, .63, 1.04], projection="3d")
    alpha = np.pi / 6
    for angle, color in [(0, RUST), (alpha, TEAL)]:
        center = a * np.exp(1j * angle)
        left.plot([0, center.real], [0, center.imag], color=color, lw=1, ls="--")
        left.add_patch(Circle((center.real, center.imag), b, fc=color, ec="none", alpha=.16))
        left.add_patch(Circle((center.real, center.imag), b, fc="none", ec=color, lw=2, ls="--" if angle == 0 else "-"))
        left.plot(center.real, center.imag, ".", color=color, ms=8)
    left.scatter(0, 0, color=INK, marker="+", s=85, linewidths=1.9)
    left.text(-.1, -.27, "spindle", ha="center", color=INK, fontsize=12)
    left.text(2.02, -1.32, "two slices, 30° apart", ha="center", fontsize=12, color=INK)
    left.set(xlim=(-.72, 3.45), ylim=(-1.52, 2.5), aspect="equal")
    left.set_axis_off()
    t = np.linspace(0, TAU, 85)
    s = np.linspace(0, TAU / k, 155)
    xy = (a + b * np.exp(1j*t)) * np.exp(1j*k*s[:, None])
    height = np.broadcast_to(s[:, None], xy.shape)
    # The axial direction is horizontal. The displayed cross-sections remain parallel.
    right.plot([-0.4,s[-1]+.4], [0,0], [0,0], "--", lw=1.15, color="#666666")
    color = np.tile(to_rgba("#B6B6B6"), (len(s)-1, len(t)-1, 1))
    color[::13] = to_rgba("#888888")
    right.plot_surface(height, xy.real, xy.imag, rstride=1, cstride=1,
                       facecolors=color, edgecolor="none", linewidth=0, antialiased=False,
                       lightsource=LightSource(azdeg=310, altdeg=43))
    for z in [0,s[-1]]:
        e = (a + b*np.exp(1j*t))*np.exp(1j*k*z)
        ring = np.column_stack((np.full_like(t,z), e.real, e.imag))
        right.add_collection3d(Poly3DCollection([ring], facecolor="#DDDDDD",
                                                edgecolor="#656565", linewidth=.45))
    right.view_init(elev=23, azim=-61)
    right.set_proj_type("ortho")
    right.set_box_aspect((s[-1], 6, 6), zoom=1.08)
    right.set(xlim=(0,s[-1]), ylim=(-3.1,3.1), zlim=(-3.1,3.1))
    right.set_axis_off()
    fig.savefig(target, dpi=320, facecolor="white")
    plt.close(fig)


def comparison_plot(path):
    u = np.linspace(0, 2, 151)
    disk, ball = area_ratios(u)
    fig, ax = plt.subplots(figsize=(7.6, 2.8))
    ax.plot(u, (disk-1)*100, color=RUST, lw=2.5, label="disk swept through 3D")
    ax.plot(u, (ball-1)*100, color=TEAL, lw=2.5, ls="--", label="ball swept through 4D")
    for result, color in zip(area_ratios(1),[RUST,TEAL]):
        ax.scatter(1, (result-1)*100, s=22, zorder=4, color=color)
    ax.set(xlabel="offset × slip rate,  |κ|a", ylabel="side measure gained (%)", xlim=(0,2), ylim=(0,72))
    ax.grid(axis="y", alpha=.22)
    ax.spines[["top","right"]].set_visible(False)
    ax.legend(loc="upper left", frameon=False)
    fig.tight_layout()
    fig.savefig(path, dpi=260)
    plt.close(fig)


def check_archive(path):
    with np.load(path, allow_pickle=False) as source:
        for hands in ["RRRR","RLLR"]:
            stack = source["stack_" + hands]
            if stack.shape != (72,360,3):
                raise ValueError("Expected the 72 × 360 × 3 v1.0.0 stack")
            means, errors = [], []
            for block in np.array_split(stack, 4):
                ordered = block[np.argsort(block[:,0,2])]
                xy = ordered[:,:,:2].mean(axis=1)
                center = xy[:,0] + 1j * xy[:,1]
                if np.min(np.abs(center)) < 1e-8:
                    raise ValueError("The point centroid cannot resolve a phase here")
                steps = np.rad2deg(np.angle(center[1:]*center[:-1].conj()))
                means.append(steps.mean())
                errors.extend(abs(abs(steps) - 20))
            recovered = "".join("R" if step > 0 else "L" for step in means)
            print(f"Archived {hands}: recovered {recovered}; means {np.round(means,5)} deg;"
                  f" maximum within-block step error {max(errors):.5f} deg")
            assert recovered == hands


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--out", type=Path, default=Path("figures"))
    parser.add_argument("--archive", type=Path)
    args = parser.parse_args()
    a, b, k, h = 2., 1., .5, 4*np.pi
    disk, ball = area_ratios(a * k)
    bound = np.hypot(1, k * (4*a*b)/(TAU*b))
    mesh = numerical_side(a,b,k,h,384)/(TAU*b*h)
    finite = disk_difference(a,b,.001)/.001
    print(f"Side ratios: bound {bound:.8f}, disk {disk:.8f}, ball {ball:.8f}, disk mesh {mesh:.8f}")
    print(f"Area change per radian: equal-disk overlap {finite:.8f}, limiting value {4*a*b:.8f}")
    assert bound <= disk and abs(mesh-disk) < 2e-4 and abs(finite-4*a*b) < 1e-5
    # Independently integrate the ball result over the normal's direction cosine.
    nodes, weights = np.polynomial.legendre.leggauss(32)
    assert np.isclose(np.dot(weights, np.hypot(1, a*k*nodes))/2, ball)
    args.out.mkdir(parents=True, exist_ok=True)
    sweep_plate(args.out/"Helical_Wood_Sweep.png")
    comparison_plot(args.out/"Side_Measure_Comparison.png")
    for name in ["Helical_Wood_Sweep.png", "Side_Measure_Comparison.png"]:
        path = args.out / name
        with Image.open(path) as image:
            gray = image.convert("L")
            dpi = image.info["dpi"]
        gray.save(path, dpi=dpi, optimize=True)
    if args.archive:
        check_archive(args.archive)


if __name__ == "__main__":
    main()
