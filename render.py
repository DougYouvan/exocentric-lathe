"""High-resolution views of the exocentric lathe geometry."""
import numpy as np
from PIL import Image, ImageDraw
from matplotlib import colors
from matplotlib.backends.backend_agg import FigureCanvasAgg
from matplotlib.collections import LineCollection
from matplotlib.figure import Figure
from matplotlib.patches import Circle

from geometry import TAU, cut_profile, polar_lattice, rotate, rotate_pixels, stack

INK = "#09131f"
COOL = "#a5eafa"
PALETTE = np.array([[93, 193, 239], [96, 225, 217], [212, 235, 164],
                    [247, 185, 98], [218, 124, 125], [147, 139, 226],
                    [93, 193, 239]]) / 255


def phase_color(phase):
    knots = np.linspace(0, 1, len(PALETTE))
    return np.stack([np.interp(phase % 1, knots, channel) for channel in PALETTE.T], axis=-1)


def limits(xy, extra=0, pad=.06):
    lo = xy.reshape(-1, 2).min(axis=0) - extra
    hi = xy.reshape(-1, 2).max(axis=0) + extra
    mid = (hi + lo) / 2
    half = max(1, (hi - lo).max() / 2) * (1 + pad)
    return mid - half, mid + half


def canvas(size, bounds, reverse_y=False):
    # A fixed drawing size (inches) gives the same line weights at any DPI.
    fig = Figure(figsize=(8, 8), dpi=size / 8, facecolor=INK)
    FigureCanvasAgg(fig)
    ax = fig.add_axes((0, 0, 1, 1), frameon=False)
    lo, hi = bounds
    ax.set_xlim(lo[0], hi[0])
    ax.set_ylim((hi[1], lo[1]) if reverse_y else (lo[1], hi[1]))
    ax.set_aspect("equal")
    ax.set_axis_off()
    return fig, ax


def save(fig, path):
    fig.savefig(path, facecolor=INK, dpi=fig.dpi)
    fig.clear()


def field_lines(cut, out, size, circles):
    """A selection of true cutter circles in the notebook's image orientation."""
    xy = cut.centers[:, ::-1]
    fig, ax = canvas(size, limits(xy, cut.radius), reverse_y=True)
    indices = np.floor(np.arange(circles) * len(xy) / circles).astype(int)
    for i in indices:
        ax.add_patch(Circle(xy[i], cut.radius, fill=False,
                            edgecolor=phase_color(cut.theta[i] / TAU),
                            linewidth=.54, alpha=.94))
    fig.savefig(out / "blade_lines.svg", facecolor=INK)
    save(fig, out / "blade_lines.png")


def blade_density(cut, out, size):
    """Deposit arc length in native output pixels, then tone-map the accumulated light."""
    xy = cut.centers[:, ::-1]
    lo, hi = limits(xy, cut.radius)
    scale = (size - 1) / (hi[0] - lo[0])
    radius = scale * cut.radius
    n = max(180, int(np.ceil(TAU * radius * 1.4)))
    angles = np.arange(n) * TAU / n
    ring = radius * np.column_stack((np.cos(angles), np.sin(angles)))
    density = np.zeros((size, size), dtype=np.float32)
    for center in xy:
        uv = (center - lo) * scale + ring
        ij = np.floor(uv).astype(int)
        dx, dy = (uv - ij).T
        col, row = ij.T
        np.add.at(density, (row, col), (1 - dx) * (1 - dy))
        np.add.at(density, (row + 1, col), (1 - dx) * dy)
        np.add.at(density, (row, col + 1), dx * (1 - dy))
        np.add.at(density, (row + 1, col + 1), dx * dy)
    density *= TAU * radius / n  # each deposit represents a fraction of a pixel of arc
    # Pixel size changes the line density. Use occupied pixels for reproducible exposure.
    whites = np.percentile(density[density > .02], 99.7)
    np.log1p(density, out=density)
    density *= 255 / max(np.log1p(whites), 1e-6)
    index = np.clip(density, 0, 255).astype(np.uint8)
    palette = colors.LinearSegmentedColormap.from_list(
        "blade_density", [INK, "#143f6b", "#187da1", "#5dd6df", "#fff5ce"])
    rgb = (palette(np.linspace(0, 1, 256))[:, :3] * 255).astype(np.uint8)
    img = Image.fromarray(index)
    img.putpalette(rgb.ravel().tolist())
    img.save(out / "blade_density.png", dpi=(300, 300))


