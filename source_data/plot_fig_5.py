import os
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
import matplotlib.ticker as ticker
from matplotlib.ticker import MaxNLocator
from matplotlib.gridspec import GridSpec

# ===================== PATHS & DATA (self-contained inside source_data/) =====================
HERE     = os.path.dirname(os.path.abspath(__file__))
CSV_PATH = os.path.join(HERE, "Figure_5.csv")
OUT_PATH = os.path.join(HERE, "Figure_5.pdf")

WINDOWS  = ["short", "medium", "long"]

# ===================== STYLE & CONTROLS =====================
FIG_W, FIG_H = 7, 7/2
DPI          = 600
FS_LABEL     = 9
FS_TICK      = 9
FS_TAG       = 9
TAG_XY       = (0.9, 0.975)
Y_MARGIN     = 0.05
DIFF_GAP     = 0.5
LW_SPLIT, COLOR_SPLIT, LS_SPLIT = 1.0, "k", "--"
YLABEL_OFFSET = 0.033

# Region Boundaries
R_SHORT_MIN, R_SHORT_MAX = 1.25, 5.25
R_MED_MAX, R_LONG_MAX    = 15.0, 100.0

R_BOUNDS = {
    "short":  (R_SHORT_MIN, R_SHORT_MAX),
    "medium": (R_SHORT_MAX, R_MED_MAX),
    "long":   (R_MED_MAX,   R_LONG_MAX),
}

SPLIT_FRACS = [0.2, 0.25, 0.55]
XTICKS      = [1.5, 2.5, 3.5, 5, 10, 15, 25, 40, 60, 80, 100]

XLABEL_R = r"$r\;(\mathrm{\AA})$"
YLABEL_G = r"$G(r)\;(\mathrm{\AA^{-2}})$"

ROWS = [("YAG_230", r"(d) $Ia\bar{3}d$"),
        ("YAG_148", r"(e) $R\bar{3}$")]

# ===================== LOAD SOURCE DATA =====================
df = pd.read_csv(CSV_PATH)

def load_from_csv(df_src, model):
    r_col = "r_A" if "r_A" in df_src.columns else f"r_A_{model}"
    r_full = df_src[r_col].to_numpy(dtype=float)
    o_full = df_src[f"G_obs_Ainv2_{model}"].to_numpy(dtype=float)
    c_full = df_src[f"G_calc_Ainv2_{model}"].to_numpy(dtype=float)

    valid = np.isfinite(r_full) & np.isfinite(o_full) & np.isfinite(c_full)
    r_full, o_full, c_full = r_full[valid], o_full[valid], c_full[valid]

    segs = {}
    for sub in WINDOWS:
        r_min, r_max = R_BOUNDS[sub]
        if sub == "short":
            mask = (r_full >= r_min) & (r_full <= r_max)
        else:
            mask = (r_full > r_min) & (r_full <= r_max)
        segs[sub] = (r_full[mask], o_full[mask], c_full[mask])
    return segs

data = {k: load_from_csv(df, k) for k, _ in ROWS}

# Piecewise-linear scale transformation across all three regions
def make_split(edges, fracs):
    edges = np.asarray(edges, float)
    fracs = np.asarray(fracs, float)
    fracs = fracs / fracs.sum()
    pos = np.concatenate([[0.0], np.cumsum(fracs)])
    def fwd(x):
        return np.interp(np.asarray(x, float), edges, pos)
    def inv(y):
        return np.interp(np.asarray(y, float), pos, edges)
    return fwd, inv

EDGES = [R_SHORT_MIN, R_SHORT_MAX, R_MED_MAX, R_LONG_MAX]
fwd, inv = make_split(EDGES, SPLIT_FRACS)

# ===================== HELPERS =====================
def style(ax):
    ax.tick_params(which="both", direction="out", top=False, right=False, labelsize=FS_TICK)

def rw(o, c):
    m = np.isfinite(o) & np.isfinite(c)
    o, c = o[m], c[m]
    denom = np.sum(o ** 2)
    return 100.0 * np.sqrt(np.sum((o - c) ** 2) / denom) if denom > 0 else np.nan

def set_ylim(ax, ys):
    ys = np.asarray(ys, float)
    ys = ys[np.isfinite(ys)]
    if ys.size == 0:
        return
    ymin, ymax = ys.min(), ys.max()
    dy = (ymax - ymin) or 1.0
    ax.set_ylim(ymin - Y_MARGIN * dy, ymax + Y_MARGIN * dy)

def draw_all_segments(ax, segs_dict):
    offset = min(min(segs_dict[k][1]) for k in WINDOWS) - DIFF_GAP
    yall = [np.array([offset])]
    
    for k in WINDOWS:
        r, o, c = segs_dict[k]
        ax.plot(r, o, 'o', mec='b', mfc='w', ms=1, mew=0.5, alpha=1, zorder=2)
        ax.plot(r, c, 'r-', lw=0.85, zorder=3)
        ax.plot(r, o - c + offset, 'g', lw=1.0, zorder=2)
        yall += [o, c, o - c + offset]

        val = rw(o, c)
        if k == "short":
            norm_x = float(fwd(3.6))
        else:
            norm_x = float(fwd(r.mean()))
            
        ax.text(norm_x, 0.975, rf"$R_{{w}}$={val:.1f}%", transform=ax.transAxes,
                ha="center", va="top", fontsize=FS_TAG)

    ax.axhline(offset, color='gray', lw=0.5, ls='--', zorder=1)
    set_ylim(ax, np.concatenate(yall))

# ===================== FIGURE =====================
fig = plt.figure(figsize=(FIG_W, FIG_H))
gs  = GridSpec(2, 1, figure=fig, hspace=0.0)

axs = []

for row_idx, (key, tag) in enumerate(ROWS):
    segs = data[key]

    ax = fig.add_subplot(gs[row_idx, 0], sharex=axs[0] if axs else None)
    axs.append(ax)
    
    for boundary in [R_SHORT_MAX, R_MED_MAX]:
        ax.axvline(boundary, color=COLOR_SPLIT, lw=LW_SPLIT, ls=LS_SPLIT, zorder=4)

    draw_all_segments(ax, segs)
    
    ax.set_xscale("function", functions=(fwd, inv))
    ax.set_xlim(R_SHORT_MIN, R_LONG_MAX)
    ax.set_xticks(XTICKS)
    ax.yaxis.set_major_locator(MaxNLocator(nbins=4, prune="both"))
    ax.yaxis.set_minor_locator(ticker.AutoMinorLocator())
    style(ax)

    ax.text(*TAG_XY, tag, transform=ax.transAxes, ha="left", va="top",
            fontsize=FS_TAG + 1, fontweight='bold')

    if row_idx < len(ROWS) - 1:
        ax.tick_params(labelbottom=False)
    else:
        ax.set_xlabel(XLABEL_R, fontsize=FS_LABEL)

fig.subplots_adjust(hspace=0.0, left=0.08, right=0.98, top=0.95, bottom=0.12)

pos_bottom = axs[-1].get_position()
pos_top    = axs[0].get_position()
y_center   = (pos_bottom.y0 + pos_top.y1) / 2.0
fig.text(pos_bottom.x0 - YLABEL_OFFSET, y_center, YLABEL_G,
         fontsize=FS_LABEL, va="center", ha="right", rotation="vertical")

fig.savefig(OUT_PATH, dpi=DPI, bbox_inches="tight")
plt.show()