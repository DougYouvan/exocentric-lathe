"""Compare the default Python result to fingerprints from the original notebook."""
from hashlib import sha256
from pathlib import Path

import numpy as np

from geometry import cut_profile, read_template, rotate_pixels, simulate, stack


def check(label, array, dtype, expected):
    digest = sha256(np.ascontiguousarray(array, dtype=dtype).tobytes()).hexdigest()
    if digest != expected:
        raise SystemExit(f"{label} differs from the archived Mathematica result: {digest}")
    print(f"Matched {label}")


def main():
    cut = simulate(read_template(Path(__file__).with_name("SquashedDiamond.gif")))
    native = np.zeros((1600, 1600), dtype=np.uint8)
    r = cut.offset
    native[799-r:800+r, 799-r:800+r] = cut.counts
    check("1,600 x 1,600 blade-hit map", native, "u1",
          "e84c8a9853625c05b0ccd9c4faf01498aa30e8a0df2e45f8a9d2a9aba4396f2b")
    native.fill(0)
    coords = cut.first + 799
    native[coords[:, 0], coords[:, 1]] = 1
    check("first-contact mask", native, "u1",
          "5a238ea0b2f56cd7166d617923f93850618a71008cc62fdfdbc0af654effdc6c")
    profile = cut_profile(cut)
    for name, pts, angles, expected in [
        ("rotating template", cut.template.xy, cut.theta,
         "9e05acdf9e0050cacc15c5b197af60994d7c7f8251ec7751f06f51d5df24a1b4"),
        ("rotating cut profile", profile[:, ::-1], np.radians(np.arange(1, 361)),
         "dfde16137283ab1fcb441d46efc1e632982da4e19625cf888891d044019209c9")]:
        check(name, np.array([rotate_pixels(pts, a) for a in angles]), "<i4", expected)
    for hands, expected in [
        ("RRRR", "b38d1cc5727daef0b4cc91635a4d6fad3b68f57d84dcaecfc608aaf48f3a3a27"),
        ("RLLR", "0a2919e1eb7d0ad6c2da4400094a65e205bcec8089d4d562ec38b5d6a8b651b4")]:
        check(hands + " stack", stack(profile, hands), "<i4", expected)


if __name__ == "__main__":
    main()
