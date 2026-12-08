"""Project figures for the lab site, in the SSUS figure style, light and dark.

Each figure is one panel at the cards' 16:10, drawn from the raw results its
paper's repository keeps, so it can be redrawn when they change:

    python tools/make_figs.py rentpanel ~/Dropbox/projects/rentpanel
    python tools/make_figs.py logdet    ~/Dropbox/projects/logdet
    python tools/make_figs.py lmbayes   ~/Dropbox/projects/pkm/prototypes/lmbayes-lmbar-size
    python tools/make_figs.py hausman   ~/Dropbox/projects/hausman_bayespanel
    python tools/make_figs.py gwr       ~/Dropbox/projects/mostly_weightless
    python tools/make_figs.py texas

<name>_card draws the same result for the project's card: 800 px wide, heavier
marks, no text, since axis labels are unreadable at card size. The other cards have
no page figure here: opportunity_card (the lines of bhmp-opportunity.svg),
rent_card (ACS, from geosnap's local store), and crop_cards (the overdose
dashboard and the school map, cut from their page figures).

texas downloads 2017-2021 ACS tracts through geosnap and TIGER 2021 places on
its first run, into tools/.cache/, so run it where geosnap imports (the geosnap
env). Writes static/img/fig/<name>.webp and <name>-dark.webp. The style comes
from ssus-lab-brand/matplotlib; set SSUS_BRAND if the brand folder is elsewhere.
"""
import io
import os
import sys
from pathlib import Path

import matplotlib
import matplotlib.ticker
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
from PIL import Image

BRAND = Path(os.environ.get("SSUS_BRAND", "~/Dropbox/projects/ssus-lab-brand")).expanduser()
sys.path.insert(0, str(BRAND / "matplotlib"))
import ssus_style  # noqa: E402

OUT = Path(__file__).resolve().parent.parent / "static" / "img" / "fig"
SIZE = (6.4, 4.0)   # inches, 16:10 like the cards; saved 1600 px wide
WIDTH = 1600
# Lines the figure does not foreground: Graticule on white, Slate on night.
MUTED = {"light": ssus_style.BRAND["graticule"], "dark": ssus_style.BRAND["slate"]}
INK = {"light": ssus_style.BRAND["survey-ink"], "dark": "#E6EBEA"}  # the styles' text colors


def save(fig, name, mode, width=WIDTH):
    """Save as WebP, the site's figure format, 1600 px wide unless told otherwise."""
    buf = io.BytesIO()
    with plt.rc_context({"savefig.bbox": "standard"}):  # the styles crop tight; keep 16:10
        fig.savefig(buf, format="png", dpi=width / fig.get_figwidth())
    plt.close(fig)
    im = Image.open(buf).convert("RGB")
    path = OUT / f"{name}{'-dark' if mode == 'dark' else ''}.webp"
    im.save(path, "WEBP", quality=88, method=6)
    print(path, im.size)


def card(ncols=1, pad=0.07):
    """A figure for a card: no axes, no text, the marks running to `pad` of the edge."""
    fig, axes = plt.subplots(1, ncols, figsize=(4.8, 3.0))
    fig.subplots_adjust(left=pad, right=1 - pad, bottom=pad * 1.6, top=1 - pad * 1.6, wspace=0.04)
    for ax in np.atleast_1d(axes):
        ax.set_axis_off()
    return fig, axes


def rentpanel_mc(src):
    """The paper's Monte Carlo (data/mc/core_rmu*.csv: SAR fits, block assignment, rho_y 0.5,
    delta 10, two periods): median and 5th and 95th percentiles of each estimate, by design."""
    d = pd.concat(pd.read_csv(p) for p in sorted((Path(src) / "data" / "mc").glob("core_rmu*.csv")))
    d = d[d.model == "SAR"]
    g = d.groupby(["design", "rho_mu"])[["rho", "delta"]]
    return g.median(), g.quantile(0.05), g.quantile(0.95)


