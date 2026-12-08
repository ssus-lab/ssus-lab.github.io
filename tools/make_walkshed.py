"""The home page's figure: one mile on foot, beside one mile as the crow flies.

    ~/miniforge3/envs/netweave/bin/python tools/make_walkshed.py

Downloads the walkable streets around one intersection in San Clemente,
California, from OpenStreetMap (cached in tools/.cache/), finds everything
within a mile of it on the network with pandarm, and draws the walkshed with
geosnap's isochrone, a concave hull of the reachable street segments. Writes
static/img/fig/network-walkshed.webp and -dark.webp, and prints the two areas.
Needs pandarm, geosnap, and osmnx.
"""
import io
import os
import sys
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import geopandas as gpd
import matplotlib.pyplot as plt
import osmnx as ox
import pandarm
from geosnap.analyze import isochrones_from_id
from PIL import Image
from shapely.geometry import Point

BRAND = Path(os.environ.get("SSUS_BRAND", "~/Dropbox/projects/ssus-lab-brand")).expanduser()
sys.path.insert(0, str(BRAND / "matplotlib"))
import ssus_style  # noqa: E402

ROOT = Path(__file__).resolve().parent.parent
MILE = 1609.34
LONLAT = (-117.6009878, 33.4398803)   # OpenStreetMap node 1985327805, the example in geosnap's isochrone guide
STREET = {"light": "#C9D1D6", "dark": "#34424D"}


def main():
    ox.settings.cache_folder = ROOT / "tools" / ".cache" / "osmnx"
    lon, lat = LONLAT
    center = gpd.GeoSeries([Point(lon, lat)], crs=4326).to_crs(32611)
    area = gpd.GeoDataFrame(geometry=center.buffer(2.4 * MILE)).to_crs(4326)
    net = pandarm.Network.from_gdf(area, network_type="walk", twoway=True)
    origin = net.get_node_ids([lon], [lat]).iloc[0]
    shed = isochrones_from_id(int(origin), net, threshold=MILE).to_crs(32611)
    circle = center.buffer(MILE, 128)
    print(f"circle {circle.area.iloc[0] / 1e6:.2f} km2, walkshed {shed.area.sum() / 1e6:.2f} km2, "
          f"share {shed.area.sum() / circle.area.iloc[0]:.1%}")

    streets = net.edges_df.set_crs(4326, allow_override=True).to_crs(32611)
    reach = set(net.nodes_in_range([origin], MILE).destination) | {origin}
    on = streets[streets["from"].isin(reach) & streets["to"].isin(reach)]
    x, y = center.x.iloc[0], center.y.iloc[0]
    for mode in ("light", "dark"):
        ssus_style.use(mode)
        blue, accent = ssus_style.SERIES[mode][0], ssus_style.flag(mode)
        fig = plt.figure(figsize=(6.4, 5.6))
        ax = fig.add_axes([0, 0, 1, 1])
        streets.plot(ax=ax, color=STREET[mode], lw=0.7, zorder=1)
        circle.plot(ax=ax, color=accent if mode == "light" else "#FFFFFF", alpha=0.07 if mode == "light" else 0.04,
                    lw=0, zorder=0)
        circle.boundary.plot(ax=ax, color=accent, lw=2, zorder=5)
        shed.plot(ax=ax, color=blue, alpha=0.22 if mode == "light" else 0.32, lw=0, zorder=3)
        shed.boundary.plot(ax=ax, color=blue, lw=1.6, zorder=4)
        on.plot(ax=ax, color=blue, lw=1.3, zorder=4)
        ax.plot(x, y, "o", ms=10, mfc=ssus_style.BRAND["survey-ink"] if mode == "light" else "#E6EBEA",
                mec=fig.get_facecolor(), mew=2, zorder=6)
        h = 1.1 * MILE
        ax.set_xlim(x - h * 6.4 / 5.6, x + h * 6.4 / 5.6)
        ax.set_ylim(y - h, y + h)
        ax.set_axis_off()
        buf = io.BytesIO()
        with plt.rc_context({"savefig.bbox": "standard"}):
            fig.savefig(buf, format="png", dpi=250)
        plt.close(fig)
        out = ROOT / "static" / "img" / "fig" / f"network-walkshed{'-dark' if mode == 'dark' else ''}.webp"
        im = Image.open(buf).convert("RGB")
        im.save(out, "WEBP", quality=86, method=6)
        print(out.name, im.size, f"{out.stat().st_size // 1024} KB")


if __name__ == "__main__":
    main()