def orbit_views(cut, out, size):
    """Project each actual phase's point set onto one plane, preserving plot order."""
    inputs = [("template_orbit", cut.template.xy, cut.theta),
              ("profile_orbit", cut_profile(cut)[:, ::-1], np.radians(np.arange(1, 361)))]
    for name, points, angles in inputs:
        radius = np.linalg.norm(points, axis=1).max() * 1.06
        fig, ax = canvas(size, ([-radius]*2, [radius]*2))
        # Exact lattice points from ListPlot. Points of a phase share its color.
        all_points = np.concatenate([rotate_pixels(points, a) for a in angles])
        phases = np.repeat(phase_color(angles / TAU), len(points), axis=0)
        ax.scatter(*all_points.T, c=phases, s=.65 if name == "profile_orbit" else .5,
                   marker="o", linewidths=0)
        save(fig, out / (name + ".png"))


def native_field(cut, out):
    """The blue contribution in Image[cirdrawblue], clipped at one by Image."""
    n = max(800, cut.offset + 1)
    data = np.zeros((2 * n, 2 * n), dtype=np.uint8)
    blue = np.rint(255 * np.minimum(1, cut.counts * .05)).astype(np.uint8)
    c = n - 1
    r = cut.offset
    data[c-r:c+r+1, c-r:c+r+1] = blue
    img = Image.fromarray(data)
    img.putpalette([v for i in range(256) for v in (0, 0, i)])
    img.save(out / "notebook_blue.png")