def rentpanel(src, mode):
    """The spatial parameter and the treatment effect each design recovers as unit heterogeneity
    gains spatial structure (true rho 0.5, true delta 10)."""
    med, lo, hi = rentpanel_mc(src)
    print(med.round(3).to_string())
    s = ssus_style.SERIES[mode]
    look = {"FE": ("Within-unit (spatial fixed effects)", s[0], -0.008),
            "DID": ("Between-group (spatial difference-in-differences)", s[1], 0.008)}
    fig, axes = plt.subplots(1, 2, figsize=SIZE, layout="constrained")
    for ax, col, truth, title in ((axes[0], "rho", 0.5, "Spatial parameter $\\hat\\rho$"),
                                  (axes[1], "delta", 10, "Treatment effect $\\hat\\delta$")):
        ax.axhline(truth, color=MUTED[mode], lw=1, ls=(0, (3, 3)), zorder=1)
        for design, (label, c, dx) in look.items():
            x = med.loc[design].index + dx
            ax.vlines(x, lo.loc[design, col], hi.loc[design, col], color=c, lw=1.2, zorder=2)
            ax.plot(x, med.loc[design, col], color=c, lw=2, marker="o", ms=6, zorder=3, label=label)
        ax.set_title(title, loc="left")
        ax.set_xticks([0, 0.2, 0.4, 0.6, 0.8])
        ax.set_xlabel("Spatial structure of unit heterogeneity, $\\rho_\\mu$")
    axes[0].set_ylim(0.35, 1.0)
    axes[1].set_ylim(0, 12.5)
    fig.legend(*axes[0].get_legend_handles_labels(), loc="outside upper center", ncol=2)
    save(fig, "rentpanel-effect", mode)


def logdet(src, mode):
    """Bias in the posterior mean of rho by true rho, all U.S. tracts (queen): the paper's positive panel."""
    res = Path(src) / "replication" / "results"
    sources = (("bias_map.csv", lambda m: m not in ("barry_pace", "sa_m30_trunc")),
               ("bias_map_positive.csv", lambda m: m == "barry_pace"),
               ("bias_map_negative.csv", lambda m: m != "sa_m30_trunc"))
    rows = []
    for fname, keep in sources:
        d = pd.read_csv(res / fname)
        rows.append(d[(d.family == "queen_tracts") & d.method.map(keep)])
    d = pd.concat(rows)
    s = ssus_style.SERIES[mode]
    # Factorize-and-interpolate is drawn wide beneath stochastic Chebyshev: both lie on zero.
    look = {"aaa": ("Factorize and interpolate", s[0], 4.0),
            "stoch_cheb": ("Stochastic Chebyshev", s[2], 1.6),
            "barry_pace": ("Barry–Pace", s[1], 2.2)}
    others = ("lesage_pace", "sa_m30", "grid_spline")
    fig, ax = plt.subplots(figsize=SIZE, layout="constrained")
    ax.axhline(0, color=MUTED[mode], lw=0.8, zorder=1)
    for m in (*others, "aaa", "stoch_cheb", "barry_pace"):
        label, c, lw = look.get(m, ("Pace–LeSage, Smirnov–Anselin, grid and spline", MUTED[mode], 1.4))
        st = (d[(d.method == m) & (d.rho_true > 0)].groupby("rho_true").bias_in_sd
              .agg(["mean", "min", "max", "size"]).reset_index())
        ax.plot(st.rho_true, st["mean"], color=c, lw=lw, zorder=3 if m in look else 2,
                label=label if m in ("aaa", "stoch_cheb", "barry_pace", "sa_m30") else None)
        if st["size"].max() > 1:
            ax.fill_between(st.rho_true, st["min"], st["max"], color=c, alpha=0.18, lw=0, zorder=2)
        print(m, st.set_index("rho_true")["mean"].loc[[0.85, 0.9, 0.95]].round(2).tolist())
    h, l = ax.get_legend_handles_labels()
    order = [l.index(x) for x in ("Factorize and interpolate", "Stochastic Chebyshev", "Barry–Pace",
                                  "Pace–LeSage, Smirnov–Anselin, grid and spline")]
    ax.legend([h[i] for i in order], [l[i] for i in order], loc="upper left")
    ax.set_xlim(0.28, 0.97)
    ax.set_xlabel("True $\\rho$")
    ax.set_ylabel("Bias in posterior mean of $\\rho$\n(posterior standard deviations)")
    save(fig, "logdet-bias", mode)


