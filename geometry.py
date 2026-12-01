"""Geometry from Douglas C. Youvan's Lathe72Stack1.nb (Example 20).

Coordinates are relative to the red pivot. In the notebook a geometry pair
also serves as (row, column) when indexing an image. Keep this convention
through the cutter and first-contact stages; the stack builder swaps it.
"""
from dataclasses import dataclass
from pathlib import Path
import numpy as np
from PIL import Image

TAU = 2 * np.pi


@dataclass
class Template:
    xy: np.ndarray
    pivot_rc: np.ndarray  # one-based, as printed in the Mathematica notebook
    stylus_pixels: int


def read_template(path: Path) -> Template:
    with Image.open(path) as im:
        rgb = np.asarray(im.convert("RGB"))
    masks = []
    for i in range(3):
        masks.append((rgb[:, :, i] > 229.5) &
                     (rgb[:, :, (i + 1) % 3] < 229.5) &
                     (rgb[:, :, (i + 2) % 3] < 229.5))
    red, green, blue = masks
    if not red.any() or not green.any():
        raise ValueError("The image needs a red pivot and a green template.")
    pivot = np.rint((np.argwhere(red) + 1).mean(axis=0)).astype(int)
    xy = (np.argwhere(green) + 1 - pivot)[:, ::-1]
    return Template(xy, pivot, int(blue.sum()))


def lattice_round(raw, magnitude):
    """Recover exact half-integers lost to floating-point trigonometry before rounding."""
    nearest_half = np.rint(2 * raw) / 2
    tolerance = 8 * np.finfo(float).eps * np.maximum(1, magnitude)
    return np.rint(np.where(abs(raw - nearest_half) <= tolerance, nearest_half, raw)).astype(int)


def polar_lattice(radii, cs):
    return lattice_round(radii[:, None] * cs, abs(radii[:, None]))


def rotate(xy, angle):
    c, s = np.cos(angle), np.sin(angle)
    return xy @ np.array([[c, s], [-s, c]])


def rotate_pixels(xy, angle):
    return lattice_round(rotate(xy, angle), np.linalg.norm(xy, axis=1)[:, None])


@dataclass
class Cut:
    template: Template
    theta: np.ndarray
    support: np.ndarray
    centers: np.ndarray
    seed: np.ndarray
    first: np.ndarray
    counts: np.ndarray
    offset: int
    radius: float


def simulate(template, steps=1440, lift=200., radius=200.):
    """One support height, cutter circle and first contact per angular step."""
    if steps < 360 or steps % 360:
        raise ValueError("steps must be a positive multiple of 360.")
    if not np.isfinite([lift, radius]).all() or radius <= 0:
        raise ValueError("Use a finite lift and a positive finite blade radius.")
    theta = TAU * np.arange(1, steps + 1) / steps
    cs = np.column_stack((np.cos(theta), np.sin(theta)))
    # Highest row of the rotated green outline. Rounding commutes with max.
    support = np.empty(steps, dtype=int)
    extent = np.linalg.norm(template.xy, axis=1).max()
    for i, (c, s) in enumerate(cs):
        support[i] = lattice_round(np.max(template.xy[:, 0] * s + template.xy[:, 1] * c), extent)
    centers = polar_lattice(support + lift, cs)
    seed = np.rint(rotate_pixels(template.xy, 1.5 * np.pi).mean(axis=0)).astype(int)

    # Index on a padded local grid instead of clipping to the old 1600-square canvas.
    offset = int(np.ceil(max(abs(centers).max() + radius, abs(seed).max()))) + 2
    side = 2 * offset + 1
    counts = np.zeros((side, side), dtype=np.uint32)
    # The notebook's cutter points are (sin, cos). Round after translation
    # to preserve tie-to-even rounding, including with custom blade radii.
    ring = radius * cs[:, ::-1]
    for center in centers:
        xy = np.rint(ring + center).astype(int) + offset
        np.add.at(counts, (xy[:, 0], xy[:, 1]), 1)

    # Search the union of sampled blade circumferences along each ray.
    # Work in the notebook's pixel lattice, independently of export resolution.
    w = np.arange(1, 1001)[:, None]
    first = np.empty_like(centers)
    for i, center in enumerate(centers):
        ray = np.rint(((1000 - w) * seed + w * center) / 1000).astype(int)
        rc = ray + offset
        hits = np.flatnonzero(counts[rc[:, 0], rc[:, 1]])
        if not len(hits):
            raise ValueError(f"No first contact at {np.degrees(theta[i]):g} degrees. "
                             "Check the template, lift and blade radius.")
        first[i] = ray[hits[0]]
    return Cut(template, theta, support, centers, seed, first, counts, offset, radius)


def cut_profile(cut):
    stride = len(cut.theta) // 360
    return cut.first[stride - 1::stride]


def stack(profile, sequence="RRRR"):
    """Original 18 slices/turn at 1,21,...,341 degrees and 360 points/slice."""
    if not sequence or set(sequence) - set("RL"):
        raise ValueError("Hand sequence must contain only R and L.")
    slices = np.array([rotate_pixels(profile[:, ::-1], np.radians(a))
                       for a in range(1, 360, 20)])
    z = np.arange(1, 19)
    blocks = []
    for turn, hand in enumerate(sequence):
        levels = turn * 18 + (z if hand == "R" else 18 - z)
        heights = np.broadcast_to(levels[:, None], slices.shape[:2])
        blocks.append(np.dstack((slices, heights)))
    return np.concatenate(blocks)
