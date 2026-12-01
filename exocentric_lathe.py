"""Render Douglas C. Youvan's exocentric lathe. Run with --help for options."""
import argparse
from pathlib import Path

import numpy as np

from geometry import cut_profile, read_template, simulate, stack
from render import blade_density, field_lines, helix_view, native_field, orbit_views, profile_view, surface_view


def main():
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.ArgumentDefaultsHelpFormatter)
    parser.add_argument("--input", type=Path, default=Path(__file__).with_name("SquashedDiamond.gif"),
                        help="RGB image containing a green profile and a red pivot")
    parser.add_argument("--out", type=Path, default=Path("renders"), help="output folder")
    parser.add_argument("--size", type=int, default=4800, help="side of square PNGs in pixels")
    parser.add_argument("--views", nargs="+", choices=["blade", "orbits", "helix", "construction", "all"],
                        default=["all"], help="views to render")
    parser.add_argument("--hands", nargs="+", default=["RRRR", "RLLR"],
                        help="turn sequences; R means right and L means left")
    parser.add_argument("--steps", type=int, default=1440,
                        help="rotation positions and points per native cutter circle; a multiple of 360")
    parser.add_argument("--lines", type=int, default=120, help="evenly spaced circles on the line-art plate")
    parser.add_argument("--radius", type=float, default=200, help="cutter radius in input pixels")
    parser.add_argument("--lift", type=float, default=200, help="signed radial blade offset in input pixels")
    parser.add_argument("--azimuth", type=float, default=27, help="camera angle around the stack in degrees")
    parser.add_argument("--elevation", type=float, default=12, help="camera elevation; 90 is end-on")
    args = parser.parse_args()
    if not np.isfinite([args.azimuth, args.elevation]).all():
        parser.error("camera angles must be finite")
    hands = list(dict.fromkeys(h.upper() for h in args.hands))
    if any(not h or set(h) - set("RL") for h in hands):
        parser.error("hand sequences must contain only R and L")
    if args.size < 256 or not 1 <= args.lines <= args.steps:
        parser.error("size must be at least 256 and lines must be between 1 and steps")
    if args.steps < 360 or args.steps % 360:
        parser.error("steps must be a positive multiple of 360")
    try:
        cut = simulate(read_template(args.input), args.steps, args.lift, args.radius)
    except (OSError, ValueError) as error:
        parser.exit(2, f"Input or geometry error: {error}\n")
    profile = cut_profile(cut)
    out = args.out
    out.mkdir(parents=True, exist_ok=True)
    models = {f"stack_{h}": stack(profile, h) for h in hands}
    np.savez_compressed(out / "lathe_geometry.npz", theta_rad=cut.theta, support=cut.support,
                        blade_centers=cut.centers, first_contacts=cut.first, profile=profile,
                        native_hit_counts=cut.counts, counts_origin=cut.offset, seed=cut.seed,
                        pivot_rc=cut.template.pivot_rc, template_xy=cut.template.xy,
                        radius=args.radius, lift=args.lift, **models)
    selected = set(args.views)
    if "all" in selected:
        selected = {"blade", "orbits", "helix", "construction"}
    if "blade" in selected:
        print("Rendering the blade-circle family and all-path density ...", flush=True)
        field_lines(cut, out, args.size, args.lines)
        blade_density(cut, out, args.size)
        native_field(cut, out)
    if "orbits" in selected:
        print("Projecting the template and cut-profile orbits ...", flush=True)
        orbit_views(cut, out, args.size)
    if "construction" in selected:
        profile_view(cut, out, args.size)
    if "helix" in selected:
        for hand in hands:
            print(f"Rendering {hand} helix and front view ...", flush=True)
            helix_view(profile, hand, out, args.size, args.azimuth, args.elevation)
            helix_view(profile, hand, out, args.size, front=True)
            surface_view(profile, hand, out, args.size, args.azimuth, args.elevation)
    print(f"Saved to {out.resolve()}")


if __name__ == "__main__":
    main()