# The article's OLS-launch battery, as its corrigendum's Table 1 reports it. The two
# joint tests are one statistic (with an intercept and a row-standardized W), so they
# share a row; LM-WX and its robust form, which neighbayes also reports, are not in it.
OLS_BATTERY = {"LM-Lag": "LM-Lag", "LM-Error": "LM-Error",
               "LM-SDM-Joint": "LM-SDM and LM-SLX-Error, joint",
               "Robust-LM-Lag": "Robust LM-Lag", "Robust-LM-Error": "Robust LM-Error"}


def columbus(src):
    """The article's OLS-null tests on Columbus, from neighbayes's output (columbus_corrected.txt)."""
    text = (Path(src) / "columbus_corrected.txt").read_text()
    block = text.split("== OLS launch")[1].split("package decision")[0]
    rows = [r.split() for r in block.splitlines() if "LM-" in r]
    d = pd.DataFrame(rows, columns=["test", "statistic", "df", "p"]).astype(
        {"statistic": float, "df": int, "p": float}).set_index("test")
    joint = d.loc[["LM-SDM-Joint", "LM-SLX-Error-Joint"], "statistic"]
    assert abs(joint.iloc[0] - joint.iloc[1]) < 1e-3, joint   # the identity the corrigendum states
    from scipy.stats import chi2
    d = d.loc[list(OLS_BATTERY)].rename(index=OLS_BATTERY).reset_index()
    return d.assign(crit=chi2.ppf(0.95, d.df)).iloc[::-1].reset_index(drop=True)


def lmbayes(src, mode):
    """The article's Bayesian LM tests of the OLS null on Columbus, each with its 5% critical value."""
    d = columbus(src)
    print(d.round(3).to_string(index=False))
    s = ssus_style.SERIES[mode]
    fig, ax = plt.subplots(figsize=SIZE, layout="constrained")
    y = np.arange(len(d))
    hit = d.statistic > d.crit
    ax.hlines(y, 0, d.statistic, color=np.where(hit, s[0], MUTED[mode]), lw=3, alpha=0.6)
    ax.plot(d.statistic[hit], y[hit], "o", color=s[0], ms=9, label="Rejects at 5%")
    ax.plot(d.statistic[~hit], y[~hit], "o", color=MUTED[mode], ms=9, label="Does not reject")
    ax.plot(d.crit, y, "|", color=INK[mode], ms=20, mew=2, label="5% critical value, $\\chi^2$")
    ax.set_yticks(y, d.test)
    ax.tick_params(axis="y", labelcolor=INK[mode], labelsize=9)
    ax.grid(axis="y", visible=False)
    ax.set_ylim(-0.6, len(d) - 0.4)
    ax.set_xlim(0, 10)
    ax.set_xlabel("Bayesian LM statistic")
    fig.legend(loc="outside upper center", ncol=3, markerscale=0.7)
    save(fig, "lmbayes-columbus", mode)


def hausman(src, mode):
    """Posterior mean of rho under each effects model, by what the unit effects depend on (true rho 0.4)."""
    d = pd.read_csv(Path(src) / "results" / "grid.csv")
    d = d[d.v_sd == 1.0]  # the paper's baseline prior on the freed moments
    kinds = ["independent", "own means", "neighbors' means", "unrelated field", "unrelated field x2"]
    labels = ["Nothing", "Own covariate means", "Own and neighbors' means",
              "A spatial field", "The field, twice the scale"]
    models = ["RE", "CRE", "SRE", "FE"]
    rho = d.groupby(["kind", "model"]).rho.mean().unstack()
    chosen = (d.loc[d.groupby(["kind", "seed"]).prob.idxmax()]
              .groupby("kind").model.agg(lambda m: m.value_counts().idxmax()))
    print(rho.loc[kinds, models].round(3).to_string(), chosen.loc[kinds].to_string(), sep="\n")
    s = ssus_style.SERIES[mode]
    fig, ax = plt.subplots(figsize=SIZE, layout="constrained")
    ax.axvline(0.4, color=MUTED[mode], lw=1, ls=(0, (3, 3)), zorder=1)
    for i, k in enumerate(kinds):
        y = len(kinds) - 1 - i
        for j, m in enumerate(models):
            dy = (1.5 - j) * 0.16
            ax.plot(rho.loc[k, m], y + dy, "o", color=s[j], ms=7, zorder=3,
                    label=m if i == 0 else None)
            if m == chosen[k]:
                ax.plot(rho.loc[k, m], y + dy, "o", mfc="none", mec=INK[mode], ms=14,
                        mew=1.4, zorder=4, label="Chosen" if k == "own means" else None)
    ax.set_yticks(range(len(kinds)), labels[::-1])
    ax.tick_params(axis="y", labelcolor=INK[mode], labelsize=9)
    ax.grid(axis="y", visible=False)
    ax.set_ylim(-0.6, len(kinds) - 0.4)
    ax.set_xlim(0.35, 1.0)
    ax.set_xlabel("Posterior mean of $\\rho$ (true value 0.4)")
    ax.set_ylabel("The unit effects depend on")
    fig.legend(loc="outside upper center", ncol=5, markerscale=0.8)
    save(fig, "hausman-rho", mode)


