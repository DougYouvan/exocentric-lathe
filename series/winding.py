"""Draw the planar winding in grayscale of three projections of a single 4D trace.

Run: python winding.py
Requires NumPy and Matplotlib. The PNG is written alongside this script.
"""
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.colors import BoundaryNorm, ListedColormap
from matplotlib.patches import Patch
import numpy as np
from PIL import Image


def trace(t, weight):
    """Project (exp(3it), exp(2it)) by the complex linear readout (1, weight)."""
    return np.exp(3j * t) + weight * np.exp(2j * t)


def winding_grid(curve, grid):
    """Count signed crossings for each pixel center on horizontal scan lines."""
    start, end = curve[:-1], curve[1:]
    low = np.minimum(start.imag, end.imag)
    high = np.maximum(start.imag, end.imag)
    grid_counts = np.empty((grid.size, grid.size), dtype=np.int16)
    for row, y in enumerate(grid):
        active = (low <= y) & (y < high)
        a, b = start[active], end[active]
        dy = b.imag - a.imag
        cross_x = a.real + (y - a.imag) * (b.real - a.real) / dy
        changes = np.zeros(grid.size + 1, dtype=np.int16)
        np.add.at(changes, np.searchsorted(grid, cross_x), -np.sign(dy).astype(int))
        grid_counts[row] = np.cumsum(changes[:-1])
    return grid_counts


def main():
    colors = ["#FFFFFF", "#D2D2D2", "#929292", "#505050"]
    ink, accent = "#171717", "#111111"
    fig, axes = plt.subplots(1, 3, figsize=(13.8, 6.05), facecolor="white")
    fig.subplots_adjust(left=.047, right=.985, bottom=.19, top=.76, wspace=.13)
    fig.text(.048, .928, "One 4D trace, three views in the complex plane",
             color=ink, fontsize=24, fontweight="bold")
    fig.text(.049, .856, "The two rotations keep their 3:2 ratio. Each view gives the second rotation a different weight.",
             color="#404040", fontsize=13)
    cmap = ListedColormap(colors)
    norm = BoundaryNorm(np.arange(-.5, 4.5), cmap.N)
    t = np.linspace(0, 2 * np.pi, 7201)
    limit = 2.48
    size = 1200
    grid = -limit + (np.arange(size) + .5) * (2 * limit / size)
    for ax, weight, title in zip(axes, [.7, 1, 1.3],
                                 ["3 turns around the origin", "Trace crosses the origin", "2 turns around the origin"]):
        curve = trace(t, weight)
        curve[-1] = curve[0]
        counts = winding_grid(curve, grid)
        ax.imshow(counts, cmap=cmap, norm=norm, extent=(-limit, limit, -limit, limit),
                  origin="lower", interpolation="nearest")
        ax.axhline(0, lw=.45, color=ink, alpha=.25)
        ax.axvline(0, lw=.45, color=ink, alpha=.25)
        ax.plot(curve.real, curve.imag, color=ink, lw=1.02)
        p, q = trace(np.array([.255, .292]), weight)
        ax.annotate("", xy=(q.real, q.imag), xytext=(p.real, p.imag),
                    arrowprops=dict(arrowstyle="-|>", color=ink, lw=1, mutation_scale=13))
        for color, width in [("white", 4.3), (accent, 2)]:
            ax.plot(0, 0, marker="+", markersize=11, markeredgewidth=width, color=color)
        ax.set_title(rf"$\lambda={weight:.1f}$", fontsize=14, pad=8, color=ink)
        ax.set(xlim=(-limit, limit), ylim=(-limit, limit), xticks=[-2, 0, 2], yticks=[-2, 0, 2])
        ax.tick_params(labelsize=8, length=2.5, colors="#555555")
        for spine in ax.spines.values():
            spine.set_color("#C9C9C9")
        ax.text(.5, -.145, title, transform=ax.transAxes, ha="center", fontsize=12,
                color=ink, fontweight="bold")
    handles = [Patch(facecolor=c, edgecolor="#888888", linewidth=.5, label=str(i))
               for i, c in enumerate(colors)]
    fig.text(.097, .055, "Winding about each point", ha="left", va="center", color=ink, fontsize=11)
    fig.legend(handles=handles, loc="center left", bbox_to_anchor=(.29,.055),
               frameon=False, ncol=4, fontsize=11, handlelength=1.3, columnspacing=1.25)
    fig.text(.63, .055, "+", color=accent, fontsize=19, fontweight="bold", va="center")
    fig.text(.655, .055, "Origin of the complex plane", fontsize=11, color=ink, va="center")
    fig.savefig(Path(__file__).with_suffix(".png"), dpi=300, facecolor=fig.get_facecolor())
    plt.close(fig)
    image_path = Path(__file__).with_suffix(".png")
    with Image.open(image_path) as image:
        gray = image.convert("L")
    gray.save(image_path, dpi=(300, 300), optimize=True)


if __name__ == "__main__":
    main()