def profile_view(cut, out, size):
    """Walk through the support height (red), raised centres (green), and first hit."""
    cs = np.column_stack((np.cos(cut.theta), np.sin(cut.theta)))
    support_xy = polar_lattice(cut.support, cs)
    first = cut.first[:, ::-1]
    centers = cut.centers[:, ::-1]
    n = len(cs)
    # Notebook overlay uses orbit at i = 271 (67.75 degrees at 1440 steps).
    template = rotate_pixels(cut.template.xy, np.radians(67.75))[:, ::-1]
    pts = np.vstack([first, centers, support_xy[:, ::-1], template, [[0, 0]]])
    fig, ax = canvas(size, limits(pts, pad=.13), reverse_y=True)
    for i in np.arange(0, n, max(1, n//36)):
        ax.plot([cut.seed[1], centers[i, 0]], [cut.seed[0], centers[i, 1]],
                color="#688096", lw=.38, alpha=.45)
    for poly, color in [(support_xy[:, ::-1], "#f18981"), (centers, "#8ad9ae"),
                        (first, "#6ce7fa")]:
        path = np.vstack((poly, poly[0]))
        ax.plot(*path.T, color=color, lw=1.12)
    ax.scatter(*template.T, s=1.8, color="white", linewidths=0)
    ax.scatter([0], [0], marker="+", color="white", s=23, linewidths=.8)
    ax.scatter(cut.seed[1], cut.seed[0], color="#ffcd83", s=10, linewidths=0)
    save(fig, out / "cut_construction.png")


def camera(points, azimuth, elevation):
    """Orthographic side or three-quarter view. Z is already in display units."""
    az, el = np.radians([azimuth, elevation])
    x, y, z = np.moveaxis(points, -1, 0)
    depth = x * np.sin(az) + y * np.cos(az)
    return np.stack((x * np.cos(az) - y * np.sin(az),
                     z * np.cos(el) - depth * np.sin(el)), axis=-1)


def helix_view(profile, seq, out, size, azimuth=27, elevation=12, front=False):
    model = stack(profile, seq).astype(float)
    # Match the notebook box aspect 1:1:2; raw z levels remain available in NPZ.
    span = max(np.ptp(model[..., 0]), np.ptp(model[..., 1]))
    model[..., 2] *= 2 * span / max(1, np.ptp(model[..., 2]))
    cross = camera(model, 0, 0) if front else camera(model, azimuth, elevation)
    fig, ax = canvas(size, limits(cross, pad=.09))
    closed = np.concatenate((cross, cross[:, :1]), axis=1)
    rgb = phase_color(np.arange(len(closed)) / 18)
    ax.add_collection(LineCollection(closed, linewidths=.88, colors=rgb, alpha=.96))
    # Periodically connect corresponding slice points to make the winding legible.
    order = np.argsort(model[:, 0, 2], kind="stable")
    tracks = cross[order, ::15].transpose(1, 0, 2)
    ax.add_collection(LineCollection(tracks, linewidths=.32, colors=COOL, alpha=.33))
    name = ("front_" if front else "helix_") + seq + ".png"
    save(fig, out / name)


def surface_view(profile, seq, out, size, azimuth=27, elevation=12):
    """Continuous interpolation of the cut for a shaded view of its helical surface."""
    base = profile[:, ::-1].astype(float)
    # Preserve corners and points; remove only adjacent duplicate raster samples.
    base = base[np.any(base != np.roll(base, 1, axis=0), axis=1)]
    if len(base) < 3:
        raise ValueError("At least three distinct contact points are needed for a surface.")
    n = 120
    turns = (np.repeat(np.arange(len(seq)), n + 1) +
             np.tile(np.linspace(0, 1, n + 1), len(seq)))
    xy = []
    for hand in seq:
        phase = np.linspace(0, TAU, n + 1) * (1 if hand == "R" else -1)
        xy.extend(rotate(base, a + np.radians(1)) for a in phase)
    xy = np.asarray(xy)
    z = turns * (2 * np.ptp(xy, axis=(0, 1)).max() / len(seq))
    mesh = np.concatenate([xy, np.broadcast_to(z[:, None, None], (*xy.shape[:2], 1))], axis=2)
    view = camera(mesh, azimuth, elevation)
    lo, hi = limits(view, pad=.10)
    pix = (view - lo) * ((size - 1) / (hi[0] - lo[0]))
    pix[..., 1] = size - 1 - pix[..., 1]
    # Neighbouring pairs within a turn create one quadrilateral per boundary segment.
    starts = np.flatnonzero(np.diff(turns) > 1e-10)
    q = np.stack((pix[starts], np.roll(pix[starts], -1, axis=1),
                  np.roll(pix[starts + 1], -1, axis=1), pix[starts+1]), axis=2)
    az, el = np.radians([azimuth, elevation])
    towards = np.array([np.sin(az)*np.cos(el), np.cos(az)*np.cos(el), np.sin(el)])
    d = mesh @ towards
    depth = (d[starts] + d[starts+1] + np.roll(d[starts], -1, axis=1) +
             np.roll(d[starts+1], -1, axis=1)) / 4
    normal = np.cross(np.roll(mesh[starts], -1, axis=1) - mesh[starts],
                      mesh[starts+1] - mesh[starts])
    normal /= np.maximum(1e-9, np.linalg.norm(normal, axis=2, keepdims=True))
    normal *= np.where((normal @ towards >= 0)[:, :, None], 1, -1)
    light = np.array([-.40, .46, .79]); light /= np.linalg.norm(light)
    halfway = light + towards; halfway /= np.linalg.norm(halfway)
    diffuse = np.maximum(0, normal @ light)
    specular = np.maximum(0, normal @ halfway) ** 22
    rgb = np.clip(np.array([28, 69, 85]) + diffuse[..., None] * [75, 138, 140] +
                  specular[..., None] * [117, 87, 55], 0, 255).astype(np.uint8)
    faces = np.rint(q).astype(int).reshape(-1, 8).tolist()
    pixels = rgb.reshape(-1, 3).tolist()
    img = Image.new("RGB", (size, size), INK)
    draw = ImageDraw.Draw(img)
    for idx in np.argsort(depth.ravel(), kind="stable"):
        draw.polygon(faces[idx], fill=tuple(pixels[idx]))
    img.save(out / ("surface_" + seq + ".png"), dpi=(300, 300))