METROS = (("Dallas–Fort Worth", "19100", "4819000"), ("Houston", "26420", "4835000"))


def texas_data():
    """Tracts (ACS 2017-2021) for both metros and the two principal cities, cached."""
    import geopandas as gpd
    cache = Path(__file__).resolve().parent / ".cache"
    cache.mkdir(exist_ok=True)
    tracts = []
    for _, msa, _ in METROS:
        f = cache / f"acs2021_tracts_{msa}.parquet"
        if not f.exists():
            from geosnap import DataStore, io as gio
            g = gio.get_acs(DataStore(), msa_fips=msa, years=[2021], level="tract")
            g[["geoid", "n_total_pop", "n_nonhisp_black_persons", "geometry"]].to_parquet(f)
        tracts.append(gpd.read_parquet(f))
    f = cache / "tiger2021_places_48.parquet"
    if not f.exists():
        p = gpd.read_file("https://www2.census.gov/geo/tiger/TIGER2021/PLACE/tl_2021_48_place.zip")
        p[p.GEOID.isin([m[2] for m in METROS])].to_parquet(f)
    return tracts, gpd.read_parquet(f)


def texas(mode):
    """Black share by tract in each metro, its principal city outlined in the accent."""
    tracts, places = texas_data()
    fig, axes = plt.subplots(1, 2, figsize=SIZE, layout="constrained")
    cmap = "ssus_seq" if mode == "light" else "ssus_seq_dark"
    for ax, g, (name, _, city) in zip(axes, tracts, METROS):
        g = g[g.n_total_pop > 0].to_crs(g.estimate_utm_crs())   # water tracts have no residents
        g["share"] = g.n_nonhisp_black_persons / g.n_total_pop
        c = places[places.GEOID == city].to_crs(g.crs)
        inside = g.representative_point().within(c.geometry.iloc[0])
        pshare = g.loc[inside, "n_total_pop"].sum() / g.n_total_pop.sum()
        g.plot("share", ax=ax, cmap=cmap, vmin=0, vmax=0.8, lw=0)
        c.boundary.plot(ax=ax, color=ssus_style.flag(mode), lw=1.1)
        ax.set_aspect("equal", adjustable="datalim")   # same box for both, so the titles align
        city_name = c.NAME.iloc[0]
        ax.set_title(f"{name}: city of {city_name} holds {pshare:.0%}", loc="left")
        ax.set_axis_off()
        print(name, f"city share {pshare:.3f}", len(g), "tracts")
    sm = plt.cm.ScalarMappable(cmap=cmap, norm=plt.Normalize(0, 0.8))
    cb = fig.colorbar(sm, ax=axes, orientation="horizontal", shrink=0.45, aspect=30, pad=0.02)
    cb.set_label("Share of residents who are non-Hispanic Black")
    cb.ax.xaxis.set_major_formatter(matplotlib.ticker.PercentFormatter(1, decimals=0))
    cb.outline.set_visible(False)
    save(fig, "texas-cities", mode)


