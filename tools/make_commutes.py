"""The home page's map: home-to-work flows between census tracts in LA and Orange Counties.

    python tools/make_commutes.py ~/Dropbox/projects/pkm/prototypes/ice-enforcement-chilling-effect/lodes-bg20/data

The folder holds units.parquet (2020 block groups, with a point in km) and
flows.parquet (LODES8 primary jobs, home to workplace), both written by the
build_lodes.py beside it. Block groups are summed to tracts, and each pair of
tracts with at least MIN workers is a straight line whose ink is spread over
its length, so a long commute weighs no more than a short one. Writes
static/img/fig/commutes.webp and commutes-dark.webp, one color on a
transparent ground, and static/img/og-home.png, the home page's link preview:
the map on Plan White at 1200 x 630. Needs numba, pandas, and Pillow (the general env).
"""
import sys
from pathlib import Path

import numba
import numpy as np
import pandas as pd
from PIL import Image

OUT = Path(__file__).resolve().parent.parent / "static" / "img" / "fig"
YEAR, MIN = 2024, 20
WIDTH = 1080        # px; the map shows at up to 480, so this covers 2x screens
CATALINA = "06037599"  # tracts 5990 and 5991, whose one flow would float alone at sea
COLOR = {"": (15, 59, 94), "-dark": (157, 187, 214)}  # Blueprint on white, Sky on night


@numba.njit
def ink(h, w, x, y, o, d, jobs):
    """Add each line to the grid, splitting every step among its four nearest pixels."""
    a = np.zeros((h, w))
    for k in range(len(o)):
        dx, dy = x[d[k]] - x[o[k]], y[d[k]] - y[o[k]]
        n = max(int(np.hypot(dx, dy)), 1)
        for s in range(n):
            px, py = x[o[k]] + (s + .5) / n * dx, y[o[k]] + (s + .5) / n * dy
            i, j = int(py), int(px)
            fy, fx = py - i, px - j
            c = jobs[k] / n
            a[i, j] += c * (1 - fy) * (1 - fx)
            a[i, j + 1] += c * (1 - fy) * fx
            a[i + 1, j] += c * fy * (1 - fx)
            a[i + 1, j + 1] += c * fy * fx
    return a


def main(src):
    src = Path(src).expanduser()
    u = pd.read_parquet(src / "units.parquet", columns=["geoid", "idx", "x_km", "y_km"])
    u["tract"] = u.geoid.str[:11]
    f = pd.read_parquet(src / "flows.parquet", filters=[("year", "==", YEAR)])
    tract = u.set_index("idx").tract
    f = f.assign(o=f.o.map(tract), d=f.d.map(tract)).groupby(["o", "d"], as_index=False).flows.sum()
    total = f.flows.sum()
    f = f[(f.o != f.d) & (f.flows >= MIN) & ~f.o.str.startswith(CATALINA) & ~f.d.str.startswith(CATALINA)]
    print(f"{len(f):,} tract pairs, {f.flows.sum():,.0f} of {total:,.0f} workers")

    t = u.groupby("tract")[["x_km", "y_km"]].mean().loc[sorted(set(f.o) | set(f.d))]
    code = pd.Series(range(len(t)), index=t.index)
    pad = 4
    scale = (WIDTH - 2 * pad) / np.ptp(t.x_km)
    x = ((t.x_km - t.x_km.min()) * scale + pad).to_numpy()
    y = ((t.y_km.max() - t.y_km) * scale + pad).to_numpy()
    a = ink(int(y.max()) + pad + 1, WIDTH, x, y, f.o.map(code).to_numpy(), f.d.map(code).to_numpy(),
            f.flows.to_numpy(float))
    alpha = (255 * np.sqrt(np.clip(a / np.quantile(a[a > 0], .985), 0, 1))).astype("uint8")
    for suffix, rgb in COLOR.items():
        im = np.dstack([np.full_like(alpha, c) for c in rgb] + [alpha])
        path = OUT / f"commutes{suffix}.webp"
        Image.fromarray(im, "RGBA").save(path, "WEBP", quality=80, alpha_quality=70, method=6)
        print(path, im.shape[1::-1], f"{path.stat().st_size / 1024:.0f} KB")
    m = Image.fromarray(np.dstack([np.full_like(alpha, c) for c in COLOR[""]] + [alpha]), "RGBA")
    m = m.resize((round(m.width * 590 / m.height), 590), Image.LANCZOS)
    og = Image.new("RGB", (1200, 630), (248, 249, 247))
    og.paste(m, ((1200 - m.width) // 2, 20), m)
    og.save(OUT.parent / "og-home.png", optimize=True)
    print(OUT.parent / "og-home.png", og.size)


if __name__ == "__main__":
    main(sys.argv[1])