def gwr(src, mode):
    """One simulated spillover on Chicago's tracts: the true effect, and the effect GWR maps."""
    g, lim = chicago(src), (0.1, 1.9)
    cmap = "ssus_div" if mode == "light" else "ssus_div_dark"
    print(g.groupby("east").gwr.agg(["mean", "min", "max"]).round(3).to_string())
    fig, axes = plt.subplots(1, 2, figsize=SIZE, layout="constrained")
    for ax, col, title in zip(axes, ("true", "gwr"), ("The effect", "The effect GWR maps")):
        g.plot(col, ax=ax, cmap=cmap, vmin=lim[0], vmax=lim[1], lw=0.1, edgecolor="face")
        g.dissolve().boundary.plot(ax=ax, color=MUTED[mode], lw=0.7)
        ax.set_title(title, loc="left")
        ax.set_axis_off()
    sm = plt.cm.ScalarMappable(cmap=cmap, norm=plt.Normalize(*lim))
    cb = fig.colorbar(sm, ax=axes, orientation="horizontal", shrink=0.45, aspect=30, pad=0.02)
    cb.set_label("Effect of a tract's own covariate (true value 1)")
    cb.set_ticks([0.25, 1, 1.75])
    cb.outline.set_visible(False)
    save(fig, "gwr-chicago", mode)


def chicago(src):
    """The paper's surfaces (results/surfaces_chicago.csv, the SLX design) on their tracts."""
    import geopandas as gpd
    g = gpd.read_parquet(Path(src) / "data" / "chicago_tracts_2000.parquet")
    d = pd.read_csv(Path(src) / "results" / "surfaces_chicago.csv")
    assert len(g) == len(d)
    x = g.representative_point().x
    return g.assign(true=d.spill1_true.to_numpy(), gwr=d.spill1_gwr.to_numpy(), east=(x > x.median()).to_numpy())


# Cards

def rentpanel_card(src, mode):
    med = rentpanel_mc(src)[0]
    fig, ax = card()
    for design, color in (("FE", 0), ("DID", 1)):
        ax.plot(med.loc[design].index, med.loc[design, "delta"], color=ssus_style.SERIES[mode][color],
                lw=5, marker="o", ms=12)
    ax.set_ylim(1.5, 11.5)
    save(fig, "rentpanel-card", mode, 800)


def logdet_card(src, mode):
    res = Path(src) / "replication" / "results"
    d = pd.concat([pd.read_csv(res / "bias_map.csv").query("method == 'aaa'"),
                   pd.read_csv(res / "bias_map_positive.csv").query("method == 'barry_pace'")])
    d = d[(d.family == "queen_tracts") & (d.rho_true >= 0.6)]
    fig, ax = card()
    for m, color in (("barry_pace", 1), ("aaa", 0)):
        b = d[d.method == m].groupby("rho_true").bias_in_sd.mean()
        ax.plot(b.index, b, color=ssus_style.SERIES[mode][color], lw=5, solid_capstyle="round")
    save(fig, "logdet-card", mode, 800)


def lmbayes_card(src, mode):
    d = columbus(src)
    hit = d.statistic > d.crit
    color = np.where(hit, ssus_style.SERIES[mode][0], MUTED[mode])
    y = np.arange(len(d))
    fig, ax = card()
    ax.hlines(y, 0, d.statistic, color=color, lw=5, alpha=0.6)
    ax.scatter(d.statistic, y, c=color, s=130, zorder=3)
    ax.plot(d.crit, y, "|", color=INK[mode], ms=19, mew=2.5)
    save(fig, "lmbayes-card", mode, 800)


def hausman_card(src, mode):
    d = pd.read_csv(Path(src) / "results" / "grid.csv")
    d = d[(d.v_sd == 1.0) & d.kind.isin(["independent", "own means", "unrelated field x2"])]
    rho = d.groupby(["kind", "model"]).rho.mean().unstack()
    fig, ax = card()
    ax.axvline(0.4, color=MUTED[mode], lw=2, ls=(0, (3, 3)))
    for y, k in enumerate(["unrelated field x2", "own means", "independent"]):
        for j, m in enumerate(["RE", "CRE", "SRE", "FE"]):
            c, v, h = ssus_style.SERIES[mode][j], rho.loc[k, m], y + (1.5 - j) * 0.21
            ax.plot([0.4, v], [h, h], color=c, lw=5, alpha=0.5, solid_capstyle="butt")
            ax.plot(v, h, "o", color=c, ms=11)
    ax.set_xlim(0.38, 0.75)
    save(fig, "hausman-card", mode, 800)


def gwr_card(src, mode):
    g = chicago(src)
    fig, ax = card(pad=0.03)
    g.plot("gwr", ax=ax, cmap="ssus_div" if mode == "light" else "ssus_div_dark", vmin=0.1, vmax=1.9,
           lw=0.1, edgecolor="face")
    g.dissolve().boundary.plot(ax=ax, color=MUTED[mode], lw=0.8)
    save(fig, "gwr-card", mode, 800)


def texas_card(mode):
    tracts, places = texas_data()
    fig, axes = card(2, pad=0.02)
    for ax, g, (_, _, city) in zip(axes, tracts, METROS):
        g = g[g.n_total_pop > 0].to_crs(g.estimate_utm_crs())
        g["share"] = g.n_nonhisp_black_persons / g.n_total_pop
        c = places[places.GEOID == city].to_crs(g.crs)
        g.plot("share", ax=ax, cmap="ssus_seq" if mode == "light" else "ssus_seq_dark", vmin=0, vmax=0.8, lw=0)
        c.boundary.plot(ax=ax, color=ssus_style.flag(mode), lw=1.2)
        x, y, h = *c.geometry.iloc[0].centroid.coords[0], 46000   # the city and its near suburbs
        ax.set_xlim(x - h * 0.8, x + h * 0.8)
        ax.set_ylim(y - h, y + h)
    save(fig, "texas-card", mode, 800)


def opportunity_card(mode):
    """The three lines of bhmp-opportunity.svg, read from its paths: HCV, public housing, BHMP."""
    import re
    svg = (OUT / "bhmp-opportunity.svg").read_text()
    s = ssus_style.SERIES[mode]
    fig, ax = card()
    for d, c in zip(re.findall(r'<path clip-path="url\(#a\)" d="m([^"]+)" fill="none"', svg),
                    (MUTED[mode], MUTED[mode], s[0])):
        xy = np.array(re.findall(r"-?\d*\.?\d+", d), float).reshape(-1, 2).cumsum(axis=0)
        ax.plot(xy[:, 0], -xy[:, 1], color=c, lw=5, solid_capstyle="round", solid_joinstyle="round")
    save(fig, "opportunity-card", mode, 800)


def rent_card(mode):
    """Median contract rent by tract, urban San Diego County (ACS 2008-2012, from geosnap's local store)."""
    import geopandas as gpd
    store = Path("~/Library/Application Support/geosnap").expanduser()
    g = gpd.read_parquet(store / "acs" / "acs_2012_tract.parquet", columns=["median_contract_rent", "geometry"],
                         filters=[("GEOID", ">=", "06073"), ("GEOID", "<", "06074")]).to_crs(26911)
    print(len(g), "tracts,", g.median_contract_rent.notna().sum(), "with a rent")
    fig, ax = card(pad=0)
    fig.subplots_adjust(0, 0, 1, 1)
    g.plot("median_contract_rent", ax=ax, cmap="ssus_seq" if mode == "light" else "ssus_seq_dark",
           scheme="quantiles", k=6, lw=0, missing_kwds={"color": "none"})
    x, y, h = 493000, 3631000, 24000
    ax.set_xlim(x - h * 1.6, x + h * 1.6)
    ax.set_ylim(y - h, y + h)
    save(fig, "rent-card", mode, 800)


def crop_cards(mode):
    if mode == "light":   # both are drawn on light basemaps
        for name, box in (("overdose-dashboard", (180, 360, 980, 860)), ("la-school-lisa", (90, 130, 890, 630))):
            im = Image.open(OUT / f"{name}.webp").convert("RGB").crop(box)
            im.save(OUT / f"{name}-card.webp", "WEBP", quality=88, method=6)


def main():
    name, *args = sys.argv[1:]
    for mode in ("light", "dark"):
        ssus_style.use(mode)
        globals()[name](*args, mode=mode)


if __name__ == "__main__":
    main()
